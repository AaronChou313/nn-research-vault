# Transformers are Sample-Efficient World Models

> `iris` · 2022 · `wm` · `major`

## 标题对照

- **English** — Transformers are Sample-Efficient World Models
- **中文** — 变形金刚是样本高效的世界模型

## 一句话定位

用离散自编码器和自回归 Transformer 构建像素世界模型，并在想象轨迹中训练 Atari 策略。

## 研究背景与问题

该工作位于世界模型路线，通过学习环境动力学支持预测、规划、策略学习或交互式生成；模型误差累积是共同风险。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Vincent Micheli、Eloi Alonso、François Fleuret。

## 核心方法

从技术脉络看，核心设计可以概括为：用离散自编码器和自回归 Transformer 构建像素世界模型，并在想象轨迹中训练 Atari 策略。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — Motivated by the success of Transformers in sequence modeling tasks, we introduce IRIS, a data-efficient agent that learns in a world model composed of a discrete autoencoder and an autoregressive Transformer.
>
> **中文** — 受 Transformer 在序列建模任务中取得成功的激励，我们引入了 IRIS，这是一种数据高效的代理，可以在由离散自动编码器和自回归 Transformer 组成的世界模型中学习。

### 论文摘要（英文原文）

> Deep reinforcement learning agents are notoriously sample inefficient, which considerably limits their application to real-world problems. Recently, many model-based methods have been designed to address this issue, with learning in the imagination of a world model being one of the most prominent approaches. However, while virtually unlimited interaction with a simulated environment sounds appealing, the world model has to be accurate over extended periods of time. Motivated by the success of Transformers in sequence modeling tasks, we introduce IRIS, a data-efficient agent that learns in a world model composed of a discrete autoencoder and an autoregressive Transformer. With the equivalent of only two hours of gameplay in the Atari 100k benchmark, IRIS achieves a mean human normalized score of 1.046, and outperforms humans on 10 out of 26 games, setting a new state of the art for methods without lookahead search. To foster future research on Transformers and world models for sample-efficient reinforcement learning, we release our code and models at https://github.com/eloialonso/iris.

### 论文摘要（中文翻译）

> 众所周知，深度强化学习代理的样本效率低下，这极大地限制了它们在现实世界问题中的应用。最近，许多基于模型的方法被设计来解决这个问题，其中在世界模型的想象中学习是最突出的方法之一。然而，虽然与模拟环境几乎无限的交互听起来很吸引人，但世界模型必须在很长一段时间内保持准确。受 Transformer 在序列建模任务中取得成功的激励，我们引入了 IRIS，这是一种数据高效的代理，可以在由离散自动编码器和自回归 Transformer 组成的世界模型中学习。在 Atari 100k 基准测试中，仅玩两个小时的游戏，IRIS 的人类标准化平均得分为 1.046，并且在 26 场游戏中的 10 场比赛中优于人类，为无需前瞻搜索的方法设定了新的技术水平。为了促进未来对 Transformer 和样本高效强化学习世界模型的研究，我们在 https://github.com/eloialonso/iris 发布了我们的代码和模型。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — With the equivalent of only two hours of gameplay in the Atari 100k benchmark, IRIS achieves a mean human normalized score of 1.046, and outperforms humans on 10 out of 26 games, setting a new state of the art for methods without lookahead search.
>
> **中文** — 在 Atari 100k 基准测试中，仅玩两个小时的游戏，IRIS 的人类标准化平均得分为 1.046，并且在 26 场游戏中的 10 场比赛中优于人类，为无需前瞻搜索的方法设定了新的技术水平。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：用离散自编码器和自回归 Transformer 构建像素世界模型，并在想象轨迹中训练 Atari 策略。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

多步生成会放大微小模型误差，视觉逼真也不保证动力学正确；规划收益必须在闭环干预和分布外状态中验证。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`dreamer`、`transformer`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/eloialonso/iris)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：同时报告单步预测、多步 rollout、规划回报与真实环境样本量；用闭环干预检查模型是否学到动作相关动力学。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2209.00588)
- [官方代码仓库](https://github.com/eloialonso/iris)
