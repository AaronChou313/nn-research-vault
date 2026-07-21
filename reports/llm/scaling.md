# Scaling Laws for Neural Language Models

> `scaling` · 2020 · `llm` · `milestone`

## 标题对照

- **English** — Scaling Laws for Neural Language Models
- **中文** — 神经语言模型的缩放定律

## 一句话定位

量化损失随参数、数据和算力变化的幂律关系。

## 研究背景与问题

该工作位于语言模型路线，核心变量通常是预训练目标、模型/数据规模、适配方式、对齐或测试时推理。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Jared Kaplan、Sam McCandlish、Tom Henighan、Tom B. Brown、Benjamin Chess、Rewon Child、Scott Gray、Alec Radford、Jeffrey Wu、Dario Amodei。

## 核心方法

从技术脉络看，核心设计可以概括为：量化损失随参数、数据和算力变化的幂律关系。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — The loss scales as a power-law with model size, dataset size, and the amount of compute used for training, with some trends spanning more than seven orders of magnitude.
>
> **中文** — 损失与模型大小、数据集大小和用于训练的计算量呈幂律关系，某些趋势跨越七个数量级以上。

> **English** — Other architectural details such as network width or depth have minimal effects within a wide range.
>
> **中文** — 其他架构细节（例如网络宽度或深度）在大范围内影响最小。

### 论文摘要（英文原文）

> We study empirical scaling laws for language model performance on the cross-entropy loss. The loss scales as a power-law with model size, dataset size, and the amount of compute used for training, with some trends spanning more than seven orders of magnitude. Other architectural details such as network width or depth have minimal effects within a wide range. Simple equations govern the dependence of overfitting on model/dataset size and the dependence of training speed on model size. These relationships allow us to determine the optimal allocation of a fixed compute budget. Larger models are significantly more sample-efficient, such that optimally compute-efficient training involves training very large models on a relatively modest amount of data and stopping significantly before convergence.

### 论文摘要（中文翻译）

> 我们研究语言模型在交叉熵损失方面的性能的经验缩放定律。损失与模型大小、数据集大小和用于训练的计算量呈幂律关系，某些趋势跨越七个数量级以上。其他架构细节（例如网络宽度或深度）在大范围内影响最小。简单的方程控制过度拟合对模型/数据集大小的依赖性以及训练速度对模型大小的依赖性。这些关系使我们能够确定固定计算预算的最佳分配。较大的模型的样本效率明显更高，因此最佳计算效率训练涉及在相对适量的数据上训练非常大的模型，并在收敛之前显着停止。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — These relationships allow us to determine the optimal allocation of a fixed compute budget.
>
> **中文** — 这些关系使我们能够确定固定计算预算的最佳分配。

> **English** — Larger models are significantly more sample-efficient, such that optimally compute-efficient training involves training very large models on a relatively modest amount of data and stopping significantly before convergence.
>
> **中文** — 较大的模型的样本效率明显更高，因此最佳计算效率训练涉及在相对适量的数据上训练非常大的模型，并在收敛之前显着停止。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：量化损失随参数、数据和算力变化的幂律关系。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `milestone`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

预训练数据、算力和后训练细节往往难以完全复现；基准增益也不能自动推出事实可靠性、安全性或真实任务泛化。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`gpt3`。
- 后续工作：`chinchilla`、`switch`、`palm`。
- 分类：`milestone`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：记录 tokenizer、语料版本、有效 token 数、上下文长度和后训练阶段；基础模型、指令模型与解码策略必须分开比较。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2001.08361)
- 官方代码：未确认。
