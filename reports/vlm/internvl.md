# InternVL: Scaling up Vision Foundation Models and Aligning for Generic Visual-Linguistic Tasks

> `internvl` · 2024 · `vlm` · `major`

## 标题对照

- **English** — InternVL: Scaling up Vision Foundation Models and Aligning for Generic Visual-Linguistic Tasks
- **中文** — InternVL：扩大视觉基础模型并调整通用视觉语言任务

## 一句话定位

先把视觉编码器扩展到大规模，再以对比和生成目标对齐语言模型，探索视觉侧与语言侧共同扩展。

## 研究背景与问题

该工作位于视觉语言路线，需要同时处理视觉表征、跨模态对齐以及理解或生成接口。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Zhe Chen、Jiannan Wu、Wenhai Wang、Weijie Su、Guo Chen、Sen Xing、Muyan Zhong、Qinglong Zhang、Xizhou Zhu、Lewei Lu、Bin Li、Ping Luo 等。

## 核心方法

从技术脉络看，核心设计可以概括为：先把视觉编码器扩展到大规模，再以对比和生成目标对齐语言模型，探索视觉侧与语言侧共同扩展。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — However, the progress in vision and vision-language foundation models, which are also critical elements of multi-modal AGI, has not kept pace with LLMs.
>
> **中文** — 然而，视觉和视觉语言基础模型（也是多模态 AGI 的关键要素）的进展并没有跟上法学硕士的步伐。

> **English** — In this work, we design a large-scale vision-language foundation model (InternVL), which scales up the vision foundation model to 6 billion parameters and progressively aligns it with the LLM, using web-scale image-text data from various sources.
>
> **中文** — 在这项工作中，我们设计了一个大规模视觉语言基础模型（InternVL），该模型使用来自各种来源的网络规模图像文本数据，将视觉基础模型扩展到 60 亿个参数，并逐步与 LLM 保持一致。

### 论文摘要（英文原文）

> The exponential growth of large language models (LLMs) has opened up numerous possibilities for multimodal AGI systems. However, the progress in vision and vision-language foundation models, which are also critical elements of multi-modal AGI, has not kept pace with LLMs. In this work, we design a large-scale vision-language foundation model (InternVL), which scales up the vision foundation model to 6 billion parameters and progressively aligns it with the LLM, using web-scale image-text data from various sources. This model can be broadly applied to and achieve state-of-the-art performance on 32 generic visual-linguistic benchmarks including visual perception tasks such as image-level or pixel-level recognition, vision-language tasks such as zero-shot image/video classification, zero-shot image/video-text retrieval, and link with LLMs to create multi-modal dialogue systems. It has powerful visual capabilities and can be a good alternative to the ViT-22B. We hope that our research could contribute to the development of multi-modal large models. Code and models are available at https://github.com/OpenGVLab/InternVL.

### 论文摘要（中文翻译）

> 大型语言模型 (LLM) 的指数级增长为多模式 AGI 系统开辟了无数可能性。然而，视觉和视觉语言基础模型（也是多模态 AGI 的关键要素）的进展并没有跟上法学硕士的步伐。在这项工作中，我们设计了一个大规模视觉语言基础模型（InternVL），该模型使用来自各种来源的网络规模图像文本数据，将视觉基础模型扩展到 60 亿个参数，并逐步与 LLM 保持一致。该模型可以广泛应用于 32 个通用视觉语言基准，并在这些基准上实现最先进的性能，包括图像级或像素级识别等视觉感知任务、零样本图像/视频分类、零样本图像/视频文本检索等视觉语言任务，以及与法学硕士链接以创建多模态对话系统。它具有强大的视觉功能，可以成为ViT-22B的良好替代品。我们希望我们的研究能够为多模态大型模型的开发做出贡献。代码和模型可在 https://github.com/OpenGVLab/InternVL 获取。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — This model can be broadly applied to and achieve state-of-the-art performance on 32 generic visual-linguistic benchmarks including visual perception tasks such as image-level or pixel-level recognition, vision-language tasks such as zero-shot image/video classification, zero-shot image/video-text retrieval, and link with LLMs to create multi-modal dialogue systems.
>
> **中文** — 该模型可以广泛应用于 32 个通用视觉语言基准，并在这些基准上实现最先进的性能，包括图像级或像素级识别等视觉感知任务、零样本图像/视频分类、零样本图像/视频文本检索等视觉语言任务，以及与法学硕士链接以创建多模态对话系统。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：先把视觉编码器扩展到大规模，再以对比和生成目标对齐语言模型，探索视觉侧与语言侧共同扩展。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

图文共现不等于细粒度视觉接地，模型容易借助语言先验作答；分辨率、OCR、空间关系和幻觉需要单独评测。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`clip`、`llava`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/OpenGVLab/InternVL)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：锁定视觉编码器、输入分辨率/图像切片方式、连接器和语言模型版本；同时测试视觉接地与语言先验对照。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2312.14238)
- [官方代码仓库](https://github.com/OpenGVLab/InternVL)
