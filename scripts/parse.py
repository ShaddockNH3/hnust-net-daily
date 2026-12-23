#!/usr/bin/env python3
"""把 ocr/<BV>/{t105,t240}/page.md 解析成结构化题目，写入 data/questions_ocr.jsonl。

用法：
  uv run python scripts/parse.py                 # 解析全部，写入 data/questions_ocr.jsonl
  uv run python scripts/parse.py --compare       # 与人工整理的 data/questions.jsonl 对比准确率
"""
import argparse
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OCR = os.path.join(ROOT, "ocr")
HUMAN = os.path.join(ROOT, "data", "questions.jsonl")
OUT = os.path.join(ROOT, "data", "questions_ocr.jsonl")
CSV = os.path.join(ROOT, "data", "2027湖科大每日一题_合集清单.csv")

NOISE = ("免费资源", "平均解题时间为2分钟", "禁止商用", "湖科大教书匠", "408考研", "每日一题")
OPT_RE = re.compile(r"(?<![A-Za-z])([A-D])[.、．]\s*")
ROMAN = r"(?:Ⅰ|Ⅱ|Ⅲ|Ⅳ|Ⅴ|Ⅵ|I{1,3}|IV|V)"
ROMAN_RE = re.compile(rf"^({ROMAN})[.、．]\s*")
ANS_RE = re.compile(r"(?:本题)?的?答案(?:是|为)?(?:选项)?\s*[：:]?\s*([A-D])")
# 仅剥离常见 HTML 标签，避免误删 RIP 路由条目（如 <N1, 4, R1>）等尖括号正文
HTML_TAG_RE = re.compile(
    r"</?(?:table|thead|tbody|tfoot|tr|td|th|div|span|p|br|img|center|b|i|u|sup|sub|strong|em|font|a|h[1-6]|ul|ol|li|pre|code)\b[^>]*>",
    re.IGNORECASE,
)


def clean(md):
    lines = []
    for ln in md.split("\n"):
        s = ln.strip()
        if not s:
            lines.append("")
            continue
        if any(n in s for n in NOISE) and len(s) < 40:
            continue
        lines.append(ln)
    return "\n".join(lines)


def strip_tags(md):
    """去掉图片 div / img 标签，返回纯文本 + 图片列表（有序）。"""
    imgs = [src for src in re.findall(r'<img[^>]+src="(imgs/[^"]+)"', md)
            if "header" not in src]
    # 只删 HTML 标签、保留文字内容（PaddleOCR 会把整句文字包进 div，且正文可能含 <N1, 4, R1>）
    txt = HTML_TAG_RE.sub("", md)
    return txt, imgs


def split_options(text):
    """把 A/B/C/D 四个选项拆出来。返回 (前置文本, 选项列表)。"""
    ms = list(OPT_RE.finditer(text))
    if len(ms) < 2:
        return text, []
    # 取能组成连续字母序列的那一组（A,B,C,D）
    for start in range(len(ms)):
        picked = []
        want = 0
        for m in ms[start:]:
            if m.group(1) == "ABCD"[want]:
                picked.append(m)
                want += 1
                if want == 4:
                    break
        if want == 4:
            head = text[:picked[0].start()]
            opts = []
            for i, m in enumerate(picked):
                end = picked[i + 1].start() if i + 1 < len(picked) else len(text)
                body = text[m.end():end].strip().strip("　 ").replace("\n", " ")
                body = re.sub(r"\s+", " ", body).strip()
                body = re.sub(r"\s*图\s*[（(]?[a-zA-Z][）)]?\s*$", "", body).strip()
                opts.append(f"{m.group(1)}. {body}")
            return head, opts
    return text, []


def parse_question(md):
    txt, imgs = strip_tags(clean(md))
    # 按行拆，去掉空行；OCR 常把每段拆成单独行
    lines = [l.strip() for l in txt.split("\n") if l.strip()]
    text = "\n".join(lines)
    head, opts = split_options(text)
    # 题干 / 罗马项
    items, stem_lines = [], []
    for ln in head.split("\n"):
        ln = ln.strip()
        if not ln:
            continue
        m = ROMAN_RE.match(ln)
        if m:
            items.append(ln)
        else:
            stem_lines.append(ln)
    stem = "\n".join(stem_lines).strip()
    stem = re.sub(r"\n{2,}", "\n\n", stem)
    return {"stem": stem, "items": items, "opts": opts, "images": imgs}


