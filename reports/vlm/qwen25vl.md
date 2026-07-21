# Qwen2.5-VL Technical Report

> `qwen25vl` · 2025 · `vlm` · `improvement`

## 标题对照

- **English** — Qwen2.5-VL Technical Report
- **中文** — Qwen2.5-VL技术报告

## 一句话定位

在 Qwen2-VL 动态分辨率基础上强化文档、长视频、视觉定位与结构化输出，并改进视觉位置建模。

## 研究背景与问题

该工作位于视觉语言路线，需要同时处理视觉表征、跨模态对齐以及理解或生成接口。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Shuai Bai、Keqin Chen、Xuejing Liu、Jialin Wang、Wenbin Ge、Sibo Song、Kai Dang、Peng Wang、Shijie Wang、Jun Tang、Humen Zhong、Yuanzhi Zhu 等。

## 核心方法

从技术脉络看，核心设计可以概括为：在 Qwen2-VL 动态分辨率基础上强化文档、长视频、视觉定位与结构化输出，并改进视觉位置建模。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — We introduce Qwen2.5-VL, the latest flagship model of Qwen vision-language series, which demonstrates significant advancements in both foundational capabilities and innovative functionalities.
>
> **中文** — 我们推出Qwen2.5-VL，它是Qwen视觉语言系列的最新旗舰模型，它在基础能力和创新功能上都展现了显着的进步。

### 论文摘要（英文原文）

> We introduce Qwen2.5-VL, the latest flagship model of Qwen vision-language series, which demonstrates significant advancements in both foundational capabilities and innovative functionalities. Qwen2.5-VL achieves a major leap forward in understanding and interacting with the world through enhanced visual recognition, precise object localization, robust document parsing, and long-video comprehension. A standout feature of Qwen2.5-VL is its ability to localize objects using bounding boxes or points accurately. It provides robust structured data extraction from invoices, forms, and tables, as well as detailed analysis of charts, diagrams, and layouts. To handle complex inputs, Qwen2.5-VL introduces dynamic resolution processing and absolute time encoding, enabling it to process images of varying sizes and videos of extended durations (up to hours) with second-level event localization. This allows the model to natively perceive spatial scales and temporal dynamics without relying on traditional normalization techniques. By training a native dynamic-resolution Vision Transformer (ViT) from scratch and incorporating Window Attention, we reduce computational overhead while maintaining native resolution. As a result, Qwen2.5-VL excels not only in static image and document understanding but also as an interactive visual agent capable of reasoning, tool usage, and task execution in real-world scenarios such as operating computers and mobile devices. Qwen2.5-VL is available in three sizes, addressing diverse use cases from edge AI to high-performance computing. The flagship Qwen2.5-VL-72B model matches state-of-the-art models like GPT-4o and Claude 3.5 Sonnet, particularly excelling in document and diagram understanding. Additionally, Qwen2.5-VL maintains robust linguistic performance, preserving the core language competencies of the Qwen2.5 LLM.

### 论文摘要（中文翻译）

> 我们推出Qwen2.5-VL，它是Qwen视觉语言系列的最新旗舰模型，它在基础能力和创新功能上都展现了显着的进步。 Qwen2.5-VL通过增强的视觉识别、精确的对象定位、强大的文档解析和长视频理解，在理解世界和与世界互动方面实现了重大飞跃。 Qwen2.5-VL 的一个突出特点是它能够使用边界框或点准确地定位对象。它提供从发票、表单和表格中提取强大的结构化数据，以及对图表、图表和布局的详细分析。为了处理复杂的输入，Qwen2.5-VL引入了动态分辨率处理和绝对时间编码，使其能够通过二级事件定位处理不同尺寸的图像和长时间（长达数小时）的视频。这使得模型能够原生感知空间尺度和时间动态，而无需依赖传统的归一化技术。通过从头开始训练原生动态分辨率视觉变换器（ViT）并结合窗口注意力，我们在保持原生分辨率的同时减少了计算开销。因此，Qwen2.5-VL 不仅在静态图像和文档理解方面表现出色，而且作为交互式视觉代理，能够在操作计算机和移动设备等现实场景中进行推理、工具使用和任务执行。 Qwen2.5-VL 提供三种尺寸，可满足从边缘人工智能到高性能计算的各种用例。旗舰 Qwen2.5-VL-72B 模型可与 GPT-4o 和 Claude 3.5 Sonnet 等最先进的模型相匹配，尤其在文档和图表理解方面表现出色。此外，Qwen2.5-VL 保持了强大的语言性能，保留了 Qwen2.5 LLM 的核心语言能力。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Qwen2.5-VL achieves a major leap forward in understanding and interacting with the world through enhanced visual recognition, precise object localization, robust document parsing, and long-video comprehension.
>
> **中文** — Qwen2.5-VL通过增强的视觉识别、精确的对象定位、强大的文档解析和长视频理解，在理解世界和与世界互动方面实现了重大飞跃。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：在 Qwen2-VL 动态分辨率基础上强化文档、长视频、视觉定位与结构化输出，并改进视觉位置建模。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **相对上游的改动**：该工作被标为改进项，直接基线是 `qwen2vl`；阅读消融时应优先判断增益来自新模块、更多数据还是训练预算。


## 局限与争议

图文共现不等于细粒度视觉接地，模型容易借助语言先验作答；分辨率、OCR、空间关系和幻觉需要单独评测。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`qwen2vl`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`improvement`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/QwenLM/Qwen2.5-VL)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：锁定视觉编码器、输入分辨率/图像切片方式、连接器和语言模型版本；同时测试视觉接地与语言先验对照。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2502.13923)
- [官方代码仓库](https://github.com/QwenLM/Qwen2.5-VL)
