# CoCa: Contrastive Captioners are Image-Text Foundation Models

> `coca` · 2022 · `vlm` · `major`

## 标题对照

- **English** — CoCa: Contrastive Captioners are Image-Text Foundation Models
- **中文** — CoCa：对比字幕是图像文本基础模型

## 一句话定位

在同一模型中联合图文对比与自回归描述目标，兼顾零样本识别、跨模态理解和生成。

## 研究背景与问题

该工作位于视觉语言路线，需要同时处理视觉表征、跨模态对齐以及理解或生成接口。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Jiahui Yu、Zirui Wang、Vijay Vasudevan、Legg Yeung、Mojtaba Seyedhosseini、Yonghui Wu。

## 核心方法

从技术脉络看，核心设计可以概括为：在同一模型中联合图文对比与自回归描述目标，兼顾零样本识别、跨模态理解和生成。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — This paper presents Contrastive Captioner (CoCa), a minimalist design to pretrain an image-text encoder-decoder foundation model jointly with contrastive loss and captioning loss, thereby subsuming model capabilities from contrastive approaches like CLIP and generative methods like SimVLM.
>
> **中文** — 本文提出了 Contrastive Captioner (CoCa)，这是一种极简设计，用于与对比损失和字幕损失联合预训练图像-文本编码器-解码器基础模型，从而包含来自 CLIP 等对比方法和 SimVLM 等生成方法的模型功能。

> **English** — In contrast to standard encoder-decoder transformers where all decoder layers attend to encoder outputs, CoCa omits cross-attention in the first half of decoder layers to encode unimodal text representations, and cascades the remaining decoder layers which cross-attend to the image encoder for multimodal image-text representations.
>
> **中文** — 与所有解码器层都参与编码器输出的标准编码器-解码器变换器相比，CoCa 省略了解码器层前半部分的交叉关注来编码单模态文本表示，并级联其余解码器层，交叉参与图像编码器以实现多模态图像文本表示。

### 论文摘要（英文原文）

> Exploring large-scale pretrained foundation models is of significant interest in computer vision because these models can be quickly transferred to many downstream tasks. This paper presents Contrastive Captioner (CoCa), a minimalist design to pretrain an image-text encoder-decoder foundation model jointly with contrastive loss and captioning loss, thereby subsuming model capabilities from contrastive approaches like CLIP and generative methods like SimVLM. In contrast to standard encoder-decoder transformers where all decoder layers attend to encoder outputs, CoCa omits cross-attention in the first half of decoder layers to encode unimodal text representations, and cascades the remaining decoder layers which cross-attend to the image encoder for multimodal image-text representations. We apply a contrastive loss between unimodal image and text embeddings, in addition to a captioning loss on the multimodal decoder outputs which predicts text tokens autoregressively. By sharing the same computational graph, the two training objectives are computed efficiently with minimal overhead. CoCa is pretrained end-to-end and from scratch on both web-scale alt-text data and annotated images by treating all labels simply as text, seamlessly unifying natural language supervision for representation learning. Empirically, CoCa achieves state-of-the-art performance with zero-shot transfer or minimal task-specific adaptation on a broad range of downstream tasks, spanning visual recognition (ImageNet, Kinetics-400/600/700, Moments-in-Time), crossmodal retrieval (MSCOCO, Flickr30K, MSR-VTT), multimodal understanding (VQA, SNLI-VE, NLVR2), and image captioning (MSCOCO, NoCaps). Notably on ImageNet classification, CoCa obtains 86.3% zero-shot top-1 accuracy, 90.6% with a frozen encoder and learned classification head, and new state-of-the-art 91.0% top-1 accuracy on ImageNet with a finetuned encoder.

### 论文摘要（中文翻译）

> 探索大规模预训练基础模型在计算机视觉领域具有重要意义，因为这些模型可以快速转移到许多下游任务。本文提出了 Contrastive Captioner (CoCa)，这是一种极简设计，用于与对比损失和字幕损失联合预训练图像-文本编码器-解码器基础模型，从而包含来自 CLIP 等对比方法和 SimVLM 等生成方法的模型功能。与所有解码器层都参与编码器输出的标准编码器-解码器变换器相比，CoCa 省略了解码器层前半部分的交叉关注来编码单模态文本表示，并级联其余解码器层，交叉参与图像编码器以实现多模态图像文本表示。除了多模态解码器输出上的字幕损失（自回归预测文本标记）之外，我们还在单模态图像和文本嵌入之间应用对比损失。通过共享相同的计算图，可以以最小的开销有效地计算两个训练目标。 CoCa 通过将所有标签简单地视为文本，在网络规模的替代文本数据和带注释的图像上进行了端到端的预训练，无缝地统一了表示学习的自然语言监督。根据经验，CoCa 在各种下游任务上通过零镜头传输或最小的任务特定适应实现了最先进的性能，涵盖视觉识别（ImageNet、Kinetics-400/600/700、Moments-in-Time）、跨模态检索（MSCOCO、Flickr30K、MSR-VTT）、多模态理解（VQA、SNLI-VE、NLVR2）和图像字幕（MSCOCO，NoCaps）。值得注意的是，在 ImageNet 分类上，CoCa 获得了 86.3% 的零样本 top-1 准确率，在使用冻结编码器和学习分类头的情况下获得了 90.6% 的准确率，在使用微调编码器的 ImageNet 上获得了最先进的 91.0% top-1 准确率。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Empirically, CoCa achieves state-of-the-art performance with zero-shot transfer or minimal task-specific adaptation on a broad range of downstream tasks, spanning visual recognition (ImageNet, Kinetics-400/600/700, Moments-in-Time), crossmodal retrieval (MSCOCO, Flickr30K, MSR-VTT), multimodal understanding (VQA, SNLI-VE, NLVR2), and image captioning (MSCOCO, NoCaps).
>
> **中文** — 根据经验，CoCa 在各种下游任务上通过零镜头传输或最小的任务特定适应实现了最先进的性能，涵盖视觉识别（ImageNet、Kinetics-400/600/700、Moments-in-Time）、跨模态检索（MSCOCO、Flickr30K、MSR-VTT）、多模态理解（VQA、SNLI-VE、NLVR2）和图像字幕（MSCOCO，NoCaps）。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：在同一模型中联合图文对比与自回归描述目标，兼顾零样本识别、跨模态理解和生成。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

图文共现不等于细粒度视觉接地，模型容易借助语言先验作答；分辨率、OCR、空间关系和幻觉需要单独评测。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`clip`、`showtell`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：锁定视觉编码器、输入分辨率/图像切片方式、连接器和语言模型版本；同时测试视觉接地与语言先验对照。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2205.01917)
- 官方代码：未确认。
