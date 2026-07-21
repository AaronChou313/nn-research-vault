# When to Trust Your Model: Model-Based Policy Optimization

> `mbpo` · 2019 · `wm` · `milestone`

## 标题对照

- **English** — When to Trust Your Model: Model-Based Policy Optimization
- **中文** — 何时信任您的模型：基于模型的策略优化

## 一句话定位

只使用短模型 rollout 扩充真实经验，以理论和实验平衡模型偏差与数据效率，形成实用的 model-based/model-free 混合范式。

## 研究背景与问题

该工作位于世界模型路线，通过学习环境动力学支持预测、规划、策略学习或交互式生成；模型误差累积是共同风险。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Michael Janner、Justin Fu、Marvin Zhang、Sergey Levine。

## 核心方法

从技术脉络看，核心设计可以概括为：只使用短模型 rollout 扩充真实经验，以理论和实验平衡模型偏差与数据效率，形成实用的 model-based/model-free 混合范式。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — In this paper, we study the role of model usage in policy optimization both theoretically and empirically.
>
> **中文** — 在本文中，我们从理论上和实证上研究了模型使用在政策优化中的作用。

> **English** — We first formulate and analyze a model-based reinforcement learning algorithm with a guarantee of monotonic improvement at each step.
>
> **中文** — 我们首先制定并分析基于模型的强化学习算法，并保证每一步的单调改进。

### 论文摘要（英文原文）

> Designing effective model-based reinforcement learning algorithms is difficult because the ease of data generation must be weighed against the bias of model-generated data. In this paper, we study the role of model usage in policy optimization both theoretically and empirically. We first formulate and analyze a model-based reinforcement learning algorithm with a guarantee of monotonic improvement at each step. In practice, this analysis is overly pessimistic and suggests that real off-policy data is always preferable to model-generated on-policy data, but we show that an empirical estimate of model generalization can be incorporated into such analysis to justify model usage. Motivated by this analysis, we then demonstrate that a simple procedure of using short model-generated rollouts branched from real data has the benefits of more complicated model-based algorithms without the usual pitfalls. In particular, this approach surpasses the sample efficiency of prior model-based methods, matches the asymptotic performance of the best model-free algorithms, and scales to horizons that cause other model-based methods to fail entirely.

### 论文摘要（中文翻译）

> 设计有效的基于模型的强化学习算法很困难，因为必须权衡数据生成的难易程度和模型生成数据的偏差。在本文中，我们从理论上和实证上研究了模型使用在政策优化中的作用。我们首先制定并分析基于模型的强化学习算法，并保证每一步的单调改进。在实践中，这种分析过于悲观，并且表明真实的离策略数据总是优于模型生成的在策略数据，但我们表明可以将模型泛化的经验估计纳入此类分析中，以证明模型使用的合理性。受此分析的启发，我们随后证明，使用从真实数据分支的短模型生成的推出的简单过程具有更复杂的基于模型的算法的优点，而没有常见的陷阱。特别是，这种方法超越了先前基于模型的方法的样本效率，与最佳无模型算法的渐近性能相匹配，并且扩展到导致其他基于模型的方法完全失败的范围。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — We first formulate and analyze a model-based reinforcement learning algorithm with a guarantee of monotonic improvement at each step.
>
> **中文** — 我们首先制定并分析基于模型的强化学习算法，并保证每一步的单调改进。

> **English** — In practice, this analysis is overly pessimistic and suggests that real off-policy data is always preferable to model-generated on-policy data, but we show that an empirical estimate of model generalization can be incorporated into such analysis to justify model usage.
>
> **中文** — 在实践中，这种分析过于悲观，并且表明真实的离策略数据总是优于模型生成的在策略数据，但我们表明可以将模型泛化的经验估计纳入此类分析中，以证明模型使用的合理性。

> **English** — In particular, this approach surpasses the sample efficiency of prior model-based methods, matches the asymptotic performance of the best model-free algorithms, and scales to horizons that cause other model-based methods to fail entirely.
>
> **中文** — 特别是，这种方法超越了先前基于模型的方法的样本效率，与最佳无模型算法的渐近性能相匹配，并且扩展到导致其他基于模型的方法完全失败的范围。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：只使用短模型 rollout 扩充真实经验，以理论和实验平衡模型偏差与数据效率，形成实用的 model-based/model-free 混合范式。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `milestone`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

多步生成会放大微小模型误差，视觉逼真也不保证动力学正确；规划收益必须在闭环干预和分布外状态中验证。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`pets`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`milestone`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/jannerm/mbpo)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：同时报告单步预测、多步 rollout、规划回报与真实环境样本量；用闭环干预检查模型是否学到动作相关动力学。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/1906.08253)
- [官方代码仓库](https://github.com/jannerm/mbpo)
