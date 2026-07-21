# Scaling Up Visual and Vision-Language Representation Learning With Noisy Text Supervision

> `align` · 2021 · `vlm` · `major`

## 标题对照

- **English** — Scaling Up Visual and Vision-Language Representation Learning With Noisy Text Supervision
- **中文** — 通过噪声文本监督扩大视觉和视觉语言表示学习

## 一句话定位

证明十亿级噪声图文对能够通过规模化学习强表示。

## 研究背景与问题

该工作位于视觉语言路线，需要同时处理视觉表征、跨模态对齐以及理解或生成接口。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Chao Jia、Yinfei Yang、Ye Xia、Yi-Ting Chen、Zarana Parekh、Hieu Pham、Quoc V. Le、Yunhsuan Sung、Zhen Li、Tom Duerig。

## 核心方法

从技术脉络看，核心设计可以概括为：证明十亿级噪声图文对能够通过规模化学习强表示。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — While representation learning in NLP has transitioned to training on raw text without human annotations, visual and vision-language representations still rely heavily on curated training datasets that are expensive or require expert knowledge.
>
> **中文** — 虽然 NLP 中的表示学习已经转变为在没有人工注释的情况下对原始文本进行训练，但视觉和视觉语言表示仍然严重依赖于昂贵或需要专业知识的精选训练数据集。

> **English** — For vision applications, representations are mostly learned using datasets with explicit class labels such as ImageNet or OpenImages.
>
> **中文** — 对于视觉应用，表示主要是使用具有显式类标签的数据集（例如 ImageNet 或 OpenImages）来学习的。

### 论文摘要（英文原文）

> Pre-trained representations are becoming crucial for many NLP and perception tasks. While representation learning in NLP has transitioned to training on raw text without human annotations, visual and vision-language representations still rely heavily on curated training datasets that are expensive or require expert knowledge. For vision applications, representations are mostly learned using datasets with explicit class labels such as ImageNet or OpenImages. For vision-language, popular datasets like Conceptual Captions, MSCOCO, or CLIP all involve a non-trivial data collection (and cleaning) process. This costly curation process limits the size of datasets and hence hinders the scaling of trained models. In this paper, we leverage a noisy dataset of over one billion image alt-text pairs, obtained without expensive filtering or post-processing steps in the Conceptual Captions dataset. A simple dual-encoder architecture learns to align visual and language representations of the image and text pairs using a contrastive loss. We show that the scale of our corpus can make up for its noise and leads to state-of-the-art representations even with such a simple learning scheme. Our visual representation achieves strong performance when transferred to classification tasks such as ImageNet and VTAB. The aligned visual and language representations enables zero-shot image classification and also set new state-of-the-art results on Flickr30K and MSCOCO image-text retrieval benchmarks, even when compared with more sophisticated cross-attention models. The representations also enable cross-modality search with complex text and text + image queries.

### 论文摘要（中文翻译）

> 预训练表示对于许多 NLP 和感知任务变得至关重要。虽然 NLP 中的表示学习已经转变为在没有人工注释的情况下对原始文本进行训练，但视觉和视觉语言表示仍然严重依赖于昂贵或需要专业知识的精选训练数据集。对于视觉应用，表示主要是使用具有显式类标签的数据集（例如 ImageNet 或 OpenImages）来学习的。对于视觉语言，概念字幕、MSCOCO 或 CLIP 等流行数据集都涉及一个不平凡的数据收集（和清理）过程。这种成本高昂的管理过程限制了数据集的大小，从而阻碍了训练模型的扩展。在本文中，我们利用了包含超过十亿个图像替代文本对的噪声数据集，这些数据集无需在概念字幕数据集中进行昂贵的过滤或后处理步骤即可获得。简单的双编码器架构学习使用对比损失来对齐图像和文本对的视觉和语言表示。我们证明，即使使用如此简单的学习方案，我们的语料库的规模也可以弥补其噪音并产生最先进的表示。当转移到 ImageNet 和 VTAB 等分类任务时，我们的视觉表示实现了强大的性能。对齐的视觉和语言表示实现了零样本图像分类，并且在 Flickr30K 和 MSCOCO 图像文本检索基准上设置了新的最先进结果，即使与更复杂的交叉注意模型相比也是如此。这些表示还支持复杂文本和文本+图像查询的跨模态搜索。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — We show that the scale of our corpus can make up for its noise and leads to state-of-the-art representations even with such a simple learning scheme.
>
> **中文** — 我们证明，即使使用如此简单的学习方案，我们的语料库的规模也可以弥补其噪音并产生最先进的表示。

> **English** — Our visual representation achieves strong performance when transferred to classification tasks such as ImageNet and VTAB.
>
> **中文** — 当转移到 ImageNet 和 VTAB 等分类任务时，我们的视觉表示实现了强大的性能。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：证明十亿级噪声图文对能够通过规模化学习强表示。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

图文共现不等于细粒度视觉接地，模型容易借助语言先验作答；分辨率、OCR、空间关系和幻觉需要单独评测。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`clip`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：锁定视觉编码器、输入分辨率/图像切片方式、连接器和语言模型版本；同时测试视觉接地与语言先验对照。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2102.05918)
- 官方代码：未确认。
