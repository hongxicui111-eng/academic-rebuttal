# 从争议到可粘贴的回复

以下均为虚构情境和独立撰写的英文示范，不是案例原文。选用论证方式时，必须用本次材料重新核对事实、版本和位置。无需逐字复用句式。

## 比较不公平，主表中其实有对应行

**材料**　审稿人担心额外语料解释了提升。表 2 的前两行只用训练集，第三行增加外部语料。新增语料有助于结果，未做其他消融。

**回复**

> Rows 1 and 2 of Table 2 both use only the training split. On that comparison, recall rises from 0.241 to 0.248. Row 3 also uses external text, so we exclude it when estimating the gain under matched training data.

**取舍**　点名能比较的两行和需要排除的一行。若前两行还有其他差别，不能声称识别了某个模块的独立贡献。

## 审稿人指出遗漏的近邻工作

**材料**　前作与本稿都采用相同形式的编码器。本文在推理阶段放宽输入要求，现有试验只在两个数据集上做过。已查阅前作，尚未修改稿件。

**回复**

> We agree that the encoder design is shared with the prior work. The distinction concerns the inputs required at inference. Our model operates without user profiles, as evaluated on both datasets in Table 3. We propose to narrow the contribution statement to this setting.

**取舍**　用能核对的输入要求解释区别。若只知道评审给出的论文名，先核实相关段落，再比较方法。

## 共享争议与逐人限额

**材料**　两位评审都关心额外数据，第二位还询问缺失元数据的影响。总回复可见，但两个问题需要不同证据。

**总回复**

> **G1. Training data.** Table 2 separates the training-only comparison (rows 1–2) from external-text pretraining (row 3). The training-only recall difference is 0.007.

**给第二位评审**

> **Q2. Missing metadata.** The gain in G1 does not require external pretraining. It still relies on item titles. We have not evaluated missing titles, so the result applies only when those fields are available.

**取舍**　相似的措辞可能指向不同的假设。共享结论保留，新增条件单独回答。若 G1 对该评审不可见，直接写出表号和对照。

## 一项实验尚未完成

**材料**　只有一个随机种子的结果。评审要求报告方差，补跑尚未返回。

**回复**

> Table 4 reports one training run per method. This supports the observed difference for that run. It leaves variation across seeds unresolved, so we cannot claim that the gain is consistent across runs.

**留给作者**　若补跑完成且规则允许，核对种子集合、匹配条件、平均值和离散程度后替换该段。若均值方向反转，同步收窄摘要和给 AC 的总结。禁止把预计数值填进正文。

## 第二轮发现第一轮答非所问

**材料**　第一轮给了吞吐量，评审追问在线单请求 p95；已有测量无法恢复单请求分布。

**回复**

> Our earlier reply reported batch throughput. You asked about the 95th percentile of single-request latency. We did not record per-request timings, so the available measurements cannot answer that question. We therefore limit the efficiency claim to batch inference.

**取舍**　直接更正，说明缺少的观察。若后来取得测量，补上设备、批大小、请求数和结果，删除过时陈述。

## 给 AC 的总结

**材料**　R1 确认数据问题已解决，R2 仍关心跨域泛化。作者已修改第 5 节，尚无跨域试验。

> The main concerns were the use of external data and the scope of the evaluation. R1 confirmed that the matched-data comparison in Table 2 resolves the first concern. R2’s cross-domain question remains open. Section 5 now limits the conclusion to the two evaluated domains.

**取舍**　只有对方明确表态才写 confirmed。若只是作者给出回复，将首个确认句改为 “We provided the matched-data comparison in Table 2.” 不把作者的说明写成评审共识。