def parse_answer(md):
    txt, imgs = strip_tags(clean(md))
    txt = re.sub(r"\n{2,}", "\n", txt).strip()
    answer = ""
    # 写法一：解析：本题的答案是选项C
    m = ANS_RE.search(txt)
    if m:
        answer = m.group(1)
    else:
        # 写法二：直接把答案填进题干括号，如「错误的是（D）。」
        m2 = re.search(r"[（(]\s*([A-D])\s*[）)]", txt)
        if m2:
            answer = m2.group(1)
    analysis = txt
    if m:
        analysis = "\n".join(l for l in txt.split("\n")
                             if not ANS_RE.search(l)).strip()
    return {"answer": answer, "analysis": analysis, "images": imgs}


def load_dates():
    import csv
    if not os.path.exists(CSV):
        return {}
    rows = list(csv.DictReader(open(CSV, encoding="utf-8-sig")))
    return {r["BV号"]: r["日期"] for r in rows}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--compare", action="store_true")
    a = ap.parse_args()
    dates = load_dates()
    rows = []
    for bv in sorted(os.listdir(OCR)):
        q_md = os.path.join(OCR, bv, "t105", "page.md")
        a_md = os.path.join(OCR, bv, "t240", "page.md")
        if not os.path.exists(q_md):
            continue
        q = parse_question(open(q_md, encoding="utf-8").read())
        ans = parse_answer(open(a_md, encoding="utf-8").read()) if os.path.exists(a_md) else {}
        rows.append({
            "date": dates.get(bv, ""),
            "bv": bv,
            "img": bool(q["images"]),
            "stem": q["stem"],
            "items": q["items"],
            "opts": q["opts"],
            "answer": ans.get("answer", ""),
            "analysis": ans.get("analysis", ""),
            "images": [f"ocr/{bv}/t105/{i}" for i in q["images"]],
        })
    # 兜底清洗：OCR 会把版面上的图注「图(a)」吸进选项行末尾，这里剥掉
    def strip_caption(o):
        new = re.sub(r"\s+图\s*[（(][a-zA-Z][）)]\s*$", "", o).strip()
        return new if len(new) > 4 else o

    for r in rows:
        r["opts"] = [strip_caption(o) for o in r.get("opts") or []]
    rows.sort(key=lambda r: (r["date"], r["bv"]))
    with open(OUT, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"解析 {len(rows)} 题 → {os.path.basename(OUT)}")
    print(f"  有答案 {sum(1 for r in rows if r['answer'])}｜有选项 {sum(1 for r in rows if len(r['opts'])==4)}｜含图 {sum(1 for r in rows if r['img'])}")

    if a.compare and os.path.exists(HUMAN):
        human = {json.loads(l)["bv"]: json.loads(l)
                 for l in open(HUMAN, encoding="utf-8") if l.strip()}
        stat = {"answer": 0, "opts": 0, "img": 0, "n": 0}
        diff = []
        for r in rows:
            h = human.get(r["bv"])
            if not h:
                continue
            stat["n"] += 1
            if r["answer"] == h.get("answer", ""):
                stat["answer"] += 1
            elif len(diff) < 8:
                diff.append(f"  {r['date']} 答案 OCR={r['answer']} 人工={h.get('answer')}")
            if len(r["opts"]) == 4:
                stat["opts"] += 1
            if r["img"] == bool(h.get("img")):
                stat["img"] += 1
        n = stat["n"] or 1
        print(f"\n与人工版对比（{stat['n']} 题）")
        print(f"  答案一致率 {stat['answer']}/{n} = {stat['answer']/n:.0%}")
        print(f"  四选项齐全 {stat['opts']}/{n} = {stat['opts']/n:.0%}")
        print(f"  含图判定一致 {stat['img']}/{n} = {stat['img']/n:.0%}")
        if diff:
            print("  答案不一致样例：")
            print("\n".join(diff))


if __name__ == "__main__":
    main()
