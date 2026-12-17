# Academic Rebuttal

用于回应学术论文评审的 Codex Skill。输入论文片段、审稿意见和已有实验结果，按需获得中文策略、英文逐点回复、第二轮答复或写给领域主席的总结。含 [8 篇 ICLR 2025 的 OpenReview 讨论](references/openreview-cases.md)，以及[推荐系统常见质疑的证据检查](references/recsys.md)。

## 安装

把仓库放在 Codex 的技能目录下。以下命令在目标目录尚不存在时使用。私有仓库需要当前 GitHub 账号有读取权限。

```bash
git clone https://github.com/hongxicui111-eng/academic-rebuttal.git "${CODEX_HOME:-$HOME/.codex}/skills/academic-rebuttal"
```

新开 Codex 会话，输入 `$academic-rebuttal` 调用。核心写作流程无需安装 Python 依赖。可选的篇幅检查工具使用 Python 3 标准库。

## 试用

**梳理多位审稿人的意见**

```text
$academic-rebuttal 请结合附件的论文、三份评审和实验表，先用中文指出会动摇主结论的问题。
只选两个最值得做的对照，说明正反结果分别意味着什么。先不要写完整回复。
```

**写逐点回复**

```text
$academic-rebuttal 请根据评审原文和我提供的结果，分别写英文回复。
每位最多 2500 个字符，没有公共回复框。R2 和 R3 都质疑训练数据不一致。
新种子的实验仍在跑，请把待核实的内容单独留给我。
```

**处理二轮追问**

```text
$academic-rebuttal 对方追问 beam size 是否公平。我已附首轮回复、最新留言和解码配置。
请核对上轮是否说得过强，只写这次新增的回答，限 120 个英文单词。
```

## 从质疑到回复

假设评审问“提升会不会只是来自额外语料？”，并且稿件表 2 的前两行只用训练集，第三行才用了外部文本。下面是虚构数据下的示例。

> Rows 1 and 2 of Table 2 both use only the training split. On that comparison, recall rises from 0.241 to 0.248. Row 3 also uses external text, so we exclude it when estimating the gain under matched training data.

如果材料中缺少同设置的两行，技能会指出比较缺口，并将建议补做的实验与已完成的结论分开。见[更多中英对照示例](references/response-examples.md)和[完整工作流程](SKILL.md)。

## 本地检查篇幅

在仓库根目录运行。每个文件视为一个独立的提交框，共享限额请先合并成实际提交的文本。

```bash
python3 scripts/check_response.py --unit chars --limit 2500 reviewer-A.md reviewer-B.md
```

可选单位为 `chars`（Unicode 码点）、`utf16`（UTF-16 单元）、`bytes`（UTF-8 字节）和 `words`（按空白分词，近似）。工具保留原始换行和 Markdown，不联网、不修改文件。退出码 1 提醒检查超限、空白或疑似未填的标记，2 表示参数或读取错误。最终以对应会议投稿框计数为准。

案例用于学习论证方式。具体提交限制取决于当年会议要求，案例分数无法预测录用。技能生成草稿，不自动向 OpenReview 发送内容。
