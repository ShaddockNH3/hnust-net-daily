# hnust-net-daily

从 B 站合集自动抓取「湖科大教书匠 · 2027 年 408 考研 计算机网络每日一题」，整理成可打印题库与结构化数据集。

## ⚠️ 版权声明（请先读这段）

- 题目、选项、解析的**著作权均归原作者高军老师（B 站 @湖科大教书匠）所有**。
- 原视频明确标注「免费资源 · 禁止商用」。
- 本仓库只做**格式转换与整理**（视频截图 → 文字题库），不作任何形式的商业分发，也不代表原作者立场。
- 仅供个人复习使用。若你是权利人且不希望内容以这种方式留存，请提 issue，我会立即移除数据部分。

代码（`*.py`）以 MIT 协议开源；**题库数据部分不适用 MIT，随原作品版权**。

## 数据概览

| 项目 | 内容 |
| --- | --- |
| 合集 | [2027年 408考研 计网每日一题](https://space.bilibili.com/360996402/lists/9033415) |
| 范围 | 2026-09-07 起，每日更新（周汇总集已剔除，内容与单题集重复） |
| 当前题量 | 61 题 |
| 含图题 | 10 道（拓扑图 / 星座图 / 波形图 / 时序图，图已从版面单独切出） |

## 产出

| 文件 | 说明 |
| --- | --- |
| `2027湖科大计网每日一题_纯题目.md` | 只有题目，留作答横线，约 15 页 A4 |
| `2027湖科大计网每日一题_题目+答案.md` | 题目 + 答案 + 解析，约 44 页 A4 |
| `*_OCR.md` | 同一份内容的 OCR 版（全自动管线产出，可复现） |
| `questions.json` | 人工视觉版数据集 |
| `questions_OCR.json` | OCR 版数据集，供接口消费 |

两版并存的理由见文末「两套数据」。

## 复现

```bash
# 1. 装依赖（uv）
uv sync

# 2. 抓帧：拉合集清单 + 下载单题集 + 抽题目页(t=105s)/解析页(t=240s)截图
uv run python fetch_frames.py

# 3. OCR：调 PaddleOCR-VL-1.6，输出 markdown + 自动切图
echo 'PADDLE_OCR_TOKEN=你的token' > .env     # https://aistudio.baidu.com/paddleocr
uv run python extract.py

# 4. 结构化：把 markdown 解析成题干/选项/答案/解析
uv run python parse.py --compare

# 5. 出题库
uv run python build_md.py --source questions_ocr.jsonl --tag OCR
```

`frames/` 与 `ocr/` 已随仓库提交，所以第 2、3 步可直接跳过——即使原视频下架也能重建。

**可复现性**：同一批截图重跑 OCR，输出逐字节一致（已实测 10/10 帧）。唯一的不确定性是网络失败，重试即可。

## 目录结构

```
fetch_frames.py    抓合集清单 + 抽帧（题目页 105s / 解析页 240s）
extract.py         PaddleOCR-VL 批量 OCR，产出 page.md + 切图
parse.py           markdown → 结构化 JSONL（正则，含 --compare 校验）
crop_image.py      整页裁图（人工视觉版的备选方案）
build_md.py        生成两版 markdown + JSON
merge_answers.py   把答案合并回题目

frames/<BV>/t105.jpg   题目页截图
frames/<BV>/t240.jpg   解析页截图
ocr/<BV>/t105/page.md  OCR 文本（含 <img src="imgs/..."> 引用）
ocr/<BV>/t105/imgs/    版面里切出来的图
```

## 数据结构

```json
{
  "date": "2026-09-19",
  "bv": "BV1z9e26HE6N",
  "url": "https://www.bilibili.com/video/BV1z9e26HE6N",
  "stem": "在图（a）、图（b）各自所示的网络拓扑中……",
  "items": [],
  "options": ["A. 图（a）：1，1；图（b）：1，3", "..."],
  "answer": "C",
  "analysis": "设备特性：集线器不隔离广播域……",
  "images": ["images/BV1z9e26HE6N.png"]
}
```

## 已知限制

- **3 道题没有答案字母**：09-24（差分曼彻斯特波形题）、10-01（IPv6 题）的解析页版面上本来就没标答案；11-07（FTP 通信过程）连题目页都只给了题干和时序图、没有 A～D 选项，答案按解析结论记为「n=3，d=21，被动模式（PASV）」。这三题 OCR 都提不出字母，比对时会显示不一致。
- **OCR 有零星错字**：如把「解得」认成「閣」，公式排版偶有错位。人工版已校对，OCR 版保留原样以便复现。
- **解析主体画在图里时 OCR 会漏**：如 11-11（TCP 三次握手）的解析正文与状态机合在一张图内，OCR 只切出图、拿不到文字，OCR 版该题解析仅剩底部「TCP 规定」两条；人工版完整。
- **抓取依赖 B 站接口**：未登录只能取到 480P 画面，但对 PPT 截图足够。

## 两套数据

| | 人工视觉版 | OCR 版 |
| --- | --- | --- |
| 来源 | 逐帧看图人工整理 | `extract.py` + `parse.py` 全自动 |
| 答案准确 | 61/61 | 58/61（95%） |
| 可复现 | 否 | 是，逐字节一致 |
| 用途 | 日常使用（`build_md.py` 默认） | 重建、交叉校验 |

日常以人工版为准；OCR 版的价值在于**换机器、换模型时能重建出一份 95% 相同的副本**，以及每天自动交叉校验新题答案。

## License

代码 MIT（见 `LICENSE`）。题库内容版权归原作者，不适用 MIT，禁止商用与转载。
