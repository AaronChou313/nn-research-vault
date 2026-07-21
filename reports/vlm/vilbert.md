# ViLBERT: Pretraining Task-Agnostic Visiolinguistic Representations

> `vilbert` · 2019 · `vlm` · `major`

## 标题对照

- **English** — ViLBERT: Pretraining Task-Agnostic Visiolinguistic Representations
- **中文** — ViLBERT：预训练任务无关的视觉语言表示

## 一句话定位

双流 Transformer 以共同注意力联合建模区域视觉特征与文本。

## 研究背景与问题

该工作位于视觉语言路线，需要同时处理视觉表征、跨模态对齐以及理解或生成接口。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Jiasen Lu、Dhruv Batra、Devi Parikh、Stefan Lee。

## 核心方法

从技术脉络看，核心设计可以概括为：双流 Transformer 以共同注意力联合建模区域视觉特征与文本。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — We present ViLBERT (short for Vision-and-Language BERT), a model for learning task-agnostic joint representations of image content and natural language.
>
> **中文** — 我们提出了 ViLBERT（视觉和语言 BERT 的缩写），这是一种用于学习图像内容和自然语言的任务无关联合表示的模型。

> **English** — We pretrain our model through two proxy tasks on the large, automatically collected Conceptual Captions dataset and then transfer it to multiple established vision-and-language tasks -- visual question answering, visual commonsense reasoning, referring expressions, and caption-based image retrieval -- by making only minor additions to the base architecture.
>
> **中文** — 我们通过在自动收集的大型概念字幕数据集上的两个代理任务来预训练我们的模型，然后通过仅对基础架​​构进行少量添加，将其转移到多个已建立的视觉和语言任务——视觉问答、视觉常识推理、指称表达和基于字幕的图像检索。

### 论文摘要（英文原文）

> We present ViLBERT (short for Vision-and-Language BERT), a model for learning task-agnostic joint representations of image content and natural language. We extend the popular BERT architecture to a multi-modal two-stream model, pro-cessing both visual and textual inputs in separate streams that interact through co-attentional transformer layers. We pretrain our model through two proxy tasks on the large, automatically collected Conceptual Captions dataset and then transfer it to multiple established vision-and-language tasks -- visual question answering, visual commonsense reasoning, referring expressions, and caption-based image retrieval -- by making only minor additions to the base architecture. We observe significant improvements across tasks compared to existing task-specific models -- achieving state-of-the-art on all four tasks. Our work represents a shift away from learning groundings between vision and language only as part of task training and towards treating visual grounding as a pretrainable and transferable capability.

### 论文摘要（中文翻译）

> 我们提出了 ViLBERT（视觉和语言 BERT 的缩写），这是一种用于学习图像内容和自然语言的任务无关联合表示的模型。我们将流行的 BERT 架构扩展到多模态双流模型，在单独的流中处理视觉和文本输入，这些流通过共同注意转换器层进行交互。我们通过在自动收集的大型概念字幕数据集上的两个代理任务来预训练我们的模型，然后通过仅对基础架​​构进行少量添加，将其转移到多个已建立的视觉和语言任务——视觉问答、视觉常识推理、指称表达和基于字幕的图像检索。与现有的特定于任务的模型相比，我们观察到跨任务的显着改进——在所有四项任务上都实现了最先进的水平。我们的工作代表了一种转变，即从仅将视觉和语言之间的学习基础作为任务训练的一部分，转向将视觉基础视为可预训练和可转移的能力。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — We observe significant improvements across tasks compared to existing task-specific models -- achieving state-of-the-art on all four tasks.
>
> **中文** — 与现有的特定于任务的模型相比，我们观察到跨任务的显着改进——在所有四项任务上都实现了最先进的水平。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：双流 Transformer 以共同注意力联合建模区域视觉特征与文本。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

图文共现不等于细粒度视觉接地，模型容易借助语言先验作答；分辨率、OCR、空间关系和幻觉需要单独评测。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`bert`、`resnet`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/facebookresearch/vilbert-multi-task)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：锁定视觉编码器、输入分辨率/图像切片方式、连接器和语言模型版本；同时测试视觉接地与语言先验对照。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/1908.02265)
- [官方代码仓库](https://github.com/facebookresearch/vilbert-multi-task)
