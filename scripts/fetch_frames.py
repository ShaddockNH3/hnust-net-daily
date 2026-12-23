#!/usr/bin/env python3
"""从B站合集拉取「2027湖科大计网每日一题」单题集的题目页截图帧。

用法:
  uv run python scripts/fetch_frames.py --test        # 只跑3集验证
  uv run python scripts/fetch_frames.py               # 跑全部单题集
  uv run python scripts/fetch_frames.py --date 2026-10-31
  uv run python scripts/fetch_frames.py --no-refresh  # 跳过合集清单刷新
"""
import argparse
import csv
import http.cookiejar
import json
import os
import subprocess
import urllib.request
from concurrent.futures import ThreadPoolExecutor

MID = 360996402
SEASON_ID = 9033415
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRAMES = os.path.join(ROOT, "frames")
CACHE = os.path.join(ROOT, ".cache")
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
# 取样时间点(秒): 105=题目页, 240=解析页(模板:先展示2分钟题目再给解析)
SAMPLE_TS = (105, 240)

FFMPEG = os.environ.get("FFMPEG") or ""
if not FFMPEG:
    try:
        import imageio_ffmpeg
        FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        FFMPEG = "ffmpeg"


def _opener():
    ck = os.path.join(CACHE, "cookies.txt")
    cj = http.cookiejar.MozillaCookieJar(ck)
    if os.path.exists(ck):
        cj.load(ignore_discard=True, ignore_expires=True)
    return urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj)), cj


def api(url, referer="https://www.bilibili.com/"):
    op, cj = _opener()
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Referer": referer})
    data = json.loads(op.open(req, timeout=30).read())
    if data.get("code") != 0:
        raise RuntimeError(f"api {url} -> {data.get('code')} {data.get('message')}")
    return data["data"]


def ensure_cookie():
    os.makedirs(CACHE, exist_ok=True)
    ck = os.path.join(CACHE, "cookies.txt")
    if os.path.exists(ck) and os.path.getsize(ck) > 50:
        return
    cj = http.cookiejar.MozillaCookieJar(ck)
    op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
    op.open(urllib.request.Request("https://www.bilibili.com/",
            headers={"User-Agent": UA}), timeout=30).read()
    cj.save(ignore_discard=True, ignore_expires=True)


CSV_PATH = os.path.join(ROOT, "data", "2027湖科大每日一题_合集清单.csv")


def refresh_list():
    """从合集接口重新拉全量清单，覆盖本地 CSV（增量时用于发现新集）。"""
    import datetime
    rows, pn = [], 1
    while True:
        d = api(f"https://api.bilibili.com/x/polymer/web-space/seasons_archives_list"
                f"?mid={MID}&season_id={SEASON_ID}&page_num={pn}&page_size=100",
                referer=f"https://space.bilibili.com/{MID}/lists/{SEASON_ID}")
        ar = d.get("archives") or []
        if not ar:
            break
        for a in ar:
            rows.append({
                "日期": datetime.datetime.fromtimestamp(a["pubdate"]).strftime("%Y-%m-%d"),
                "标题": a["title"],
                "BV号": a["bvid"],
                "时长秒": a["duration"],
                "播放": (a.get("stat") or {}).get("view", 0),
                "链接": "https://www.bilibili.com/video/" + a["bvid"],
            })
        if len(ar) < 100:
            break
        pn += 1
    if not rows:
        raise RuntimeError("合集清单为空，接口可能被限流")
    rows.sort(key=lambda r: (r["日期"], r["BV号"]))
    with open(CSV_PATH, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["日期", "标题", "BV号", "时长秒", "播放", "链接"])
        w.writeheader()
        w.writerows(rows)
    return len(rows)


def load_list():
    if not os.path.exists(CSV_PATH):
        refresh_list()
    rows = list(csv.DictReader(open(CSV_PATH, encoding="utf-8-sig")))
    return [r for r in rows if int(r["时长秒"]) < 600]


