# Mastering Diverse Domains through World Models

> `dreamerv3` · 2023 · `wm` · `milestone`

## 标题对照

- **English** — Mastering Diverse Domains through World Models
- **中文** — 通过世界模型掌握不同领域

## 一句话定位

固定超参数跨越 150 多项任务，展示世界模型的通用性。

## 研究背景与问题

该工作位于世界模型路线，通过学习环境动力学支持预测、规划、策略学习或交互式生成；模型误差累积是共同风险。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Danijar Hafner、Jurgis Pasukonis、Jimmy Ba、Timothy Lillicrap。

## 核心方法

从技术脉络看，核心设计可以概括为：固定超参数跨越 150 多项任务，展示世界模型的通用性。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — We present DreamerV3, a general algorithm that outperforms specialized methods across over 150 diverse tasks, with a single configuration.
>
> **中文** — 我们推出了 DreamerV3，这是一种通用算法，通过单一配置，它在 150 多个不同任务中的性能优于专用方法。

> **English** — Robustness techniques based on normalization, balancing, and transformations enable stable learning across domains.
>
> **中文** — 基于规范化、平衡和转换的鲁棒性技术可实现跨领域的稳定学习。

### 论文摘要（英文原文）

> Developing a general algorithm that learns to solve tasks across a wide range of applications has been a fundamental challenge in artificial intelligence. Although current reinforcement learning algorithms can be readily applied to tasks similar to what they have been developed for, configuring them for new application domains requires significant human expertise and experimentation. We present DreamerV3, a general algorithm that outperforms specialized methods across over 150 diverse tasks, with a single configuration. Dreamer learns a model of the environment and improves its behavior by imagining future scenarios. Robustness techniques based on normalization, balancing, and transformations enable stable learning across domains. Applied out of the box, Dreamer is the first algorithm to collect diamonds in Minecraft from scratch without human data or curricula. This achievement has been posed as a significant challenge in artificial intelligence that requires exploring farsighted strategies from pixels and sparse rewards in an open world. Our work allows solving challenging control problems without extensive experimentation, making reinforcement learning broadly applicable.

### 论文摘要（中文翻译）

> 开发一种能够学习解决各种应用任务的通用算法一直是人工智能领域的一项基本挑战。尽管当前的强化学习算法可以很容易地应用于与其开发目的类似的任务，但为新的应用领域配置它们需要大量的人类专业知识和实验。我们推出了 DreamerV3，这是一种通用算法，通过单一配置，它在 150 多个不同任务中的性能优于专用方法。梦想家通过想象未来场景来学习环境模型并改善其行为。基于规范化、平衡和转换的鲁棒性技术可实现跨领域的稳定学习。 Dreamer 开箱即用，是第一个在 Minecraft 中从头开始收集钻石的算法，无需人工数据或课程。这一成就被视为人工智能领域的重大挑战，需要在开放世界中从像素和稀疏奖励中探索有远见的策略。我们的工作无需进行大量实验即可解决具有挑战性的控制问题，从而使强化学习得到广泛应用。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — We present DreamerV3, a general algorithm that outperforms specialized methods across over 150 diverse tasks, with a single configuration.
>
> **中文** — 我们推出了 DreamerV3，这是一种通用算法，通过单一配置，它在 150 多个不同任务中的性能优于专用方法。

> **English** — Dreamer learns a model of the environment and improves its behavior by imagining future scenarios.
>
> **中文** — 梦想家通过想象未来场景来学习环境模型并改善其行为。

> **English** — This achievement has been posed as a significant challenge in artificial intelligence that requires exploring farsighted strategies from pixels and sparse rewards in an open world.
>
> **中文** — 这一成就被视为人工智能领域的重大挑战，需要在开放世界中从像素和稀疏奖励中探索有远见的策略。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：固定超参数跨越 150 多项任务，展示世界模型的通用性。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `milestone`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

多步生成会放大微小模型误差，视觉逼真也不保证动力学正确；规划收益必须在闭环干预和分布外状态中验证。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`dreamerv2`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`milestone`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/danijar/dreamerv3)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：同时报告单步预测、多步 rollout、规划回报与真实环境样本量；用闭环干预检查模型是否学到动作相关动力学。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2301.04104)
- [官方代码仓库](https://github.com/danijar/dreamerv3)
