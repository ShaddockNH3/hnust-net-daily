# hnust-net-daily

面向 2027 考研 408 的 Python/uv 工具集与非官方整理题库，将 B 站「湖科大教书匠」《计网每日一题》转为可打印 Markdown 与结构化 JSON/JSONL。

> [!IMPORTANT]
> **版权与免责声明（请先阅读）**
>
> - 本仓库为**非官方整理**。题目、选项、解析及题图的著作权均归原作者**高军老师（B 站 `@湖科大教书匠`，湖南科技大学）**所有。
> - 原视频明确标注「免费资源 · 禁止商用」。本仓库仅做格式转换与学习整理（视频截图 → 文本题库），不作任何商业分发，也不代表原作者立场。
> - 仅供个人考研复习使用。若您是权利人且不希望内容以这种方式留存，请提交 Issue，我将立即移除题库数据与图片。
> - 代码（`scripts/*.py`）采用 MIT 协议开源；**题库数据与图片不适用 MIT**。

## 目录

- [数据概览](#数据概览)
- [成品与文件说明](#成品与文件说明)
- [目录结构](#目录结构)
- [快速开始](#快速开始)
- [脚本与参数](#脚本与参数)
- [用 AI Agent Harness 自动每日更新](#用-ai-agent-harness-自动每日更新)
- [数据结构](#数据结构)
- [两套数据对比](#两套数据对比)
- [已知限制](#已知限制)
- [致谢](#致谢)
- [License](#license)

## 数据概览

| 项目 | 内容 |
| --- | --- |
| 适用考试 | 2027 年全国硕士研究生招生考试 · 计算机 408（计算机网络） |
| 原合集 | [2027 年 408 考研 计网每日一题](https://space.bilibili.com/360996402/lists/9033415) |
| 收录范围 | `2026-09-07` — `2026-11-30` |
| 当前题量 | 78 题（已剔除 7 个时长 ≥ 600 秒的周汇总长视频） |
| 含图题 | 10 题（拓扑图 / 星座图 / 波形图 / 时序图等，已裁图存至 `images/<BV>.png`） |
| 识别方案 | 人工视觉校对版 + `PaddleOCR-VL-1.6` 自动版并存 |

## 成品与文件说明

`docs/` 下提供四份可打印或导入笔记软件的 Markdown 题库：

| 文件 | 版本 | 内容与估算页数 |
| --- | --- | --- |
| [`docs/2027湖科大计网每日一题_纯题目.md`](docs/2027湖科大计网每日一题_纯题目.md) | 人工视觉版 | 仅题目与作答横线，约 18 页 A4 |
| [`docs/2027湖科大计网每日一题_题目+答案.md`](docs/2027湖科大计网每日一题_题目+答案.md) | 人工视觉版 | 题目 + 答案 + 解析，约 74 页 A4 |
| [`docs/2027湖科大计网每日一题_纯题目_OCR.md`](docs/2027湖科大计网每日一题_纯题目_OCR.md) | OCR 自动版 | 仅题目与作答横线，约 17 页 A4 |
| [`docs/2027湖科大计网每日一题_题目+答案_OCR.md`](docs/2027湖科大计网每日一题_题目+答案_OCR.md) | OCR 自动版 | 题目 + 答案 + 解析，约 45 页 A4 |

`data/` 下提供结构化数据集与合集清单：

| 文件 | 说明 |
| --- | --- |
| [`data/questions.jsonl`](data/questions.jsonl) | 人工视觉版主数据集（含题干、表格、选项、答案、解析） |
| [`data/answers.jsonl`](data/answers.jsonl) | 答案与解析源数据（按 `bv` 合并进 `questions.jsonl`） |
| [`data/questions.json`](data/questions.json) | 人工视觉版导出 JSON（含 B 站链接及可选 `table` / `stem2` / `img_note`） |
| [`data/questions_ocr.jsonl`](data/questions_ocr.jsonl) | OCR 自动版数据集（由 `scripts/parse.py` 生成） |
| [`data/questions_ocr.json`](data/questions_ocr.json) | OCR 自动版导出 JSON（由 `scripts/build_md.py --tag OCR` 生成） |
| [`data/2027湖科大每日一题_合集清单.csv`](data/2027湖科大每日一题_合集清单.csv) | 合集全量分集清单（含 85 集，日期 / 标题 / BV 号 / 时长 / 播放 / 链接） |

## 目录结构

```text
hnust-net-daily/
├── scripts/
│   ├── fetch_frames.py   刷新合集清单、下载新增单题集并抽取题目页(105s)/解析页(240s)帧
│   ├── extract.py        调用 PaddleOCR-VL-1.6 批量识别截图，产出 page.md 与切图
│   ├── parse.py          解析 OCR Markdown 为 questions_ocr.jsonl（支持交叉校验）
│   ├── merge_answers.py  将 answers.jsonl 按 bv 合并回 questions.jsonl
│   ├── crop_image.py     从题目页截图裁出题目区域 PNG 至 images/<BV>.png
│   └── build_md.py       生成 docs/ 两版 Markdown 与 data/ JSON
├── data/                 结构化题库数据与合集清单
├── docs/                 可打印 Markdown 题库（人工版 / OCR 版）
├── images/               含图题的题目页裁图（<BV>.png，共 10 张）
├── frames/               抽帧原图（本地中间产物，已忽略）
├── ocr/                  OCR 中间产物（本地中间产物，已忽略）
├── pyproject.toml        Python 依赖声明（uv 管理）
├── uv.lock               依赖锁定文件
└── LICENSE               MIT 许可证（仅适用于代码）
```

`frames/` 与 `ocr/` 属于体积较大的本地中间产物，已写入 `.gitignore`；如需本地复现或增量抓取，请按下方步骤重建。

## 快速开始

需要 Python `>=3.11` 与 [`uv`](https://docs.astral.sh/uv/)。

```bash
# 1. 安装依赖
uv sync

# 2. 抓取：刷新合集清单、下载新增单题集并抽帧（默认 t=105s、t=240s）
uv run python scripts/fetch_frames.py

# 3. OCR：配置 PaddleOCR token 后批量识别（https://aistudio.baidu.com/paddleocr）
echo 'PADDLE_OCR_TOKEN=你的token' > .env
uv run python scripts/extract.py

# 4. 结构化解析并与人工版交叉校验
uv run python scripts/parse.py --compare

# 5. 合并人工答案、裁图（仅含图新题），重新生成题库与 JSON
uv run python scripts/merge_answers.py
uv run python scripts/crop_image.py <BV号>
uv run python scripts/build_md.py
uv run python scripts/build_md.py --source data/questions_ocr.jsonl --tag OCR
```

> 切勿提交 `.env` 与 `.cache/`（已在 `.gitignore` 中排除）。

### 抓取 2028 季或其他合集

本仓库当前固定抓取 2027 季合集（`SEASON_ID = 9033415`）。若后续要改抓 2028 季或其他 B 站合集，需自行同步修改以下三处配置：

- `scripts/fetch_frames.py`：`MID`、`SEASON_ID` 与 `CSV_PATH` 文件名
- `scripts/parse.py`：`CSV` 文件名（与上面保持一致）
- `scripts/build_md.py`：`OUT_PURE`、`OUT_FULL` 文件名与 `HEADER` 中的年份 / 合集名

## 脚本与参数

| 脚本 | 作用 | 常用参数 |
| --- | --- | --- |
| `scripts/fetch_frames.py` | 抓合集清单、下载单题集并抽帧 | `--test`（仅跑首/中/尾 3 集）、`--date YYYY-MM-DD`、`--no-refresh` |
| `scripts/extract.py` | 调用 PaddleOCR-VL-1.6 识别帧图 | `--bv <BV号>`、`--workers 4`（默认 4 并发） |
| `scripts/parse.py` | 将 OCR 输出解析为结构化 JSONL | `--compare`（与人工版比对答案 / 选项 / 含图判定） |
| `scripts/merge_answers.py` | 把 `answers.jsonl` 合并进 `questions.jsonl` | 无 |
| `scripts/crop_image.py` | 按版面比例裁出题目区 PNG | `<BV号> [<BV号> ...]` |
| `scripts/build_md.py` | 生成两版 Markdown 题库及导出 JSON | `--source <path>`、`--tag OCR`（JSON 后缀自动转小写） |

## 用 AI Agent Harness 自动每日更新

在支持定时任务、终端命令与看图能力的 AI Agent Harness（例如 Antigravity、WorkBuddy 等）中，可以配置每日定时任务（如 `21:30`）执行增量爬取、看图校对与题库重建。若本仓库 2027 季已停更，改抓 2028 季或其他合集时同样可直接复用。

可参考以下提示词模板：

```text
请执行湖科大计网每日一题的增量抓取与整理：
1. 运行 `uv run python scripts/fetch_frames.py` 刷新合集清单并下载新增单题集（自动跳过 ≥600s 的周汇总）。若无新增单题集，直接汇报并结束，不要提交仅播放数变动的 CSV；若已连续多日无新集，提示我人工核对是否停更或换合集。
2. 对新增单题集运行 `uv run python scripts/extract.py` 和 `uv run python scripts/parse.py --compare`。
3. 直接查看每道新题的 `frames/<BV>/t105.jpg` 与 `t240.jpg`，确认两张图为同一题（若撞上画面过渡或短视频越界导致抽帧失败，请重新定位稳定帧）。人工校对并写入 `data/questions.jsonl` 与 `data/answers.jsonl`；含图题执行 `uv run python scripts/crop_image.py <BV>`。
4. 排版约定：解析内不要使用 Markdown 表格与 `$$` 块，公式统一用行内 `$...$`；无选项题将 `opts` 留空、`answer` 写结论，不编造选项。
5. 运行 `uv run python scripts/merge_answers.py`、两次 `uv run python scripts/build_md.py`（默认人工版与 `--source data/questions_ocr.jsonl --tag OCR`）及 `uv run python scripts/parse.py --compare`。
6. 仅汇报新增日期、BV 号、题量变化、新题 OCR 对比结果与异常情况；默认保留本地改动，待确认后再 commit/push（如需无人值守自动提交，可自行放开此条）。
```

## 数据结构

`data/questions.jsonl` 每行一题（示例为 `2026-09-19`，`BV1z9e26HE6N`）：

```json
{
  "date": "2026-09-19",
  "bv": "BV1z9e26HE6N",
  "img": true,
  "stem": "在图（a）、图（b）各自所示的网络拓扑中……",
  "items": [],
  "opts": ["A. 图（a）：1，1；图（b）：1，3", "..."],
  "answer": "C",
  "analysis": "设备特性：集线器不隔离广播域……"
}
```

部分题目还包含可选字段；由 `scripts/build_md.py` 导出的 `data/questions.json` 会额外附带 `url` 与 `images`，并将 `opts` 映射为 `options`：

| 字段 | 出现位置 | 说明 |
| --- | --- | --- |
| `table` | 可选（`questions.jsonl`、`questions.json`） | 结构化表格 `{ "head": [...], "rows": [[...]] }`（如路由表题 `09-15`、`11-09`） |
| `stem2` | 可选（`questions.jsonl`、`questions.json`） | 表格或图后衔接的提问句（如 `09-15`） |
| `img_note` | 可选（`questions.jsonl`、`questions.json`） | 题图说明文字（9 道含图题） |
| `url` | `questions.json`、`questions_ocr.json` | 对应 B 站视频地址 |
| `images` | `questions.json`、`questions_ocr.json`、`questions_ocr.jsonl` | JSON 导出统一为 `images/<BV>.png`；`questions_ocr.jsonl` 保留 `ocr/...` 原始切图路径 |

## 两套数据对比

| 维度 | 人工视觉版 | OCR 自动版 |
| --- | --- | --- |
| 来源 | 逐帧看图人工整理与校对 | `scripts/extract.py` + `scripts/parse.py` 全自动 |
| 答案一致 / 准确 | 78/78 | 75/78（96%） |
| 四选项齐全 | 77/78（`11-07` 原题无选项） | 77/78（99%） |
| 含图判定一致 | — | 77/78（99%，仅 `10-12` 不一致） |
| 可复现性 | 否 | 是（同一批截图重跑一致） |
| 适用场景 | 日常刷题与复盘（`build_md.py` 默认） | 全自动重建与新题交叉校验 |

## 已知限制

- **3 道题 OCR 无法提取答案字母**：`09-24`（曼彻斯特转差分曼彻斯特波形题）与 `10-01`（IPv6 首部字段题）的解析页版面未直接标出选项字母，人工版已据解析分别补为 `C`、`D`；`11-07`（FTP 通信过程）原题目页仅给题干与时序图、无 A～D 选项，人工版按解析结论记为 `n=3，d=21，FTP 采用被动模式（PASV）`。
- **OCR 存在零星错字与排版偏差**：如偶见错别字或公式位置偏移。人工版已校对，OCR 版保持管线原样输出以便复现。
- **解析主体画在图内时 OCR 会漏字**：如 `11-11`（TCP 三次握手）、`11-12`（TCP 连接释放）、`11-19`（各层校验方法分工图）、`11-20`（三层封装长度关系图）的解析主体位于图中，OCR 仅能提取少量文字；人工版已补全。
- **个别短视频解析页提前出现**：默认按 `t=105s`（题目页）与 `t=240s`（解析页）抽帧；`11-15` 全长仅 172 秒，需按解析实际出现时刻取帧（该集为 `t=160s`）。
- **含图判定差异**：`10-12`（UDP 首部字段布局图）人工版标为 `img=true`，OCR 版未切出图（`img=false`），交叉校验会提示 1 条差异。
- **路由条目尖括号问题（已修复）**：早期 `parse.py` 曾把 `<N1, 4, R1>` 等 RIP 路由条目误当 HTML 标签清除；现已改为仅剥离白名单 HTML 标签，重新解析后 `11-29` 已完整保留。
- **清晰度依赖 B 站未登录接口**：未登录通常仅能拉取 480P 视频流，但对幻灯片题干截图已足够辨认。

## 致谢

- 感谢湖南科技大学**高军老师（B 站 `@湖科大教书匠`）**免费分享高质量 408《计算机网络》每日一题讲解。
- 感谢 `PaddleOCR-VL-1.6` 提供版面分析与 OCR 识别能力。

## License

- 源代码（`scripts/*.py`）：[MIT License](LICENSE)
- 题库文本、数据文件（`data/`、`docs/`）与题图（`images/`）：版权归原作者高军老师所有，不适用 MIT，禁止商用与未经授权转载。
