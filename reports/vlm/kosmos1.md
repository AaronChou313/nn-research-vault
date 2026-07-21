# Language Is Not All You Need: Aligning Perception with Language Models

> `kosmos1` · 2023 · `vlm` · `major`

## 标题对照

- **English** — Language Is Not All You Need: Aligning Perception with Language Models
- **中文** — 语言并不是您所需要的一切：使感知与语言模型保持一致

## 一句话定位

把连续感知信号嵌入语言模型输入，展示多模态上下文学习、OCR、视觉问答与具身任务的统一趋势。

## 研究背景与问题

该工作位于视觉语言路线，需要同时处理视觉表征、跨模态对齐以及理解或生成接口。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Shaohan Huang、Li Dong、Wenhui Wang、Yaru Hao、Saksham Singhal、Shuming Ma、Tengchao Lv、Lei Cui、Owais Khan Mohammed、Barun Patra、Qiang Liu、Kriti Aggarwal 等。

## 核心方法

从技术脉络看，核心设计可以概括为：把连续感知信号嵌入语言模型输入，展示多模态上下文学习、OCR、视觉问答与具身任务的统一趋势。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — In this work, we introduce Kosmos-1, a Multimodal Large Language Model (MLLM) that can perceive general modalities, learn in context (i.e., few-shot), and follow instructions (i.e., zero-shot).
>
> **中文** — 在这项工作中，我们介绍了 Kosmos-1，一种多模态大型语言模型 (MLLM)，它可以感知一般模态、在上下文中学习（即少样本）并遵循指令（即零样本）。

> **English** — Specifically, we train Kosmos-1 from scratch on web-scale multimodal corpora, including arbitrarily interleaved text and images, image-caption pairs, and text data.
>
> **中文** — 具体来说，我们在网络规模的多模态语料库上从头开始训练 Kosmos-1，包括任意交错的文本和图像、图像标题对和文本数据。

> **English** — In addition, we introduce a dataset of Raven IQ test, which diagnoses the nonverbal reasoning capability of MLLMs.
>
> **中文** — 此外，我们还引入了 Raven IQ 测试数据集，用于诊断 MLLM 的非语言推理能力。

### 论文摘要（英文原文）

> A big convergence of language, multimodal perception, action, and world modeling is a key step toward artificial general intelligence. In this work, we introduce Kosmos-1, a Multimodal Large Language Model (MLLM) that can perceive general modalities, learn in context (i.e., few-shot), and follow instructions (i.e., zero-shot). Specifically, we train Kosmos-1 from scratch on web-scale multimodal corpora, including arbitrarily interleaved text and images, image-caption pairs, and text data. We evaluate various settings, including zero-shot, few-shot, and multimodal chain-of-thought prompting, on a wide range of tasks without any gradient updates or finetuning. Experimental results show that Kosmos-1 achieves impressive performance on (i) language understanding, generation, and even OCR-free NLP (directly fed with document images), (ii) perception-language tasks, including multimodal dialogue, image captioning, visual question answering, and (iii) vision tasks, such as image recognition with descriptions (specifying classification via text instructions). We also show that MLLMs can benefit from cross-modal transfer, i.e., transfer knowledge from language to multimodal, and from multimodal to language. In addition, we introduce a dataset of Raven IQ test, which diagnoses the nonverbal reasoning capability of MLLMs.

### 论文摘要（中文翻译）

> 语言、多模态感知、行动和世界建模的大融合是迈向通用人工智能的关键一步。在这项工作中，我们介绍了 Kosmos-1，一种多模态大型语言模型 (MLLM)，它可以感知一般模态、在上下文中学习（即少样本）并遵循指令（即零样本）。具体来说，我们在网络规模的多模态语料库上从头开始训练 Kosmos-1，包括任意交错的文本和图像、图像标题对和文本数据。我们在没有任何梯度更新或微调的情况下，在广泛的任务中评估各种设置，包括零样本、少样本和多模式思维链提示。实验结果表明，Kosmos-1 在以下方面取得了令人印象深刻的性能：(i) 语言理解、生成，甚至无需 OCR 的 NLP（直接输入文档图像）；(ii) 感知语言任务，包括多模态对话、图像字幕、视觉问答；以及 (iii) 视觉任务，例如带有描述的图像识别（通过文本指令指定分类）。我们还表明，MLLM 可以从跨模式转移中受益，即将知识从语言转移到多模式，以及从多模式转移到语言。此外，我们还引入了 Raven IQ 测试数据集，用于诊断 MLLM 的非语言推理能力。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Experimental results show that Kosmos-1 achieves impressive performance on (i) language understanding, generation, and even OCR-free NLP (directly fed with document images), (ii) perception-language tasks, including multimodal dialogue, image captioning, visual question answering, and (iii) vision tasks, such as image recognition with descriptions (specifying classification via text instructions).
>
> **中文** — 实验结果表明，Kosmos-1 在以下方面取得了令人印象深刻的性能：(i) 语言理解、生成，甚至无需 OCR 的 NLP（直接输入文档图像）；(ii) 感知语言任务，包括多模态对话、图像字幕、视觉问答；以及 (iii) 视觉任务，例如带有描述的图像识别（通过文本指令指定分类）。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：把连续感知信号嵌入语言模型输入，展示多模态上下文学习、OCR、视觉问答与具身任务的统一趋势。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

图文共现不等于细粒度视觉接地，模型容易借助语言先验作答；分辨率、OCR、空间关系和幻觉需要单独评测。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`gpt3`、`clip`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/microsoft/unilm)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：锁定视觉编码器、输入分辨率/图像切片方式、连接器和语言模型版本；同时测试视觉接地与语言先验对照。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2302.14045)
- [官方代码仓库](https://github.com/microsoft/unilm)
