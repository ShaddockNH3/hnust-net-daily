#!/usr/bin/env python3
"""把 data/answers.jsonl 中的答案与解析合并进 data/questions.jsonl（按 bv 匹配，原地更新）。

用法:
  uv run python scripts/merge_answers.py
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Q = os.path.join(ROOT, "data", "questions.jsonl")
A = os.path.join(ROOT, "data", "answers.jsonl")


def main():
    qs = [json.loads(l) for l in open(Q, encoding="utf-8") if l.strip()]
    if not os.path.exists(A):
        print("no answers.jsonl")
        return
    ans = {}
    for l in open(A, encoding="utf-8"):
        if l.strip():
            r = json.loads(l)
            ans[r["bv"]] = r
    hit = 0
    for q in qs:
        a = ans.get(q.get("bv"))
        if a:
            q["answer"] = a.get("answer", "").strip()
            q["analysis"] = a.get("analysis", "").strip()
            hit += 1
    with open(Q, "w", encoding="utf-8") as f:
        for q in qs:
            f.write(json.dumps(q, ensure_ascii=False) + "\n")
    print(f"合并完成：{hit}/{len(qs)} 题已补答案与解析")


if __name__ == "__main__":
    main()
