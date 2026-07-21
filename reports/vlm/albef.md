# Align before Fuse: Vision and Language Representation Learning with Momentum Distillation

> `albef` · 2021 · `vlm` · `milestone`

## 标题对照

- **English** — Align before Fuse: Vision and Language Representation Learning with Momentum Distillation
- **中文** — 在融合之前对齐：利用动量蒸馏进行视觉和语言表征学习

## 一句话定位

先用对比目标对齐单模态表示，再进行跨模态融合，并用动量教师缓解网络图文对噪声。

## 研究背景与问题

该工作位于视觉语言路线，需要同时处理视觉表征、跨模态对齐以及理解或生成接口。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Junnan Li、Ramprasaath R. Selvaraju、Akhilesh Deepak Gotmare、Shafiq Joty、Caiming Xiong、Steven Hoi。

## 核心方法

从技术脉络看，核心设计可以概括为：先用对比目标对齐单模态表示，再进行跨模态融合，并用动量教师缓解网络图文对噪声。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — In this paper, we introduce a contrastive loss to ALign the image and text representations BEfore Fusing (ALBEF) them through cross-modal attention, which enables more grounded vision and language representation learning.
>
> **中文** — 在本文中，我们引入了一种对比损失，通过跨模态注意力在融合之前对齐图像和文本表示（ALBEF），从而实现更基础的视觉和语言表示学习。

> **English** — Unlike most existing methods, our method does not require bounding box annotations nor high-resolution images.
>
> **中文** — 与大多数现有方法不同，我们的方法不需要边界框注释，也不需要高分辨率图像。

> **English** — In order to improve learning from noisy web data, we propose momentum distillation, a self-training method which learns from pseudo-targets produced by a momentum model.
>
> **中文** — 为了改进对噪声网络数据的学习，我们提出了动量蒸馏，这是一种从动量模型产生的伪目标中学习的自训练方法。

### 论文摘要（英文原文）

> Large-scale vision and language representation learning has shown promising improvements on various vision-language tasks. Most existing methods employ a transformer-based multimodal encoder to jointly model visual tokens (region-based image features) and word tokens. Because the visual tokens and word tokens are unaligned, it is challenging for the multimodal encoder to learn image-text interactions. In this paper, we introduce a contrastive loss to ALign the image and text representations BEfore Fusing (ALBEF) them through cross-modal attention, which enables more grounded vision and language representation learning. Unlike most existing methods, our method does not require bounding box annotations nor high-resolution images. In order to improve learning from noisy web data, we propose momentum distillation, a self-training method which learns from pseudo-targets produced by a momentum model. We provide a theoretical analysis of ALBEF from a mutual information maximization perspective, showing that different training tasks can be interpreted as different ways to generate views for an image-text pair. ALBEF achieves state-of-the-art performance on multiple downstream vision-language tasks. On image-text retrieval, ALBEF outperforms methods that are pre-trained on orders of magnitude larger datasets. On VQA and NLVR$^2$, ALBEF achieves absolute improvements of 2.37% and 3.84% compared to the state-of-the-art, while enjoying faster inference speed. Code and pre-trained models are available at https://github.com/salesforce/ALBEF/.

### 论文摘要（中文翻译）

> 大规模视觉和语言表示学习在各种视觉语言任务上显示出有希望的改进。大多数现有方法采用基于变压器的多模态编码器来联合建模视觉标记（基于区域的图像特征）和单词标记。由于视觉标记和单词标记未对齐，因此多模态编码器学习图像文本交互具有挑战性。在本文中，我们引入了一种对比损失，通过跨模态注意力在融合之前对齐图像和文本表示（ALBEF），从而实现更基础的视觉和语言表示学习。与大多数现有方法不同，我们的方法不需要边界框注释，也不需要高分辨率图像。为了改进对噪声网络数据的学习，我们提出了动量蒸馏，这是一种从动量模型产生的伪目标中学习的自训练方法。我们从互信息最大化的角度对 ALBEF 进行了理论分析，表明不同的训练任务可以解释为生成图像-文本对视图的不同方式。 ALBEF 在多个下游视觉语言任务上实现了最先进的性能。在图像文本检索方面，ALBEF 的性能优于在大数量级数据集上预训练的方法。在 VQA 和 NLVR$^2$ 上，ALBEF 与最先进的技术相比，实现了 2.37% 和 3.84% 的绝对改进，同时享有更快的推理速度。代码和预训练模型可在 https://github.com/salesforce/ALBEF/ 获取。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Large-scale vision and language representation learning has shown promising improvements on various vision-language tasks.
>
> **中文** — 大规模视觉和语言表示学习在各种视觉语言任务上显示出有希望的改进。

> **English** — In order to improve learning from noisy web data, we propose momentum distillation, a self-training method which learns from pseudo-targets produced by a momentum model.
>
> **中文** — 为了改进对噪声网络数据的学习，我们提出了动量蒸馏，这是一种从动量模型产生的伪目标中学习的自训练方法。

> **English** — ALBEF achieves state-of-the-art performance on multiple downstream vision-language tasks.
>
> **中文** — ALBEF 在多个下游视觉语言任务上实现了最先进的性能。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：先用对比目标对齐单模态表示，再进行跨模态融合，并用动量教师缓解网络图文对噪声。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `milestone`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

图文共现不等于细粒度视觉接地，模型容易借助语言先验作答；分辨率、OCR、空间关系和幻觉需要单独评测。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`clip`、`uniter`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`milestone`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/salesforce/ALBEF)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：锁定视觉编码器、输入分辨率/图像切片方式、连接器和语言模型版本；同时测试视觉接地与语言先验对照。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2107.07651)
- [官方代码仓库](https://github.com/salesforce/ALBEF)
