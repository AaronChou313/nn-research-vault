# Deep Reinforcement Learning from Human Preferences

> `humanprefs` · 2017 · `llm` · `milestone`

## 标题对照

- **English** — Deep Reinforcement Learning from Human Preferences
- **中文** — 根据人类偏好进行深度强化学习

## 一句话定位

从人类对轨迹片段的偏好比较学习奖励模型，再优化策略，使难以手写的目标可以由人类反馈间接指定，是现代 RLHF 的直接上游。

## 研究背景与问题

该工作位于语言模型路线，核心变量通常是预训练目标、模型/数据规模、适配方式、对齐或测试时推理。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Paul Christiano、Jan Leike、Tom B. Brown、Miljan Martic、Shane Legg、Dario Amodei。

## 核心方法

从技术脉络看，核心设计可以概括为：从人类对轨迹片段的偏好比较学习奖励模型，再优化策略，使难以手写的目标可以由人类反馈间接指定，是现代 RLHF 的直接上游。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — In this work, we explore goals defined in terms of (non-expert) human preferences between pairs of trajectory segments.
>
> **中文** — 在这项工作中，我们探索根据（非专家）人类偏好在轨迹段对之间定义的目标。

> **English** — We show that this approach can effectively solve complex RL tasks without access to the reward function, including Atari games and simulated robot locomotion, while providing feedback on less than one percent of our agent's interactions with the environment.
>
> **中文** — 我们证明，这种方法可以有效地解决复杂的 RL 任务，而无需访问奖励函数，包括 Atari 游戏和模拟机器人运动，同时为我们的代理与环境交互的不到百分之一的部分提供反馈。

### 论文摘要（英文原文）

> For sophisticated reinforcement learning (RL) systems to interact usefully with real-world environments, we need to communicate complex goals to these systems. In this work, we explore goals defined in terms of (non-expert) human preferences between pairs of trajectory segments. We show that this approach can effectively solve complex RL tasks without access to the reward function, including Atari games and simulated robot locomotion, while providing feedback on less than one percent of our agent's interactions with the environment. This reduces the cost of human oversight far enough that it can be practically applied to state-of-the-art RL systems. To demonstrate the flexibility of our approach, we show that we can successfully train complex novel behaviors with about an hour of human time. These behaviors and environments are considerably more complex than any that have been previously learned from human feedback.

### 论文摘要（中文翻译）

> 为了使复杂的强化学习 (RL) 系统能够与现实世界环境进行有效交互，我们需要向这些系统传达复杂的目标。在这项工作中，我们探索根据（非专家）人类偏好在轨迹段对之间定义的目标。我们证明，这种方法可以有效地解决复杂的 RL 任务，而无需访问奖励函数，包括 Atari 游戏和模拟机器人运动，同时为我们的代理与环境交互的不到百分之一的部分提供反馈。这大大降低了人类监督的成本，以至于可以实际应用于最先进的强化学习系统。为了证明我们方法的灵活性，我们证明我们可以用大约一个小时的人类时间成功训练复杂的新颖行为。这些行为和环境比以前从人类反馈中了解到的任何行为和环境都要复杂得多。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — We show that this approach can effectively solve complex RL tasks without access to the reward function, including Atari games and simulated robot locomotion, while providing feedback on less than one percent of our agent's interactions with the environment.
>
> **中文** — 我们证明，这种方法可以有效地解决复杂的 RL 任务，而无需访问奖励函数，包括 Atari 游戏和模拟机器人运动，同时为我们的代理与环境交互的不到百分之一的部分提供反馈。

> **English** — To demonstrate the flexibility of our approach, we show that we can successfully train complex novel behaviors with about an hour of human time.
>
> **中文** — 为了证明我们方法的灵活性，我们证明我们可以用大约一个小时的人类时间成功训练复杂的新颖行为。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：从人类对轨迹片段的偏好比较学习奖励模型，再优化策略，使难以手写的目标可以由人类反馈间接指定，是现代 RLHF 的直接上游。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `milestone`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

预训练数据、算力和后训练细节往往难以完全复现；基准增益也不能自动推出事实可靠性、安全性或真实任务泛化。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`dqn`。
- 后续工作：`instructgpt`、`constitutionalai`。
- 分类：`milestone`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：记录 tokenizer、语料版本、有效 token 数、上下文长度和后训练阶段；基础模型、指令模型与解码策略必须分开比较。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/1706.03741)
- 官方代码：未确认。
