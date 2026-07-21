# BLIP: Bootstrapping Language-Image Pre-training for Unified Vision-Language Understanding and Generation

> `blip` · 2022 · `vlm` · `major`

## 标题对照

- **English** — BLIP: Bootstrapping Language-Image Pre-training for Unified Vision-Language Understanding and Generation
- **中文** — BLIP：用于统一视觉语言理解和生成的引导语言图像预训练

## 一句话定位

统一理解与生成，并用 caption bootstrapping 清洗图文数据。

## 研究背景与问题

该工作位于视觉语言路线，需要同时处理视觉表征、跨模态对齐以及理解或生成接口。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Junnan Li、Dongxu Li、Caiming Xiong、Steven Hoi。

## 核心方法

从技术脉络看，核心设计可以概括为：统一理解与生成，并用 caption bootstrapping 清洗图文数据。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — In this paper, we propose BLIP, a new VLP framework which transfers flexibly to both vision-language understanding and generation tasks.
>
> **中文** — 在本文中，我们提出了 BLIP，一种新的 VLP 框架，可以灵活地迁移到视觉语言理解和生成任务。

### 论文摘要（英文原文）

> Vision-Language Pre-training (VLP) has advanced the performance for many vision-language tasks. However, most existing pre-trained models only excel in either understanding-based tasks or generation-based tasks. Furthermore, performance improvement has been largely achieved by scaling up the dataset with noisy image-text pairs collected from the web, which is a suboptimal source of supervision. In this paper, we propose BLIP, a new VLP framework which transfers flexibly to both vision-language understanding and generation tasks. BLIP effectively utilizes the noisy web data by bootstrapping the captions, where a captioner generates synthetic captions and a filter removes the noisy ones. We achieve state-of-the-art results on a wide range of vision-language tasks, such as image-text retrieval (+2.7% in average recall@1), image captioning (+2.8% in CIDEr), and VQA (+1.6% in VQA score). BLIP also demonstrates strong generalization ability when directly transferred to video-language tasks in a zero-shot manner. Code, models, and datasets are released at https://github.com/salesforce/BLIP.

### 论文摘要（中文翻译）

> 视觉语言预训练 (VLP) 提高了许多视觉语言任务的性能。然而，大多数现有的预训练模型仅擅长基于理解的任务或基于生成的任务。此外，性能的提高在很大程度上是通过使用从网络收集的噪声图像文本对扩展数据集来实现的，而网络是次优的监督源。在本文中，我们提出了 BLIP，一种新的 VLP 框架，可以灵活地迁移到视觉语言理解和生成任务。 BLIP 通过引导字幕来有效地利用嘈杂的网络数据，其中字幕生成器生成合成字幕，而过滤器则去除嘈杂的字幕。我们在各种视觉语言任务上取得了最先进的结果，例如图像文本检索（平均召回率+2.7%@1）、图像字幕（CIDEr 中+2.8%）和 VQA（VQA 得分+1.6%）。当以零样本方式直接转移到视频语言任务时，BLIP 还表现出很强的泛化能力。代码、模型和数据集发布于 https://github.com/salesforce/BLIP。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Furthermore, performance improvement has been largely achieved by scaling up the dataset with noisy image-text pairs collected from the web, which is a suboptimal source of supervision.
>
> **中文** — 此外，性能的提高在很大程度上是通过使用从网络收集的噪声图像文本对扩展数据集来实现的，而网络是次优的监督源。

> **English** — We achieve state-of-the-art results on a wide range of vision-language tasks, such as image-text retrieval (+2.7% in average recall@1), image captioning (+2.8% in CIDEr), and VQA (+1.6% in VQA score).
>
> **中文** — 我们在各种视觉语言任务上取得了最先进的结果，例如图像文本检索（平均召回率+2.7%@1）、图像字幕（CIDEr 中+2.8%）和 VQA（VQA 得分+1.6%）。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：统一理解与生成，并用 caption bootstrapping 清洗图文数据。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

图文共现不等于细粒度视觉接地，模型容易借助语言先验作答；分辨率、OCR、空间关系和幻觉需要单独评测。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`clip`。
- 后续工作：`blip2`。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/salesforce/BLIP)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：锁定视觉编码器、输入分辨率/图像切片方式、连接器和语言模型版本；同时测试视觉接地与语言先验对照。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2201.12086)
- [官方代码仓库](https://github.com/salesforce/BLIP)
