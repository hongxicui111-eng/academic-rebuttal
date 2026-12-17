# 8 个 ICLR 2025 公开讨论实例

按当前评审的疑问选读。每节都附作者和评审的原始留言，可直接跳到对应讨论。下文是对论证动作的归纳。所有案例最终都获录用，不能据此推断某种写法一定提分。无需把案例标题、分数或链接放入给评审的回复。

## 1　创新性与公平性混在一起 · No Pose, No Problem

[审稿人 tg6H 的判断条件](https://openreview.net/forum?id=P4o9akekdf&noteId=s8ei3YPNmt) · [实验与设置](https://openreview.net/forum?id=P4o9akekdf&noteId=HMlXBF1HxZ) · [贡献边界](https://openreview.net/forum?id=P4o9akekdf&noteId=dxUgBAmzvm) · [评审跟进](https://openreview.net/forum?id=P4o9akekdf&noteId=qAYE9TQ8br)

作者澄清带星号的模型使用额外数据，另做同数据、同训练轮数、同分辨率的对照。回应创新性时承认架构常见，再指出新问题和对应实验。tg6H 明确表示改到 8 分。

**迁移**　把“已有对照被误读”和“确实缺少对照”分开。前者给行号与设置，后者补控制实验或缩小比较范围。即使效果领先，也需要单独说明相对最近工作的贡献。

## 2　多人反复问同一件事 · PatchSAE

[总回复](https://openreview.net/forum?id=imT03YXlG2&noteId=0AVQEbyfKo) · [修改索引](https://openreview.net/forum?id=imT03YXlG2&noteId=bE1RByHTPP) · [逐项回复](https://openreview.net/forum?id=imT03YXlG2&noteId=9ISRJUACsr) · [AC 总结](https://openreview.net/forum?id=imT03YXlG2&noteId=vLEpFdewX1)

作者将共性问题编号，列出图表变动，并将每条评审意见关联到具体章节。AC 确认四位评审均提高了评分。

**迁移**　写总览时用“疑问 → 新证据 → 位置”。个别回复保留直接答案。若评审不能互看回复，把必要证据写回每个相关提交框。

## 3　显著性、成本和扩展性 · MQL4GRec

[指标与检验](https://openreview.net/forum?id=v7YrIjpkTF&noteId=az09JFVcQ3) · [分阶段成本](https://openreview.net/forum?id=v7YrIjpkTF&noteId=dI9SR7WDne) · [rVKM 在 Questions 末尾记录 6→8](https://openreview.net/forum?id=v7YrIjpkTF&noteId=oIoElpU7ea)

作者把显著性结论限定到有相应证据的指标。对效率问题，分开量化、冲突处理、预训练、微调和推理。表中也保留了本方法微调慢于 TIGER 的结果。

**迁移**　先说代价发生在哪个阶段，再谈能否复用。根据当前实验的独立单位和配对方式选统计检验，不直接沿用案例中的检验方法。

## 4　审稿人提出更大的新方向 · AlphaRec

[原始建议](https://openreview.net/forum?id=eIJfOIMN9z&noteId=0yWQVoDoTT) · [两项小实验](https://openreview.net/forum?id=eIJfOIMN9z&noteId=NpwC65wiXL) · [评审跟进](https://openreview.net/forum?id=eIJfOIMN9z&noteId=9kKwc4SQpr)

作者把个性化建议拆成两个问题，分别用每个用户一个可学习参数、按历史生成动态意图来测试。第一项实验有升有降，第二项在特定数据集上改善。

**迁移**　当建议是换掉整个模块时，先找一个最小改动来测试核心假设。主动报告效果方向不一致的条件，避免将局部改善概括为普遍有效。

## 5　理论证明与近似误差 · FairDual

[理论和采样问题](https://openreview.net/forum?id=1PDz4Ny1N2&noteId=7bMV1e7Bje) · [SoKV 逐项反馈](https://openreview.net/forum?id=1PDz4Ny1N2&noteId=IgRdCTdJDy) · [REQg 的保留意见](https://openreview.net/forum?id=1PDz4Ny1N2&noteId=Z2R5YWp10j)

作者区分参数存在性与闭式解，说明后续论证所需的条件，另列不同采样量与全量计算的差距。两位评审对剩余局限看法不同。

**迁移**　指出争议发生在证明的哪一步，列出该步的前提并检查是否满足。存在性、可构造性、实际求解成本分开讨论。实验可衡量近似影响，无法替代缺失证明。

## 6　第二轮提出可能推翻解释的反例 · Safety Alignment

[新追问](https://openreview.net/forum?id=6Mxhg9PtDE&noteId=q3y5WEKbuD) · [第二轮回复](https://openreview.net/forum?id=6Mxhg9PtDE&noteId=86dZYBEMil) · [n9se 明确记录 6→10](https://openreview.net/forum?id=6Mxhg9PtDE&noteId=w3CRM9d5Rc)

评审认可了第一轮的大部分解释，又提出一个更具挑战性的反例。作者明确区分先前设置与新设置，验证该反例并交代剩余工作。

**迁移**　用一句话说明新反例预测什么，再写实际观察、评测范围及仍不能排除的解释。保留与前一轮不同的证据，删掉已解决问题的重复论述。

## 7　研究动机中的成本假设 · DPA-OMF

[评审问题](https://openreview.net/forum?id=8UFG9D8xeU&noteId=x1oXKJol9R) · [澄清主张](https://openreview.net/forum?id=8UFG9D8xeU&noteId=cz0L9gY06a) · [计时研究](https://openreview.net/forum?id=8UFG9D8xeU&noteId=14qMEjTWnS) · [评审跟进](https://openreview.net/forum?id=8UFG9D8xeU&noteId=axH3L64DqW)

作者测量了不同场景规模下的人工排序时间，把范围限定在人工标注随复杂度增长的负担。该测量无法直接比较新采集示范与人工排序的总成本。

**迁移**　把“贵”“难扩展”等判断改成明确的自变量和观察量。区分直接测得的数据、按规模外推的估计和没有测过的替代方案。

## 8　模糊评语和证据不足 · CLODE

[模糊评语](https://openreview.net/forum?id=Mn2qgIcIPS&noteId=mrvWYNxIBK) · [五组数据](https://openreview.net/forum?id=Mn2qgIcIPS&noteId=aA4h3QeSdB) · [另一位评审追问](https://openreview.net/forum?id=Mn2qgIcIPS&noteId=5uXRka9VlZ) · [作者更正](https://openreview.net/forum?id=Mn2qgIcIPS&noteId=aHKLG8H9a3) · [AC 的保留意见](https://openreview.net/forum?id=Mn2qgIcIPS&noteId=UYkKX6Q0QL)

面对“复杂场景需要更多结果”，作者给出具体场景和多项指标。在另一条讨论里，评审指出训练损失下降不足以排除过拟合，作者接受这一点并补充了更直接的曲线。AC 仍认为收敛性主张过强。

**迁移**　对含糊意见先说明采用的解释，给当前能支持的结论，再邀请对方具体说明。若原证据不回答问题，就换成更直接的证据或撤回该推论。设计新实验时使用验证集做模型选择，避免反复查看测试集调参。

---

以上链接指向 OpenReview 原始讨论。内容据 [ICLR 公开讨论存档](https://huggingface.co/datasets/MlouisBE/iclr-rebuttal-analysis/tree/main/data/raw) 核对。历史分数研究见 [Kargaran 等人的 ICLR Insights](https://github.com/papercopilot/iclr-insights)。此处提到的具体改分均以所引评审留言为准。
