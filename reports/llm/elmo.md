# Deep Contextualized Word Representations

> `elmo` · 2018 · `llm` · `major`

## 标题对照

- **English** — Deep Contextualized Word Representations
- **中文** — 深度语境化的词表示

## 一句话定位

从双向语言模型的多层隐状态构造上下文化词表示，弥合静态词向量与整模型预训练之间的关键阶段。

## 研究背景与问题

该工作位于语言模型路线，核心变量通常是预训练目标、模型/数据规模、适配方式、对齐或测试时推理。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Matthew E. Peters、Mark Neumann、Mohit Iyyer、Matt Gardner、Christopher Clark、Kenton Lee、Luke Zettlemoyer。

## 核心方法

从技术脉络看，核心设计可以概括为：从双向语言模型的多层隐状态构造上下文化词表示，弥合静态词向量与整模型预训练之间的关键阶段。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — We introduce a new type of deep contextualized word representation that models both (1) complex characteristics of word use (e.g., syntax and semantics), and (2) how these uses vary across linguistic contexts (i.e., to model polysemy).
>
> **中文** — 我们引入了一种新型的深度语境化单词表示，它可以模拟（1）单词使用的复杂特征（例如语法和语义），以及（2）这些使用在语言环境中如何变化（即，对一词多义进行建模）。

### 论文摘要（英文原文）

> We introduce a new type of deep contextualized word representation that models both (1) complex characteristics of word use (e.g., syntax and semantics), and (2) how these uses vary across linguistic contexts (i.e., to model polysemy). Our word vectors are learned functions of the internal states of a deep bidirectional language model (biLM), which is pre-trained on a large text corpus. We show that these representations can be easily added to existing models and significantly improve the state of the art across six challenging NLP problems, including question answering, textual entailment and sentiment analysis. We also present an analysis showing that exposing the deep internals of the pre-trained network is crucial, allowing downstream models to mix different types of semi-supervision signals.

### 论文摘要（中文翻译）

> 我们引入了一种新型的深度语境化单词表示，它可以模拟（1）单词使用的复杂特征（例如语法和语义），以及（2）这些使用在语言环境中如何变化（即，对一词多义进行建模）。我们的词向量是深度双向语言模型（biLM）内部状态的学习函数，该模型是在大型文本语料库上进行预训练的。我们表明，这些表示可以轻松添加到现有模型中，并显着提高六个具有挑战性的 NLP 问题的最新技术，包括问答、文本蕴涵和情感分析。我们还提出了一项分析，表明暴露预训练网络的深层内部结构至关重要，允许下游模型混合不同类型的半监督信号。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — We show that these representations can be easily added to existing models and significantly improve the state of the art across six challenging NLP problems, including question answering, textual entailment and sentiment analysis.
>
> **中文** — 我们表明，这些表示可以轻松添加到现有模型中，并显着提高六个具有挑战性的 NLP 问题的最新技术，包括问答、文本蕴涵和情感分析。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：从双向语言模型的多层隐状态构造上下文化词表示，弥合静态词向量与整模型预训练之间的关键阶段。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

预训练数据、算力和后训练细节往往难以完全复现；基准增益也不能自动推出事实可靠性、安全性或真实任务泛化。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`w2v`、`lstm`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/allenai/bilm-tf)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：记录 tokenizer、语料版本、有效 token 数、上下文长度和后训练阶段；基础模型、指令模型与解码策略必须分开比较。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/1802.05365)
- [官方代码仓库](https://github.com/allenai/bilm-tf)
