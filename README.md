# hnust-net-daily

把 B 站合集「湖科大教书匠 · 2027 年 408 考研 计算机网络每日一题」整理成**可打印题库**与**结构化数据集**。

## ⚠️ 版权声明（请先读这段）

- 题目、选项、解析的**著作权均归原作者高军老师（B 站 @湖科大教书匠）所有**。
- 原视频明确标注「免费资源 · 禁止商用」。
- 本仓库只做**格式转换与整理**（视频截图 → 文字题库），不作任何形式的商业分发，也不代表原作者立场。
- 仅供个人复习使用。若你是权利人且不希望内容以这种方式留存，请提 issue，我会立即移除数据部分。

代码（`scripts/*.py`）以 MIT 协议开源；**题库数据部分不适用 MIT，随原作品版权**。

## 数据概览

| 项目 | 内容 |
| --- | --- |
| 合集 | [2027年 408考研 计网每日一题](https://space.bilibili.com/360996402/lists/9033415) |
| 范围 | 2026-09-07 — 2026-11-30，每日一题（周汇总长视频已剔除，内容与单题集重复） |
| 当前题量 | 78 题 |
| 含图题 | 10 道（拓扑图 / 星座图 / 波形图 / 时序图，图已从版面单独裁出，见 `images/`） |

## 题库成品

`docs/` 下四份 Markdown，内容相同、版式不同，可直接打印或导入笔记软件：

| 文件 | 说明 |
| --- | --- |
| [`docs/2027湖科大计网每日一题_纯题目.md`](docs/2027湖科大计网每日一题_纯题目.md) | 只有题目，留作答横线，约 18 页 A4 |
| [`docs/2027湖科大计网每日一题_题目+答案.md`](docs/2027湖科大计网每日一题_题目+答案.md) | 题目 + 答案 + 解析，约 74 页 A4 |
| [`docs/2027湖科大计网每日一题_纯题目_OCR.md`](docs/2027湖科大计网每日一题_纯题目_OCR.md) | 同上，OCR 全自动管线产出 |
| [`docs/2027湖科大计网每日一题_题目+答案_OCR.md`](docs/2027湖科大计网每日一题_题目+答案_OCR.md) | 同上，OCR 全自动管线产出 |

`data/` 下的数据文件：

| 文件 | 说明 |
| --- | --- |
| `data/questions.jsonl` | 人工视觉版数据集（含题干、选项、答案、解析） |
| `data/answers.jsonl` | 答案与解析源数据（按 `bv` 合并进题目） |
| `data/questions.json` | 人工版 JSON，供接口 / 程序消费 |
| `data/questions_ocr.jsonl`、`data/questions_OCR.json` | OCR 版数据集（全自动管线产出） |
| `data/2027湖科大每日一题_合集清单.csv` | 合集分集清单（日期、BV 号、时长、链接） |

两版并存的理由见文末「两套数据」。

## 目录结构

```
scripts/
  fetch_frames.py   抓合集清单 + 下载单题集 + 抽题目页(105s)/解析页(240s)截图
  extract.py        调 PaddleOCR-VL 批量 OCR，产出 page.md + 切图
  parse.py          OCR markdown → 结构化 JSONL（含 --compare 交叉校验）
  merge_answers.py  把 answers.jsonl 合并回 questions.jsonl
  crop_image.py     从题目页截图裁出题目区图（存到 images/）
  build_md.py       生成 docs/ 两版 markdown + data/ JSON

data/               结构化数据、合集清单
docs/               可打印题库（人工版 / OCR 版）
images/<BV>.png     含图题的题图
frames/             抽帧原图（本地中间产物，未入库）
ocr/                OCR 中间产物（本地中间产物，未入库）
```

`frames/`、`ocr/` 体积较大且属于中间产物，已列入 `.gitignore`，不随仓库分发；需要时按下面步骤本地重建。

## 复现 / 增量更新

```bash
# 1. 装依赖（uv）
uv sync

# 2. 抓帧：刷新合集清单 + 下载新增单题集 + 抽题目页/解析页截图
uv run python scripts/fetch_frames.py

# 3. OCR：调 PaddleOCR-VL-1.6，输出 markdown + 切图
echo 'PADDLE_OCR_TOKEN=你的token' > .env     # https://aistudio.baidu.com/paddleocr
uv run python scripts/extract.py

# 4. 结构化 + 交叉校验
uv run python scripts/parse.py --compare

# 5. 合并答案、裁图、生成题库
uv run python scripts/merge_answers.py
uv run python scripts/crop_image.py <BV号>      # 仅含图的新题
uv run python scripts/build_md.py
uv run python scripts/build_md.py --source data/questions_ocr.jsonl --tag OCR
```

`.env` 已在 `.gitignore` 中排除，切勿提交。

## 数据结构

`data/questions.jsonl` 每行一题：

```json
{
  "date": "2026-09-19",
  "bv": "BV1z9e26HE6N",
  "img": true,
  "stem": "在图（a）、图（b）各自所示的网络拓扑中……",
  "items": [],
  "opts": ["A. 图（a）：1，1；图（b）：1，3", "..."],
  "answer": "C",
  "analysis": "设备特性：集线器不隔离广播域……",
  "images": ["images/BV1z9e26HE6N.png"]
}
```

## 已知限制

- **3 道题没有答案字母**：09-24（差分曼彻斯特波形题）、10-01（IPv6 题）的解析页版面上本来就没标答案；11-07（FTP 通信过程）连题目页都只给了题干和时序图、没有 A～D 选项，答案按解析结论记为「n=3，d=21，被动模式（PASV）」。这三题 OCR 都提不出字母，比对时会显示不一致。
- **OCR 有零星错字**：如把「解得」认成「閣」，公式排版偶有错位。人工版已校对，OCR 版保留原样以便复现。
- **解析主体画在图里时 OCR 会漏**：如 11-11（TCP 三次握手）、11-12（TCP 连接释放）、11-19（各层校验方法分工图）、11-20（三层封装长度关系图）的解析主体是图或图内文字，OCR 只切出图、拿不到文字，OCR 版这几题的解析几乎为空；人工版按图逐字整理完整。
- **个别集时长不足 240 秒时解析页会提前**：模板是「题目页约 105s、解析页约 240s」，但 11-15 那集只有 172 秒，题目页占 0～128 秒、解析分三张幻灯片到片尾。此时 `t240.jpg` 按解析实际出现的位置取帧（11-15 取 t=160s），不能死等 240s。
- **路由条目这类尖括号内容 OCR 会整段丢掉**：11-29 的 `<N1, 4, R1>`、`<N1, 8, Rx>` 被当成标记吞掉，OCR 版题干和选项里这几处是空的；答案字母 A 不受影响，人工版完整。
- **含图判定**：10-12 被人工版判为含图（`img=true`），OCR 版未切出图（`img=false`），交叉校验会报一条不一致。
- **抓取依赖 B 站接口**：未登录只能取到 480P 画面，但对 PPT 截图足够。

## 两套数据

| | 人工视觉版 | OCR 版 |
| --- | --- | --- |
| 来源 | 逐帧看图人工整理 | `scripts/extract.py` + `scripts/parse.py` 全自动 |
| 答案准确 | 78/78 | 75/78（96%） |
| 可复现 | 否 | 是，同一批截图重跑逐字节一致 |
| 用途 | 日常使用（`build_md.py` 默认） | 重建、交叉校验 |

日常以人工版为准；OCR 版的价值在于换机器、换模型时能重建出一份 95% 相同的副本，以及每天自动交叉校验新题答案。

## License

代码 MIT（见 `LICENSE`）。题库内容版权归原作者，不适用 MIT，禁止商用与转载。
