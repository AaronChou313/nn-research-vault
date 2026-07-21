# Temporal Difference Learning for Model Predictive Control

> `tdmpc` · 2022 · `wm` · `milestone`

## 标题对照

- **English** — Temporal Difference Learning for Model Predictive Control
- **中文** — 模型预测控制的时差学习

## 一句话定位

联合学习潜在动力学、奖励与价值，并在潜空间执行短视野规划，把时序差分学习与 MPC 紧密结合。

## 研究背景与问题

该工作位于世界模型路线，通过学习环境动力学支持预测、规划、策略学习或交互式生成；模型误差累积是共同风险。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Nicklas Hansen、Xiaolong Wang、Hao Su。

## 核心方法

从技术脉络看，核心设计可以概括为：联合学习潜在动力学、奖励与价值，并在潜空间执行短视野规划，把时序差分学习与 MPC 紧密结合。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — Our method, TD-MPC, achieves superior sample efficiency and asymptotic performance over prior work on both state and image-based continuous control tasks from DMControl and Meta-World.
>
> **中文** — 与 DMControl 和 Meta-World 的状态和基于图像的连续控制任务的先前工作相比，我们的方法 TD-MPC 实现了卓越的样本效率和渐近性能。

### 论文摘要（英文原文）

> Data-driven model predictive control has two key advantages over model-free methods: a potential for improved sample efficiency through model learning, and better performance as computational budget for planning increases. However, it is both costly to plan over long horizons and challenging to obtain an accurate model of the environment. In this work, we combine the strengths of model-free and model-based methods. We use a learned task-oriented latent dynamics model for local trajectory optimization over a short horizon, and use a learned terminal value function to estimate long-term return, both of which are learned jointly by temporal difference learning. Our method, TD-MPC, achieves superior sample efficiency and asymptotic performance over prior work on both state and image-based continuous control tasks from DMControl and Meta-World. Code and video results are available at https://nicklashansen.github.io/td-mpc.

### 论文摘要（中文翻译）

> 与无模型方法相比，数据驱动的模型预测控制具有两个关键优势：通过模型学习提高样本效率的潜力，以及随着规划计算预算的增加而获得更好的性能。然而，长期规划成本高昂，而且获得准确的环境模型也充满挑战。在这项工作中，我们结合了无模型方法和基于模型方法的优点。我们使用学习的面向任务的潜在动力学模型在短期内进行局部轨迹优化，并使用学习的终值函数来估计长期回报，两者都是通过时间差异学习联合学习的。与 DMControl 和 Meta-World 的状态和基于图像的连续控制任务的先前工作相比，我们的方法 TD-MPC 实现了卓越的样本效率和渐近性能。代码和视频结果可在 https://nicklashansen.github.io/td-mpc 获取。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Data-driven model predictive control has two key advantages over model-free methods: a potential for improved sample efficiency through model learning, and better performance as computational budget for planning increases.
>
> **中文** — 与无模型方法相比，数据驱动的模型预测控制具有两个关键优势：通过模型学习提高样本效率的潜力，以及随着规划计算预算的增加而获得更好的性能。

> **English** — Our method, TD-MPC, achieves superior sample efficiency and asymptotic performance over prior work on both state and image-based continuous control tasks from DMControl and Meta-World.
>
> **中文** — 与 DMControl 和 Meta-World 的状态和基于图像的连续控制任务的先前工作相比，我们的方法 TD-MPC 实现了卓越的样本效率和渐近性能。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：联合学习潜在动力学、奖励与价值，并在潜空间执行短视野规划，把时序差分学习与 MPC 紧密结合。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `milestone`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

多步生成会放大微小模型误差，视觉逼真也不保证动力学正确；规划收益必须在闭环干预和分布外状态中验证。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`planet`、`muzero`。
- 后续工作：`vjepa2`。
- 分类：`milestone`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/nicklashansen/tdmpc)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：同时报告单步预测、多步 rollout、规划回报与真实环境样本量；用闭环干预检查模型是否学到动作相关动力学。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2203.04955)
- [官方代码仓库](https://github.com/nicklashansen/tdmpc)
