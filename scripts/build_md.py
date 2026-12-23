#!/usr/bin/env python3
"""把 questions.jsonl 汇总成两份可打印的 Markdown（纯题目 / 题目+答案），并导出 JSON。

用法:
  uv run python scripts/build_md.py
  uv run python scripts/build_md.py --source data/questions_ocr.jsonl --tag OCR
"""
import argparse
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
SRC = os.path.join(ROOT, "data", "questions.jsonl")
OUT_PURE = os.path.join(DOCS, "2027湖科大计网每日一题_纯题目.md")
OUT_FULL = os.path.join(DOCS, "2027湖科大计网每日一题_题目+答案.md")
OUT_JSON = os.path.join(ROOT, "data", "questions.json")

# 选项短于该字数时两列排版，省纸
TWO_COL_LIMIT = 14


def visual_len(s):
    s = re.sub(r"^\s*[A-D]\.\s*", "", s)
    return sum(2 if ord(c) > 0x2E80 else 1 for c in s)


def render_opts(opts):
    if not opts:
        return ""
    if len(opts) == 4 and max(visual_len(o) for o in opts) <= TWO_COL_LIMIT:
        return f"{opts[0]}　　{opts[1]}\n{opts[2]}　　{opts[3]}"
    return "\n".join(opts)


def render_table(t):
    lines = ["| " + " | ".join(t["head"]) + " |",
             "|" + "|".join([" --- "] * len(t["head"])) + "|"]
    for row in t["rows"]:
        lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines)


def render_question(i, r, with_answer):
    out = []
    head = f"**{i}.　（{r['date']}）**"
    if r.get("img"):
        head += "　🖼 含图"
    if with_answer:
        head += f"　**答案：{r.get('answer', '—')}**"
    out.append(head + "\n")
    out.append(r["stem"].strip() + "\n")
    if r.get("table"):
        out.append(render_table(r["table"]) + "\n")
    for it in r.get("items") or []:
        out.append(it + "  ")
    out.append("")
    if r.get("img"):
        # 统一引用仓库内 images/<BV>.png，文档位于 docs/ 故用 ../ 相对路径
        rel = f"images/{r['bv']}.png"
        pics = [rel] if os.path.exists(os.path.join(ROOT, rel)) else []
        if not pics:
            pics = [p for p in (r.get("images") or []) if os.path.exists(os.path.join(ROOT, p))]
        for p in pics:
            out.append(f"![题图](../{p})\n")
        if r.get("img_note"):
            out.append(f"*图注：{r['img_note']}*\n")
    if r.get("stem2"):
        out.append(r["stem2"].strip() + "\n")
    opts_text = render_opts(r.get("opts") or [])
    if opts_text:
        out.append(opts_text + "\n")
    if with_answer:
        out.append("**解析**\n")
        # 解析里的单换行转成 Markdown 硬换行，否则渲染时会被合并成一段
        txt = (r.get("analysis") or "（暂无解析）").strip()
        txt = re.sub(r"(?<!\n)\n(?!\n)", "  \n", txt)
        out.append(txt + "\n")
    else:
        out.append("答：＿＿＿＿＿＿＿＿＿＿＿＿＿＿＿＿\n")
    out.append("\n---\n")
    return "\n".join(out)


HEADER = """# 2027 湖科大《计算机网络》每日一题 · {title}

**题目来源**：B 站 UP 主「湖科大教书匠」（湖南科技大学 高军老师）  
**合集名称**：2027 年 408 考研 计网每日一题  
**收录范围**：{first} — {last}，共 {n} 题（其中 {n_img} 道含图）  
**本书说明**：{desc}

> 题目内容由视频画面逐帧识别整理，仅供个人学习使用；原资源版权归高军老师所有，视频已标注「免费资源 禁止商用」。本册为二次整理的纯文本/截图汇编，不作商业分发。

---
"""

DESC_PURE = ("本册**只收录题目**，不含答案与解析，适合直接打印做题。"
             "带「🖼 含图」标记的题目附原题截图，图下配有图注说明。")
DESC_FULL = ("本册收录**题目 + 答案 + 解析**，题目与解析同页对照，适合复盘与订正。"
             "解析内容按视频讲解原文整理，含关键公式与易错点提示。")


def main():
    ap = argparse.ArgumentParser(description="生成可打印题库 Markdown 与 JSON")
    ap.add_argument("--source", default=SRC, help="questions.jsonl 或 questions_ocr.jsonl")
    ap.add_argument("--tag", default="", help="输出文件名后缀，如 OCR（JSON 后缀自动转小写）")
    a = ap.parse_args()
    if os.path.isabs(a.source):
        src = a.source
    elif os.path.exists(os.path.join(ROOT, a.source)):
        src = os.path.join(ROOT, a.source)
    else:
        src = os.path.join(ROOT, "data", a.source)
    tag = f"_{a.tag}" if a.tag else ""
    json_tag = f"_{a.tag.lower()}" if a.tag else ""
    rows = [json.loads(l) for l in open(src, encoding="utf-8") if l.strip()]
    rows.sort(key=lambda r: (r["date"], r.get("bv", "")))
    seen, uniq = set(), []
    for r in rows:
        key = r["date"] + r["stem"][:20]
        if key in seen:
            continue
        seen.add(key)
        uniq.append(r)
    rows = uniq
    n_img = sum(1 for r in rows if r.get("img"))
    ctx = dict(first=rows[0]["date"], last=rows[-1]["date"], n=len(rows), n_img=n_img)

    for path, title, desc, wa in (
        (OUT_PURE.replace(".md", f"{tag}.md"), "纯题目版", DESC_PURE, False),
        (OUT_FULL.replace(".md", f"{tag}.md"), "题目+答案版", DESC_FULL, True),
    ):
        md = HEADER.format(title=title, desc=desc, **ctx) + "\n"
        md += "\n".join(render_question(i, r, wa) for i, r in enumerate(rows, 1))
        with open(path, "w", encoding="utf-8") as f:
            f.write(md)
        print(f"生成 {os.path.basename(path)}　{len(md)} 字符　约 {len(md)//1100+1} 页 A4")

    # 供程序 / HTTP 接口消费的结构化 JSON（保留可选的 table / stem2 / img_note 字段）
    export = []
    for r in rows:
        item = {
            "date": r["date"],
            "bv": r["bv"],
            "url": f"https://www.bilibili.com/video/{r['bv']}",
            "stem": r["stem"],
            "items": r.get("items") or [],
            "options": r.get("opts") or [],
            "answer": r.get("answer", ""),
            "analysis": r.get("analysis", ""),
            "images": [f"images/{r['bv']}.png"] if r.get("img") else [],
        }
        for opt_key in ("table", "stem2", "img_note"):
            if r.get(opt_key):
                item[opt_key] = r[opt_key]
        export.append(item)
    json_out = OUT_JSON.replace(".json", f"{json_tag}.json")
    with open(json_out, "w", encoding="utf-8") as f:
        json.dump({"count": len(export), "items": export}, f, ensure_ascii=False, indent=1)
    print(f"生成 {os.path.basename(json_out)}　{len(export)} 条　共 {n_img} 张图")


if __name__ == "__main__":
    main()
