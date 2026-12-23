#!/usr/bin/env python3
"""用 PaddleOCR-VL-1.6 把题目页 / 解析页截图转成 markdown + 切图。

产出结构：
  ocr/<BV>/t105/page.md, ocr/<BV>/t105/imgs/*.jpg
  ocr/<BV>/t240/page.md, ocr/<BV>/t240/imgs/*.jpg

用法：
  export PADDLE_OCR_TOKEN=xxx                      # 或写入仓库根目录 .env
  uv run python scripts/extract.py                 # 处理所有还没 OCR 的帧
  uv run python scripts/extract.py --bv BV1LDxe64EXT
  uv run python scripts/extract.py --workers 4     # 默认 4 并发
"""
import argparse
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRAMES = os.path.join(ROOT, "frames")
OCR = os.path.join(ROOT, "ocr")
JOB_URL = "https://paddleocr.aistudio-app.com/api/v2/ocr/jobs"
MODEL = "PaddleOCR-VL-1.6"
OPTIONAL = {
    "useDocOrientationClassify": False,
    "useDocUnwarping": False,
    "useChartRecognition": False,
}


def token():
    t = os.environ.get("PADDLE_OCR_TOKEN", "").strip()
    if not t:
        envf = os.path.join(ROOT, ".env")
        if os.path.exists(envf):
            for line in open(envf, encoding="utf-8"):
                line = line.strip()
                if line.startswith("PADDLE_OCR_TOKEN="):
                    t = line.split("=", 1)[1].strip().strip('"').strip("'")
    if not t:
        sys.exit("缺少 PADDLE_OCR_TOKEN 环境变量（不要把 token 写进代码或提交到仓库）")
    return t


def submit(img_path, tok):
    headers = {"Authorization": f"bearer {tok}"}
    data = {"model": MODEL, "optionalPayload": json.dumps(OPTIONAL)}
    with open(img_path, "rb") as f:
        r = requests.post(JOB_URL, headers=headers, data=data,
                          files={"file": f}, timeout=90)
    r.raise_for_status()
    return r.json()["data"]["jobId"]


def wait_job(job_id, tok, timeout=300):
    headers = {"Authorization": f"bearer {tok}"}
    t0 = time.time()
    while time.time() - t0 < timeout:
        d = requests.get(f"{JOB_URL}/{job_id}", headers=headers, timeout=30).json()["data"]
        st = d["state"]
        if st == "done":
            return d["resultUrl"]["jsonUrl"]
        if st == "failed":
            raise RuntimeError(d.get("errorMsg", "unknown"))
        time.sleep(4)
    raise TimeoutError(f"job {job_id} 超时")


def collect(jsonl_url):
    """返回 [{"markdown": str, "images": {name: url}}]，一个文件通常 1 页。"""
    txt = requests.get(jsonl_url, timeout=90).text
    pages = []
    for line in txt.strip().split("\n"):
        if not line.strip():
            continue
        for res in json.loads(line)["result"]["layoutParsingResults"]:
            pages.append({"markdown": res["markdown"]["text"],
                          "images": res["markdown"].get("images", {})})
    return pages


def ocr_frame(img_path, out_dir, tok):
    """把一张帧 OCR 成 page.md + imgs/。已存在则跳过。"""
    md_path = os.path.join(out_dir, "page.md")
    if os.path.exists(md_path) and os.path.getsize(md_path) > 0:
        return "skip"
    os.makedirs(out_dir, exist_ok=True)
    job_id = submit(img_path, tok)
    url = wait_job(job_id, tok)
    pages = collect(url)
    if not pages:
        raise RuntimeError("没有返回内容")
    # 单帧只有 1 页，多页时按页序拼接
    md_all = "\n\n".join(p["markdown"] for p in pages)
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md_all)
    for p in pages:
        for name, link in p["images"].items():
            dst = os.path.join(out_dir, name)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            with open(dst, "wb") as f:
                f.write(requests.get(link, timeout=60).content)
    return "ok"


def tasks(only_bv=None):
    if not os.path.isdir(FRAMES):
        sys.exit(f"找不到 {FRAMES}，先跑 fetch_frames.py")
    out = []
    for bv in sorted(os.listdir(FRAMES)):
        if not os.path.isdir(os.path.join(FRAMES, bv)):
            continue
        if only_bv and bv != only_bv:
            continue
        for tag in ("t105", "t240"):
            img = os.path.join(FRAMES, bv, f"{tag}.jpg")
            if os.path.exists(img):
                out.append((bv, tag, img, os.path.join(OCR, bv, tag)))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bv", help="只处理某一集")
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    tok = token()
    todo = tasks(a.bv)
    print(f"待 OCR {len(todo)} 帧，并发 {a.workers}")

    ok = skip = err = 0
    def job(t):
        bv, tag, img, out = t
        try:
            return bv, tag, ocr_frame(img, out, tok)
        except Exception as e:
            return bv, tag, f"ERR {e}"

    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        for i, (bv, tag, st) in enumerate(ex.map(job, todo), 1):
            if st == "ok":
                ok += 1
            elif st == "skip":
                skip += 1
            else:
                err += 1
                print(f"  [{bv} {tag}] {st}")
            if i % 10 == 0:
                print(f"  进度 {i}/{len(todo)}", flush=True)
    print(f"完成 ok={ok} skip={skip} err={err}")


if __name__ == "__main__":
    main()