def pick_best_url(bv, cid):
    """优先取 dash 里分辨率最高的视频流(纯画面,无音轨正好),失败退回 mp4 合并流。"""
    try:
        d = api(f"https://api.bilibili.com/x/player/playurl?bvid={bv}&cid={cid}"
                f"&fnval=4048&fourk=1&qn=80")
        vids = (d.get("dash") or {}).get("video") or []
        if vids:
            best = max(vids, key=lambda v: (v["width"] * v["height"], v["bandwidth"]))
            return best["baseUrl"], f'{best["width"]}x{best["height"]}'
    except Exception:
        pass
    d = api(f"https://api.bilibili.com/x/player/playurl?bvid={bv}&cid={cid}&fnval=1&fourk=1")
    return d["durl"][0]["url"], "mp4-merge"


def download_mp4(bv, cid, dest):
    url, tag = pick_best_url(bv, cid)
    op, _ = _opener()
    req = urllib.request.Request(url, headers={"User-Agent": UA,
                                              "Referer": f"https://www.bilibili.com/video/{bv}"})
    tmp = dest + ".part"
    with op.open(req, timeout=120) as r, open(tmp, "wb") as f:
        while True:
            b = r.read(1 << 16)
            if not b:
                break
            f.write(b)
    os.replace(tmp, dest)


def grab(row):
    date, bv = row["日期"], row["BV号"]
    out_dir = os.path.join(FRAMES, bv)
    if os.path.isdir(out_dir) and len(os.listdir(out_dir)) >= len(SAMPLE_TS):
        return date, "skip"
    os.makedirs(out_dir, exist_ok=True)
    mp4 = os.path.join(CACHE, f"{bv}.mp4")
    try:
        if not os.path.exists(mp4) or os.path.getsize(mp4) < 50000:
            info = api(f"https://api.bilibili.com/x/web-interface/view?bvid={bv}")
            cid = info["pages"][0]["cid"]
            download_mp4(bv, cid, mp4)
        for t in SAMPLE_TS:
            jpg = os.path.join(out_dir, f"t{t:03d}.jpg")
            if os.path.exists(jpg):
                continue
            subprocess.run([FFMPEG, "-hide_banner", "-loglevel", "error", "-y",
                            "-ss", str(t), "-i", mp4, "-frames:v", "1", "-q:v", "2", jpg],
                           check=True)
        if os.path.exists(mp4):
            os.remove(mp4)
        return date, "ok"
    except Exception as e:
        if os.path.exists(mp4):
            try: os.remove(mp4)
            except Exception: pass
        return date, f"ERR {e}"


def main():
    ap = argparse.ArgumentParser(description="从 B 站合集抓取单题集题目页与解析页截图")
    ap.add_argument("--test", action="store_true", help="只抓取首、中、尾 3 集用于验证")
    ap.add_argument("--date", help="只抓取指定日期（YYYY-MM-DD）")
    ap.add_argument("--no-refresh", action="store_true", help="沿用本地 CSV，不刷新合集清单")
    args = ap.parse_args()

    ensure_cookie()
    os.makedirs(FRAMES, exist_ok=True)
    if not args.no_refresh:
        try:
            n = refresh_list()
            print(f"清单已刷新，合集共 {n} 集")
        except Exception as e:
            print(f"[warn] 清单刷新失败，沿用本地 CSV：{e}")
    rows = load_list()
    if args.test:
        rows = [rows[0], rows[len(rows) // 2], rows[-1]]
    if args.date:
        rows = [r for r in rows if r["日期"] == args.date]
    print(f"待处理 {len(rows)} 集")
    ok = err = 0
    with ThreadPoolExecutor(max_workers=4) as ex:
        for i, (date, st) in enumerate(ex.map(grab, rows), 1):
            if st.startswith("ok"):
                ok += 1
            elif st.startswith("ERR"):
                err += 1
                print(f"  [{date}] {st}")
            if i % 10 == 0:
                print(f"  进度 {i}/{len(rows)}", flush=True)
    print(f"完成 ok={ok} err={err} 目录={FRAMES}")


if __name__ == "__main__":
    main()
