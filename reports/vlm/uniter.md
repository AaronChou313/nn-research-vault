# UNITER: UNiversal Image-TExt Representation Learning

> `uniter` · 2020 · `vlm` · `milestone`

## 标题对照

- **English** — UNITER: UNiversal Image-TExt Representation Learning
- **中文** — UNITER：通用图像文本表示学习

## 一句话定位

在单流跨模态 Transformer 中联合图文匹配、掩码建模和词区对齐，形成早期 VLP 的强标准配方。

## 研究背景与问题

该工作位于视觉语言路线，需要同时处理视觉表征、跨模态对齐以及理解或生成接口。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Yen-Chun Chen、Linjie Li、Licheng Yu、Ahmed El Kholy、Faisal Ahmed、Zhe Gan、Yu Cheng、Jingjing Liu。

## 核心方法

从技术脉络看，核心设计可以概括为：在单流跨模态 Transformer 中联合图文匹配、掩码建模和词区对齐，形成早期 VLP 的强标准配方。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — In this paper, we introduce UNITER, a UNiversal Image-TExt Representation, learned through large-scale pre-training over four image-text datasets (COCO, Visual Genome, Conceptual Captions, and SBU Captions), which can power heterogeneous downstream V+L tasks with joint multimodal embeddings.
>
> **中文** — 在本文中，我们介绍了 UNITER，一种通用图像文本表示，通过对四个图像文本数据集（COCO、Visual Genome、Conceptual Captions 和 SBU Captions）进行大规模预训练来学习，它可以通过联合多模态嵌入为异构下游 V+L 任务提供支持。

### 论文摘要（英文原文）

> Joint image-text embedding is the bedrock for most Vision-and-Language (V+L) tasks, where multimodality inputs are simultaneously processed for joint visual and textual understanding. In this paper, we introduce UNITER, a UNiversal Image-TExt Representation, learned through large-scale pre-training over four image-text datasets (COCO, Visual Genome, Conceptual Captions, and SBU Captions), which can power heterogeneous downstream V+L tasks with joint multimodal embeddings. We design four pre-training tasks: Masked Language Modeling (MLM), Masked Region Modeling (MRM, with three variants), Image-Text Matching (ITM), and Word-Region Alignment (WRA). Different from previous work that applies joint random masking to both modalities, we use conditional masking on pre-training tasks (i.e., masked language/region modeling is conditioned on full observation of image/text). In addition to ITM for global image-text alignment, we also propose WRA via the use of Optimal Transport (OT) to explicitly encourage fine-grained alignment between words and image regions during pre-training. Comprehensive analysis shows that both conditional masking and OT-based WRA contribute to better pre-training. We also conduct a thorough ablation study to find an optimal combination of pre-training tasks. Extensive experiments show that UNITER achieves new state of the art across six V+L tasks (over nine datasets), including Visual Question Answering, Image-Text Retrieval, Referring Expression Comprehension, Visual Commonsense Reasoning, Visual Entailment, and NLVR$^2$. Code is available at https://github.com/ChenRocks/UNITER.

### 论文摘要（中文翻译）

> 联合图像文本嵌入是大多数视觉和语言 (V+L) 任务的基础，其中同时处理多模态输入以实现联合视觉和文本理解。在本文中，我们介绍了 UNITER，一种通用图像文本表示，通过对四个图像文本数据集（COCO、Visual Genome、Conceptual Captions 和 SBU Captions）进行大规模预训练来学习，它可以通过联合多模态嵌入为异构下游 V+L 任务提供支持。我们设计了四个预训练任务：掩码语言建模（MLM）、掩码区域建模（MRM，具有三个变体）、图像文本匹配（ITM）和单词区域对齐（WRA）。与之前将联合随机掩蔽应用于两种模态的工作不同，我们在预训练任务中使用条件掩蔽（即，掩蔽语言/区域建模以图像/文本的全面观察为条件）。除了用于全局图像文本对齐的 ITM 之外，我们还通过使用最佳传输（OT）提出 WRA，以明确鼓励预训练期间单词和图像区域之间的细粒度对齐。综合分析表明，条件掩蔽和基于 OT 的 WRA 都有助于更好的预训练。我们还进行了彻底的消融研究，以找到预训练任务的最佳组合。大量实验表明，UNITER 在 6 个 V+L 任务（超过 9 个数据集）上实现了新的技术水平，包括视觉问答、图像文本检索、引用表达理解、视觉常识推理、视觉蕴涵和 NLVR$^2$。代码可在 https://github.com/ChenRocks/UNITER 获取。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Extensive experiments show that UNITER achieves new state of the art across six V+L tasks (over nine datasets), including Visual Question Answering, Image-Text Retrieval, Referring Expression Comprehension, Visual Commonsense Reasoning, Visual Entailment, and NLVR$^2$.
>
> **中文** — 大量实验表明，UNITER 在 6 个 V+L 任务（超过 9 个数据集）上实现了新的技术水平，包括视觉问答、图像文本检索、引用表达理解、视觉常识推理、视觉蕴涵和 NLVR$^2$。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：在单流跨模态 Transformer 中联合图文匹配、掩码建模和词区对齐，形成早期 VLP 的强标准配方。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `milestone`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

图文共现不等于细粒度视觉接地，模型容易借助语言先验作答；分辨率、OCR、空间关系和幻觉需要单独评测。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`visualbert`、`bert`。
- 后续工作：`oscar`、`albef`。
- 分类：`milestone`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/ChenRocks/UNITER)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：锁定视觉编码器、输入分辨率/图像切片方式、连接器和语言模型版本；同时测试视觉接地与语言先验对照。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/1909.11740)
- [官方代码仓库](https://github.com/ChenRocks/UNITER)
