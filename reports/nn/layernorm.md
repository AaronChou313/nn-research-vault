# Layer Normalization

> `layernorm` · 2016 · `nn` · `milestone`

## 标题对照

- **English** — Layer Normalization
- **中文** — 层归一化

## 一句话定位

在单个样本的特征维度上归一化激活，摆脱批量统计依赖，成为循环网络和 Transformer 的关键稳定训练组件。

## 研究背景与问题

该工作位于通用神经网络主干，关注表示能力、可优化性、生成建模或从高维感知到决策的基本机制。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Jimmy Lei Ba、Jamie Ryan Kiros、Geoffrey E. Hinton。

## 核心方法

从技术脉络看，核心设计可以概括为：在单个样本的特征维度上归一化激活，摆脱批量统计依赖，成为循环网络和 Transformer 的关键稳定训练组件。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — One way to reduce the training time is to normalize the activities of the neurons.
>
> **中文** — 减少训练时间的一种方法是使神经元的活动正常化。

> **English** — A recently introduced technique called batch normalization uses the distribution of the summed input to a neuron over a mini-batch of training cases to compute a mean and variance which are then used to normalize the summed input to that neuron on each training case.
>
> **中文** — 最近引入的一种称为批量归一化的技术，使用小批量训练案例中神经元的输入总和的分布来计算均值和方差，然后使用它们对每个训练案例上该神经元的输入总和进行归一化。

### 论文摘要（英文原文）

> Training state-of-the-art, deep neural networks is computationally expensive. One way to reduce the training time is to normalize the activities of the neurons. A recently introduced technique called batch normalization uses the distribution of the summed input to a neuron over a mini-batch of training cases to compute a mean and variance which are then used to normalize the summed input to that neuron on each training case. This significantly reduces the training time in feed-forward neural networks. However, the effect of batch normalization is dependent on the mini-batch size and it is not obvious how to apply it to recurrent neural networks. In this paper, we transpose batch normalization into layer normalization by computing the mean and variance used for normalization from all of the summed inputs to the neurons in a layer on a single training case. Like batch normalization, we also give each neuron its own adaptive bias and gain which are applied after the normalization but before the non-linearity. Unlike batch normalization, layer normalization performs exactly the same computation at training and test times. It is also straightforward to apply to recurrent neural networks by computing the normalization statistics separately at each time step. Layer normalization is very effective at stabilizing the hidden state dynamics in recurrent networks. Empirically, we show that layer normalization can substantially reduce the training time compared with previously published techniques.

### 论文摘要（中文翻译）

> 训练最先进的深度神经网络的计算成本很高。减少训练时间的一种方法是使神经元的活动正常化。最近引入的一种称为批量归一化的技术，使用小批量训练案例中神经元的输入总和的分布来计算均值和方差，然后使用它们对每个训练案例上该神经元的输入总和进行归一化。这显着减少了前馈神经网络的训练时间。然而，批量归一化的效果取决于小批量大小，如何将其应用于循环神经网络并不明显。在本文中，我们通过计算单个训练案例中层中神经元的所有总输入的均值和方差来将批量归一化转换为层归一化。与批量归一化一样，我们也为每个神经元提供自己的自适应偏差和增益，这些偏差和增益在归一化之后但在非线性之前应用。与批量归一化不同，层归一化在训练和测试时执行完全相同的计算。通过在每个时间步分别计算归一化统计数据，也可以直接应用于循环神经网络。层归一化对于稳定循环网络中的隐藏状态动态非常有效。根据经验，我们表明与之前发布的技术相比，层归一化可以大大减少训练时间。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Empirically, we show that layer normalization can substantially reduce the training time compared with previously published techniques.
>
> **中文** — 根据经验，我们表明与之前发布的技术相比，层归一化可以大大减少训练时间。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：在单个样本的特征维度上归一化激活，摆脱批量统计依赖，成为循环网络和 Transformer 的关键稳定训练组件。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `milestone`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

结果通常依赖特定数据分布、网络规模和优化配方；方法是否在不同模态与规模下保持优势，需要由后续工作检验。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`batchnorm`、`lstm`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`milestone`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：固定数据划分与增强策略，报告参数量、训练步数、优化器和随机种子；生成模型还要分别评估保真度、覆盖度和采样成本。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/1607.06450)
- 官方代码：未确认。
