# PaLM: Scaling Language Modeling with Pathways

> `palm` · 2022 · `llm` · `major`

## 标题对照

- **English** — PaLM: Scaling Language Modeling with Pathways
- **中文** — PaLM：通过路径扩展语言建模

## 一句话定位

用 Pathways 扩展稠密 Transformer 训练，系统展示规模对多语言、代码与推理能力的影响。

## 研究背景与问题

该工作位于语言模型路线，核心变量通常是预训练目标、模型/数据规模、适配方式、对齐或测试时推理。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Aakanksha Chowdhery、Sharan Narang、Jacob Devlin、Maarten Bosma、Gaurav Mishra、Adam Roberts、Paul Barham、Hyung Won Chung、Charles Sutton、Sebastian Gehrmann、Parker Schuh、Kensen Shi 等。

## 核心方法

从技术脉络看，核心设计可以概括为：用 Pathways 扩展稠密 Transformer 训练，系统展示规模对多语言、代码与推理能力的影响。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — To further our understanding of the impact of scale on few-shot learning, we trained a 540-billion parameter, densely activated, Transformer language model, which we call Pathways Language Model PaLM.
>
> **中文** — 为了进一步了解规模对小样本学习的影响，我们训练了一个包含 5400 亿个参数的密集激活 Transformer 语言模型，我们将其称为 Pathways 语言模型 PaLM。

> **English** — We trained PaLM on 6144 TPU v4 chips using Pathways, a new ML system which enables highly efficient training across multiple TPU Pods.
>
> **中文** — 我们使用 Pathways 在 6144 TPU v4 芯片上训练 PaLM，Pathways 是一种新的 ML 系统，可以跨多个 TPU Pod 进行高效训练。

### 论文摘要（英文原文）

> Large language models have been shown to achieve remarkable performance across a variety of natural language tasks using few-shot learning, which drastically reduces the number of task-specific training examples needed to adapt the model to a particular application. To further our understanding of the impact of scale on few-shot learning, we trained a 540-billion parameter, densely activated, Transformer language model, which we call Pathways Language Model PaLM. We trained PaLM on 6144 TPU v4 chips using Pathways, a new ML system which enables highly efficient training across multiple TPU Pods. We demonstrate continued benefits of scaling by achieving state-of-the-art few-shot learning results on hundreds of language understanding and generation benchmarks. On a number of these tasks, PaLM 540B achieves breakthrough performance, outperforming the finetuned state-of-the-art on a suite of multi-step reasoning tasks, and outperforming average human performance on the recently released BIG-bench benchmark. A significant number of BIG-bench tasks showed discontinuous improvements from model scale, meaning that performance steeply increased as we scaled to our largest model. PaLM also has strong capabilities in multilingual tasks and source code generation, which we demonstrate on a wide array of benchmarks. We additionally provide a comprehensive analysis on bias and toxicity, and study the extent of training data memorization with respect to model scale. Finally, we discuss the ethical considerations related to large language models and discuss potential mitigation strategies.

### 论文摘要（中文翻译）

> 大型语言模型已被证明可以使用少量学习在各种自然语言任务中实现卓越的性能，这大大减少了使模型适应特定应用程序所需的特定于任务的训练示例的数量。为了进一步了解规模对小样本学习的影响，我们训练了一个包含 5400 亿个参数的密集激活 Transformer 语言模型，我们将其称为 Pathways 语言模型 PaLM。我们使用 Pathways 在 6144 TPU v4 芯片上训练 PaLM，Pathways 是一种新的 ML 系统，可以跨多个 TPU Pod 进行高效训练。我们通过在数百种语言理解和生成基准上实现最先进的几次学习结果，展示了扩展的持续优势。在其中许多任务中，PaLM 540B 实现了突破性的性能，在一系列多步骤推理任务上超越了经过微调的最先进技术，并在最近发布的 BIG-bench 基准测试中超越了人类的平均表现。大量 BIG-bench 任务显示出模型规模的不连续改进，这意味着当我们扩展到最大的模型时，性能急剧提高。 PaLM 在多语言任务和源代码生成方面也具有强大的能力，我们在广泛的基准测试中证明了这一点。我们还提供了对偏差和毒性的全面分析，并研究了模型规模的训练数据记忆程度。最后，我们讨论与大型语言模型相关的道德考虑因素，并讨论潜在的缓解策略。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Large language models have been shown to achieve remarkable performance across a variety of natural language tasks using few-shot learning, which drastically reduces the number of task-specific training examples needed to adapt the model to a particular application.
>
> **中文** — 大型语言模型已被证明可以使用少量学习在各种自然语言任务中实现卓越的性能，这大大减少了使模型适应特定应用程序所需的特定于任务的训练示例的数量。

> **English** — We demonstrate continued benefits of scaling by achieving state-of-the-art few-shot learning results on hundreds of language understanding and generation benchmarks.
>
> **中文** — 我们通过在数百种语言理解和生成基准上实现最先进的几次学习结果，展示了扩展的持续优势。

> **English** — On a number of these tasks, PaLM 540B achieves breakthrough performance, outperforming the finetuned state-of-the-art on a suite of multi-step reasoning tasks, and outperforming average human performance on the recently released BIG-bench benchmark.
>
> **中文** — 在其中许多任务中，PaLM 540B 实现了突破性的性能，在一系列多步骤推理任务上超越了经过微调的最先进技术，并在最近发布的 BIG-bench 基准测试中超越了人类的平均表现。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：用 Pathways 扩展稠密 Transformer 训练，系统展示规模对多语言、代码与推理能力的影响。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

预训练数据、算力和后训练细节往往难以完全复现；基准增益也不能自动推出事实可靠性、安全性或真实任务泛化。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`scaling`、`gpt3`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：记录 tokenizer、语料版本、有效 token 数、上下文长度和后训练阶段；基础模型、指令模型与解码策略必须分开比较。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2204.02311)
- 官方代码：未确认。
