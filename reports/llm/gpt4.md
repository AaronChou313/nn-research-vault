# GPT-4 Technical Report

> `gpt4` · 2023 · `llm` · `major`

## 标题对照

- **English** — GPT-4 Technical Report
- **中文** — GPT-4 技术报告

## 一句话定位

展示更强推理、可靠性与图像输入能力。

## 研究背景与问题

该工作位于语言模型路线，核心变量通常是预训练目标、模型/数据规模、适配方式、对齐或测试时推理。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者： OpenAI、Josh Achiam、Steven Adler、Sandhini Agarwal、Lama Ahmad、Ilge Akkaya、Florencia Leoni Aleman、Diogo Almeida、Janko Altenschmidt、Sam Altman、Shyamal Anadkat、Red Avila 等。

## 核心方法

从技术脉络看，核心设计可以概括为：展示更强推理、可靠性与图像输入能力。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — This allowed us to accurately predict some aspects of GPT-4's performance based on models trained with no more than 1/1,000th the compute of GPT-4.
>
> **中文** — 这使我们能够基于使用不超过 GPT-4 1/1,000 计算量训练的模型来准确预测 GPT-4 性能的某些方面。

### 论文摘要（英文原文）

> We report the development of GPT-4, a large-scale, multimodal model which can accept image and text inputs and produce text outputs. While less capable than humans in many real-world scenarios, GPT-4 exhibits human-level performance on various professional and academic benchmarks, including passing a simulated bar exam with a score around the top 10% of test takers. GPT-4 is a Transformer-based model pre-trained to predict the next token in a document. The post-training alignment process results in improved performance on measures of factuality and adherence to desired behavior. A core component of this project was developing infrastructure and optimization methods that behave predictably across a wide range of scales. This allowed us to accurately predict some aspects of GPT-4's performance based on models trained with no more than 1/1,000th the compute of GPT-4.

### 论文摘要（中文翻译）

> 我们报告了 GPT-4 的开发，这是一种大规模、多模式模型，可以接受图像和文本输入并生成文本输出。虽然在许多现实场景中，GPT-4 的能力不如人类，但它在各种专业和学术基准上展现了人类水平的表现，包括通过模拟律师考试，分数在考生中排名前 10%。 GPT-4 是一个基于 Transformer 的模型，经过预先训练，用于预测文档中的下一个标记。培训后的调整过程可以提高事实性衡量标准和对期望行为的遵守程度。该项目的核心组成部分是开发基础设施和优化方法，使其在广泛的尺度上表现可预测。这使我们能够基于使用不超过 GPT-4 1/1,000 计算量训练的模型来准确预测 GPT-4 性能的某些方面。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — The post-training alignment process results in improved performance on measures of factuality and adherence to desired behavior.
>
> **中文** — 培训后的调整过程可以提高事实性衡量标准和对期望行为的遵守程度。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：展示更强推理、可靠性与图像输入能力。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

预训练数据、算力和后训练细节往往难以完全复现；基准增益也不能自动推出事实可靠性、安全性或真实任务泛化。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`instructgpt`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：记录 tokenizer、语料版本、有效 token 数、上下文长度和后训练阶段；基础模型、指令模型与解码策略必须分开比较。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2303.08774)
- 官方代码：未确认。
