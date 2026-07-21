# Playing Atari with Deep Reinforcement Learning

> `dqn` · 2013 · `nn` · `milestone`

## 标题对照

- **English** — Playing Atari with Deep Reinforcement Learning
- **中文** — 通过深度强化学习玩 Atari

## 一句话定位

以卷积网络近似动作价值函数，并通过经验回放和目标网络稳定训练，开启深度强化学习的通用感知控制路线。

## 研究背景与问题

该工作位于通用神经网络主干，关注表示能力、可优化性、生成建模或从高维感知到决策的基本机制。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Volodymyr Mnih、Koray Kavukcuoglu、David Silver、Alex Graves、Ioannis Antonoglou、Daan Wierstra、Martin Riedmiller。

## 核心方法

从技术脉络看，核心设计可以概括为：以卷积网络近似动作价值函数，并通过经验回放和目标网络稳定训练，开启深度强化学习的通用感知控制路线。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — We present the first deep learning model to successfully learn control policies directly from high-dimensional sensory input using reinforcement learning.
>
> **中文** — 我们提出了第一个深度学习模型，可以使用强化学习直接从高维感官输入成功学习控制策略。

> **English** — We apply our method to seven Atari 2600 games from the Arcade Learning Environment, with no adjustment of the architecture or learning algorithm.
>
> **中文** — 我们将我们的方法应用于街机学习环境中的七款 Atari 2600 游戏，无需调整架构或学习算法。

### 论文摘要（英文原文）

> We present the first deep learning model to successfully learn control policies directly from high-dimensional sensory input using reinforcement learning. The model is a convolutional neural network, trained with a variant of Q-learning, whose input is raw pixels and whose output is a value function estimating future rewards. We apply our method to seven Atari 2600 games from the Arcade Learning Environment, with no adjustment of the architecture or learning algorithm. We find that it outperforms all previous approaches on six of the games and surpasses a human expert on three of them.

### 论文摘要（中文翻译）

> 我们提出了第一个深度学习模型，可以使用强化学习直接从高维感官输入成功学习控制策略。该模型是一个卷积神经网络，采用 Q 学习的变体进行训练，其输入是原始像素，其输出是估计未来奖励的值函数。我们将我们的方法应用于街机学习环境中的七款 Atari 2600 游戏，无需调整架构或学习算法。我们发现它在六款游戏中的表现优于之前的所有方法，并在其中三款游戏中超越了人类专家。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — We find that it outperforms all previous approaches on six of the games and surpasses a human expert on three of them.
>
> **中文** — 我们发现它在六款游戏中的表现优于之前的所有方法，并在其中三款游戏中超越了人类专家。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：以卷积网络近似动作价值函数，并通过经验回放和目标网络稳定训练，开启深度强化学习的通用感知控制路线。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `milestone`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

结果通常依赖特定数据分布、网络规模和优化配方；方法是否在不同模态与规模下保持优势，需要由后续工作检验。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`alexnet`。
- 后续工作：`alphago`、`humanprefs`、`simple`。
- 分类：`milestone`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/kuz/DeepMind-Atari-Deep-Q-Learner)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：固定数据划分与增强策略，报告参数量、训练步数、优化器和随机种子；生成模型还要分别评估保真度、覆盖度和采样成本。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/1312.5602)
- [官方代码仓库](https://github.com/kuz/DeepMind-Atari-Deep-Q-Learner)
