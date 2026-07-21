# Dream to Control: Learning Behaviors by Latent Imagination

> `dreamer` · 2020 · `wm` · `milestone`

## 标题对照

- **English** — Dream to Control: Learning Behaviors by Latent Imagination
- **中文** — 控制梦想：通过潜在想象力学习行为

## 一句话定位

直接在潜在动力学中学习策略，实现纯想象训练。

## 研究背景与问题

该工作位于世界模型路线，通过学习环境动力学支持预测、规划、策略学习或交互式生成；模型误差累积是共同风险。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Danijar Hafner、Timothy Lillicrap、Jimmy Ba、Mohammad Norouzi。

## 核心方法

从技术脉络看，核心设计可以概括为：直接在潜在动力学中学习策略，实现纯想象训练。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — We present Dreamer, a reinforcement learning agent that solves long-horizon tasks from images purely by latent imagination.
>
> **中文** — 我们推出了 Dreamer，一种强化学习代理，它纯粹通过潜在想象力解决图像中的长期任务。

### 论文摘要（英文原文）

> Learned world models summarize an agent's experience to facilitate learning complex behaviors. While learning world models from high-dimensional sensory inputs is becoming feasible through deep learning, there are many potential ways for deriving behaviors from them. We present Dreamer, a reinforcement learning agent that solves long-horizon tasks from images purely by latent imagination. We efficiently learn behaviors by propagating analytic gradients of learned state values back through trajectories imagined in the compact state space of a learned world model. On 20 challenging visual control tasks, Dreamer exceeds existing approaches in data-efficiency, computation time, and final performance.

### 论文摘要（中文翻译）

> 学习世界模型总结了代理的经验，以促进学习复杂的行为。虽然通过深度学习从高维感官输入学习世界模型变得可行，但有许多潜在的方法可以从中导出行为。我们推出了 Dreamer，一种强化学习代理，它纯粹通过潜在想象力解决图像中的长期任务。我们通过将学习状态值的分析梯度传播回学习世界模型的紧凑状态空间中想象的轨迹来有效地学习行为。在 20 项具有挑战性的视觉控制任务中，Dreamer 在数据效率、计算时间和最终性能方面超越了现有方法。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — We efficiently learn behaviors by propagating analytic gradients of learned state values back through trajectories imagined in the compact state space of a learned world model.
>
> **中文** — 我们通过将学习状态值的分析梯度传播回学习世界模型的紧凑状态空间中想象的轨迹来有效地学习行为。

> **English** — On 20 challenging visual control tasks, Dreamer exceeds existing approaches in data-efficiency, computation time, and final performance.
>
> **中文** — 在 20 项具有挑战性的视觉控制任务中，Dreamer 在数据效率、计算时间和最终性能方面超越了现有方法。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：直接在潜在动力学中学习策略，实现纯想象训练。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `milestone`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

多步生成会放大微小模型误差，视觉逼真也不保证动力学正确；规划收益必须在闭环干预和分布外状态中验证。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`planet`。
- 后续工作：`dreamerv2`、`iris`。
- 分类：`milestone`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/danijar/dreamer)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：同时报告单步预测、多步 rollout、规划回报与真实环境样本量；用闭环干预检查模型是否学到动作相关动力学。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/1912.01603)
- [官方代码仓库](https://github.com/danijar/dreamer)
