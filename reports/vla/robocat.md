# RoboCat: A Self-Improving Generalist Agent for Robotic Manipulation

> `robocat` · 2023 · `vla` · `major`

## 标题对照

- **English** — RoboCat: A Self-Improving Generalist Agent for Robotic Manipulation
- **中文** — RoboCat：一种自我改进的机器人操作多面手

## 一句话定位

在多机器人、多任务数据上训练统一策略，并把新任务微调产生的数据回灌到通用模型形成自我改进循环。

## 研究背景与问题

该工作位于视觉语言动作路线，难点是把互联网语义知识落到具身状态和连续、实时、可执行的控制信号。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Konstantinos Bousmalis、Giulia Vezzani、Dushyant Rao、Coline Devin、Alex X. Lee、Maria Bauza、Todor Davchev、Yuxiang Zhou、Agrim Gupta、Akhil Raju、Antoine Laurens、Claudio Fantacci 等。

## 核心方法

从技术脉络看，核心设计可以概括为：在多机器人、多任务数据上训练统一策略，并把新任务微调产生的数据回灌到通用模型形成自我改进循环。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — Inspired by recent advances in foundation models for vision and language, we propose a multi-embodiment, multi-task generalist agent for robotic manipulation.
>
> **中文** — 受视觉和语言基础模型最新进展的启发，我们提出了一种用于机器人操作的多实施例、多任务通用智能体。

### 论文摘要（英文原文）

> The ability to leverage heterogeneous robotic experience from different robots and tasks to quickly master novel skills and embodiments has the potential to transform robot learning. Inspired by recent advances in foundation models for vision and language, we propose a multi-embodiment, multi-task generalist agent for robotic manipulation. This agent, named RoboCat, is a visual goal-conditioned decision transformer capable of consuming action-labelled visual experience. This data spans a large repertoire of motor control skills from simulated and real robotic arms with varying sets of observations and actions. With RoboCat, we demonstrate the ability to generalise to new tasks and robots, both zero-shot as well as through adaptation using only 100-1000 examples for the target task. We also show how a trained model itself can be used to generate data for subsequent training iterations, thus providing a basic building block for an autonomous improvement loop. We investigate the agent's capabilities, with large-scale evaluations both in simulation and on three different real robot embodiments. We find that as we grow and diversify its training data, RoboCat not only shows signs of cross-task transfer, but also becomes more efficient at adapting to new tasks.

### 论文摘要（中文翻译）

> 利用来自不同机器人和任务的异构机器人经验来快速掌握新颖的技能和实施例的能力有可能改变机器人的学习。受视觉和语言基础模型最新进展的启发，我们提出了一种用于机器人操作的多实施例、多任务通用智能体。该代理名为 RoboCat，是一种视觉目标条件决策转换器，能够消耗带有动作标记的视觉体验。这些数据涵盖了来自模拟和真实机器人手臂的大量运动控制技能，以及不同的观察和动作集。通过 RoboCat，我们展示了泛化到新任务和机器人的能力，既可以是零样本，也可以通过仅使用 100-1000 个目标任务示例进行适应。我们还展示了如何使用经过训练的模型本身来生成用于后续训练迭代的数据，从而为自主改进循环提供基本构建块。我们通过模拟和三个不同的真实机器人实施例进行大规模评估来研究代理的能力。我们发现，随着训练数据的增长和多样化，RoboCat 不仅表现出跨任务迁移的迹象，而且在适应新任务方面也变得更加高效。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — With RoboCat, we demonstrate the ability to generalise to new tasks and robots, both zero-shot as well as through adaptation using only 100-1000 examples for the target task.
>
> **中文** — 通过 RoboCat，我们展示了泛化到新任务和机器人的能力，既可以是零样本，也可以通过仅使用 100-1000 个目标任务示例进行适应。

> **English** — We also show how a trained model itself can be used to generate data for subsequent training iterations, thus providing a basic building block for an autonomous improvement loop.
>
> **中文** — 我们还展示了如何使用经过训练的模型本身来生成用于后续训练迭代的数据，从而为自主改进循环提供基本构建块。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：在多机器人、多任务数据上训练统一策略，并把新任务微调产生的数据回灌到通用模型形成自我改进循环。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

机器人数据规模远小于网络数据，动作空间又依赖硬件；跨形态迁移、闭环安全、时延与失败恢复仍是主要边界。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`gato`、`bcz`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：记录机器人本体、相机标定、控制频率、动作表示、动作块长度和数据混合比例；离线指标不能替代真实闭环成功率。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2306.11706)
- 官方代码：未确认。
