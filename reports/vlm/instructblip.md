# InstructBLIP: Towards General-purpose Vision-Language Models with Instruction Tuning

> `instructblip` · 2023 · `vlm` · `improvement`

## 标题对照

- **English** — InstructBLIP: Towards General-purpose Vision-Language Models with Instruction Tuning
- **中文** — InstructBLIP：通过指令调整实现通用视觉语言模型

## 一句话定位

把指令感知引入 Q-Former 的统一多任务调优。

## 研究背景与问题

该工作位于视觉语言路线，需要同时处理视觉表征、跨模态对齐以及理解或生成接口。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Wenliang Dai、Junnan Li、Dongxu Li、Anthony Meng Huat Tiong、Junqi Zhao、Weisheng Wang、Boyang Li、Pascale Fung、Steven Hoi。

## 核心方法

从技术脉络看，核心设计可以概括为：把指令感知引入 Q-Former 的统一多任务调优。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — In this paper, we conduct a systematic and comprehensive study on vision-language instruction tuning based on the pretrained BLIP-2 models.
>
> **中文** — 在本文中，我们基于预训练的 BLIP-2 模型对视觉语言指令调优进行了系统、全面的研究。

> **English** — Additionally, we introduce an instruction-aware Query Transformer, which extracts informative features tailored to the given instruction.
>
> **中文** — 此外，我们引入了一个指令感知查询转换器，它提取适合给定指令的信息特征。

> **English** — Our models also lead to state-of-the-art performance when finetuned on individual downstream tasks (e.g., 90.7% accuracy on ScienceQA questions with image contexts).
>
> **中文** — 当对各个下游任务进行微调时，我们的模型也能带来最先进的性能（例如，具有图像上下文的 ScienceQA 问题的准确率达到 90.7%）。

### 论文摘要（英文原文）

> Large-scale pre-training and instruction tuning have been successful at creating general-purpose language models with broad competence. However, building general-purpose vision-language models is challenging due to the rich input distributions and task diversity resulting from the additional visual input. Although vision-language pretraining has been widely studied, vision-language instruction tuning remains under-explored. In this paper, we conduct a systematic and comprehensive study on vision-language instruction tuning based on the pretrained BLIP-2 models. We gather 26 publicly available datasets, covering a wide variety of tasks and capabilities, and transform them into instruction tuning format. Additionally, we introduce an instruction-aware Query Transformer, which extracts informative features tailored to the given instruction. Trained on 13 held-in datasets, InstructBLIP attains state-of-the-art zero-shot performance across all 13 held-out datasets, substantially outperforming BLIP-2 and larger Flamingo models. Our models also lead to state-of-the-art performance when finetuned on individual downstream tasks (e.g., 90.7% accuracy on ScienceQA questions with image contexts). Furthermore, we qualitatively demonstrate the advantages of InstructBLIP over concurrent multimodal models. All InstructBLIP models are open-sourced at https://github.com/salesforce/LAVIS/tree/main/projects/instructblip.

### 论文摘要（中文翻译）

> 大规模预训练和指令调整已成功创建具有广泛能力的通用语言模型。然而，由于额外的视觉输入导致丰富的输入分布和任务多样性，构建通用视觉语言模型具有挑战性。尽管视觉语言预训练已被广泛研究，但视觉语言指令调整仍待探索。在本文中，我们基于预训练的 BLIP-2 模型对视觉语言指令调优进行了系统、全面的研究。我们收集了 26 个公开可用的数据集，涵盖各种任务和功能，并将它们转换为指令调优格式。此外，我们引入了一个指令感知查询转换器，它提取适合给定指令的信息特征。 InstructBLIP 在 13 个保留数据集上进行训练，在所有 13 个保留数据集上实现了最先进的零样本性能，大大优于 BLIP-2 和更大的 Flamingo 模型。当对各个下游任务进行微调时，我们的模型也能带来最先进的性能（例如，具有图像上下文的 ScienceQA 问题的准确率达到 90.7%）。此外，我们定性地证明了 InstructBLIP 相对于并发多模态模型的优势。所有 InstructBLIP 模型均在 https://github.com/salesforce/LAVIS/tree/main/projects/instructblip 上开源。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Trained on 13 held-in datasets, InstructBLIP attains state-of-the-art zero-shot performance across all 13 held-out datasets, substantially outperforming BLIP-2 and larger Flamingo models.
>
> **中文** — InstructBLIP 在 13 个保留数据集上进行训练，在所有 13 个保留数据集上实现了最先进的零样本性能，大大优于 BLIP-2 和更大的 Flamingo 模型。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：把指令感知引入 Q-Former 的统一多任务调优。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **相对上游的改动**：该工作被标为改进项，直接基线是 `blip2`；阅读消融时应优先判断增益来自新模块、更多数据还是训练预算。


## 局限与争议

图文共现不等于细粒度视觉接地，模型容易借助语言先验作答；分辨率、OCR、空间关系和幻觉需要单独评测。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`blip2`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`improvement`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/salesforce/LAVIS)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：锁定视觉编码器、输入分辨率/图像切片方式、连接器和语言模型版本；同时测试视觉接地与语言先验对照。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2305.06500)
- [官方代码仓库](https://github.com/salesforce/LAVIS)
