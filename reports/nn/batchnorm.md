# Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift

> `batchnorm` · 2015 · `nn` · `major`

## 标题对照

- **English** — Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift
- **中文** — 批量归一化：通过减少内部协变量偏移加速深度网络训练

## 一句话定位

在小批量统计量上标准化中间激活，显著放宽学习率和初始化约束，并改变深层网络的标准训练配方。

## 研究背景与问题

该工作位于通用神经网络主干，关注表示能力、可优化性、生成建模或从高维感知到决策的基本机制。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Sergey Ioffe、Christian Szegedy。

## 核心方法

从技术脉络看，核心设计可以概括为：在小批量统计量上标准化中间激活，显著放宽学习率和初始化约束，并改变深层网络的标准训练配方。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — Our method draws its strength from making normalization a part of the model architecture and performing the normalization for each training mini-batch.
>
> **中文** — 我们的方法的优势在于将归一化作为模型架构的一部分，并对每个训练小批量执行归一化。

### 论文摘要（英文原文）

> Training Deep Neural Networks is complicated by the fact that the distribution of each layer's inputs changes during training, as the parameters of the previous layers change. This slows down the training by requiring lower learning rates and careful parameter initialization, and makes it notoriously hard to train models with saturating nonlinearities. We refer to this phenomenon as internal covariate shift, and address the problem by normalizing layer inputs. Our method draws its strength from making normalization a part of the model architecture and performing the normalization for each training mini-batch. Batch Normalization allows us to use much higher learning rates and be less careful about initialization. It also acts as a regularizer, in some cases eliminating the need for Dropout. Applied to a state-of-the-art image classification model, Batch Normalization achieves the same accuracy with 14 times fewer training steps, and beats the original model by a significant margin. Using an ensemble of batch-normalized networks, we improve upon the best published result on ImageNet classification: reaching 4.9% top-5 validation error (and 4.8% test error), exceeding the accuracy of human raters.

### 论文摘要（中文翻译）

> 训练深度神经网络很复杂，因为在训练过程中，随着前一层参数的变化，每层输入的分布也会发生变化。由于需要较低的学习率和仔细的参数初始化，这会减慢训练速度，并且使得训练具有饱和非线性的模型变得非常困难。我们将这种现象称为内部协变量偏移，并通过标准化层输入来解决该问题。我们的方法的优势在于将归一化作为模型架构的一部分，并对每个训练小批量执行归一化。批量归一化允许我们使用更高的学习率并且对初始化不那么小心。它还充当正则化器，在某些情况下消除了 Dropout 的需要。批量归一化应用于最先进的图像分类模型，以减少 14 倍的训练步骤实现相同的精度，并大幅优于原始模型。使用批量归一化网络集合，我们改进了 ImageNet 分类的最佳已发表结果：达到 4.9% 的 top-5 验证误差（和 4.8% 的测试误差），超过了人类评分者的准确性。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Applied to a state-of-the-art image classification model, Batch Normalization achieves the same accuracy with 14 times fewer training steps, and beats the original model by a significant margin.
>
> **中文** — 批量归一化应用于最先进的图像分类模型，以减少 14 倍的训练步骤实现相同的精度，并大幅优于原始模型。

> **English** — Using an ensemble of batch-normalized networks, we improve upon the best published result on ImageNet classification: reaching 4.9% top-5 validation error (and 4.8% test error), exceeding the accuracy of human raters.
>
> **中文** — 使用批量归一化网络集合，我们改进了 ImageNet 分类的最佳已发表结果：达到 4.9% 的 top-5 验证误差（和 4.8% 的测试误差），超过了人类评分者的准确性。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：在小批量统计量上标准化中间激活，显著放宽学习率和初始化约束，并改变深层网络的标准训练配方。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

结果通常依赖特定数据分布、网络规模和优化配方；方法是否在不同模态与规模下保持优势，需要由后续工作检验。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`alexnet`。
- 后续工作：`layernorm`。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：固定数据划分与增强策略，报告参数量、训练步数、优化器和随机种子；生成模型还要分别评估保真度、覆盖度和采样成本。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/1502.03167)
- 官方代码：未确认。
