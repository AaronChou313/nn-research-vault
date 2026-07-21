# Learning Latent Dynamics for Planning from Pixels

> `planet` · 2019 · `wm` · `milestone`

## 标题对照

- **English** — Learning Latent Dynamics for Planning from Pixels
- **中文** — 从像素学习规划的潜在动态

## 一句话定位

在紧凑潜在空间学习动力学并在线规划，奠定 Dreamer 路线。

## 研究背景与问题

该工作位于世界模型路线，通过学习环境动力学支持预测、规划、策略学习或交互式生成；模型误差累积是共同风险。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Danijar Hafner、Timothy Lillicrap、Ian Fischer、Ruben Villegas、David Ha、Honglak Lee、James Davidson。

## 核心方法

从技术脉络看，核心设计可以概括为：在紧凑潜在空间学习动力学并在线规划，奠定 Dreamer 路线。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — We propose the Deep Planning Network (PlaNet), a purely model-based agent that learns the environment dynamics from images and chooses actions through fast online planning in latent space.
>
> **中文** — 我们提出了深度规划网络（PlaNet），这是一种纯粹基于模型的代理，可以从图像中学习环境动态，并通过潜在空间中的快速在线规划来选择动作。

> **English** — Moreover, we propose a multi-step variational inference objective that we name latent overshooting.
>
> **中文** — 此外，我们提出了一个多步变分推理目标，我们将其命名为潜在超调。

### 论文摘要（英文原文）

> Planning has been very successful for control tasks with known environment dynamics. To leverage planning in unknown environments, the agent needs to learn the dynamics from interactions with the world. However, learning dynamics models that are accurate enough for planning has been a long-standing challenge, especially in image-based domains. We propose the Deep Planning Network (PlaNet), a purely model-based agent that learns the environment dynamics from images and chooses actions through fast online planning in latent space. To achieve high performance, the dynamics model must accurately predict the rewards ahead for multiple time steps. We approach this using a latent dynamics model with both deterministic and stochastic transition components. Moreover, we propose a multi-step variational inference objective that we name latent overshooting. Using only pixel observations, our agent solves continuous control tasks with contact dynamics, partial observability, and sparse rewards, which exceed the difficulty of tasks that were previously solved by planning with learned models. PlaNet uses substantially fewer episodes and reaches final performance close to and sometimes higher than strong model-free algorithms.

### 论文摘要（中文翻译）

> 对于具有已知环境动态的控制任务来说，规划非常成功。为了在未知环境中利用规划，智能体需要从与世界的交互中学习动态。然而，学习足够准确的动态模型来进行规划一直是一个长期的挑战，特别是在基于图像的领域。我们提出了深度规划网络（PlaNet），这是一种纯粹基于模型的代理，可以从图像中学习环境动态，并通过潜在空间中的快速在线规划来选择动作。为了实现高性能，动态模型必须准确预测多个时间步骤的未来奖励。我们使用具有确定性和随机转换分量的潜在动力学模型来解决这个问题。此外，我们提出了一个多步变分推理目标，我们将其命名为潜在超调。仅使用像素观察，我们的代理就可以解决具有接触动力学、部分可观察性和稀疏奖励的连续控制任务，这超出了之前通过学习模型进行规划来解决的任务的难度。 PlaNet 使用的剧集数量少得多，最终性能接近甚至有时高于强大的无模型算法。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — To achieve high performance, the dynamics model must accurately predict the rewards ahead for multiple time steps.
>
> **中文** — 为了实现高性能，动态模型必须准确预测多个时间步骤的未来奖励。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：在紧凑潜在空间学习动力学并在线规划，奠定 Dreamer 路线。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `milestone`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

多步生成会放大微小模型误差，视觉逼真也不保证动力学正确；规划收益必须在闭环干预和分布外状态中验证。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`worldmodels`。
- 后续工作：`dreamer`、`tdmpc`。
- 分类：`milestone`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/google-research/planet)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：同时报告单步预测、多步 rollout、规划回报与真实环境样本量；用闭环干预检查模型是否学到动作相关动力学。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/1811.04551)
- [官方代码仓库](https://github.com/google-research/planet)
