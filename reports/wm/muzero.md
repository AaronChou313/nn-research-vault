# Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model

> `muzero` · 2020 · `wm` · `milestone`

## 标题对照

- **English** — Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model
- **中文** — 通过学习模型进行规划，掌握 Atari、围棋、国际象棋和将棋

## 一句话定位

不重建观测，只学习适合奖励、价值和树搜索规划的动力学。

## 研究背景与问题

该工作位于世界模型路线，通过学习环境动力学支持预测、规划、策略学习或交互式生成；模型误差累积是共同风险。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Julian Schrittwieser、Ioannis Antonoglou、Thomas Hubert、Karen Simonyan、Laurent Sifre、Simon Schmitt、Arthur Guez、Edward Lockhart、Demis Hassabis、Thore Graepel、Timothy Lillicrap、David Silver。

## 核心方法

从技术脉络看，核心设计可以概括为：不重建观测，只学习适合奖励、价值和树搜索规划的动力学。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — In this work we present the MuZero algorithm which, by combining a tree-based search with a learned model, achieves superhuman performance in a range of challenging and visually complex domains, without any knowledge of their underlying dynamics.
>
> **中文** — 在这项工作中，我们提出了 MuZero 算法，该算法通过将基于树的搜索与学习模型相结合，在一系列具有挑战性和视觉复杂性的领域中实现了超人的性能，而无需了解其潜在的动态。

### 论文摘要（英文原文）

> Constructing agents with planning capabilities has long been one of the main challenges in the pursuit of artificial intelligence. Tree-based planning methods have enjoyed huge success in challenging domains, such as chess and Go, where a perfect simulator is available. However, in real-world problems the dynamics governing the environment are often complex and unknown. In this work we present the MuZero algorithm which, by combining a tree-based search with a learned model, achieves superhuman performance in a range of challenging and visually complex domains, without any knowledge of their underlying dynamics. MuZero learns a model that, when applied iteratively, predicts the quantities most directly relevant to planning: the reward, the action-selection policy, and the value function. When evaluated on 57 different Atari games - the canonical video game environment for testing AI techniques, in which model-based planning approaches have historically struggled - our new algorithm achieved a new state of the art. When evaluated on Go, chess and shogi, without any knowledge of the game rules, MuZero matched the superhuman performance of the AlphaZero algorithm that was supplied with the game rules.

### 论文摘要（中文翻译）

> 构建具有规划能力的代理长期以来一直是追求人工智能的主要挑战之一。基于树的规划方法在具有挑战性的领域取得了巨大成功，例如国际象棋和围棋，这些领域可以使用完美的模拟器。然而，在现实世界的问题中，控制环境的动态往往是复杂且未知的。在这项工作中，我们提出了 MuZero 算法，该算法通过将基于树的搜索与学习模型相结合，在一系列具有挑战性和视觉复杂性的领域中实现了超人的性能，而无需了解其潜在的动态。 MuZero 学习了一个模型，当迭代应用时，该模型可以预测与规划最直接相关的数量：奖励、行动选择策略和价值函数。当对 57 种不同的 Atari 游戏（用于测试 AI 技术的标准视频游戏环境，其中基于模型的规划方法历来表现不佳）进行评估时，我们的新算法达到了新的最先进水平。当在不了解任何游戏规则的情况下对围棋、国际象棋和将棋进行评估时，MuZero 的表现与游戏规则中提供的 AlphaZero 算法的超人性能相当。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — In this work we present the MuZero algorithm which, by combining a tree-based search with a learned model, achieves superhuman performance in a range of challenging and visually complex domains, without any knowledge of their underlying dynamics.
>
> **中文** — 在这项工作中，我们提出了 MuZero 算法，该算法通过将基于树的搜索与学习模型相结合，在一系列具有挑战性和视觉复杂性的领域中实现了超人的性能，而无需了解其潜在的动态。

> **English** — When evaluated on 57 different Atari games - the canonical video game environment for testing AI techniques, in which model-based planning approaches have historically struggled - our new algorithm achieved a new state of the art.
>
> **中文** — 当对 57 种不同的 Atari 游戏（用于测试 AI 技术的标准视频游戏环境，其中基于模型的规划方法历来表现不佳）进行评估时，我们的新算法达到了新的最先进水平。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：不重建观测，只学习适合奖励、价值和树搜索规划的动力学。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `milestone`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

多步生成会放大微小模型误差，视觉逼真也不保证动力学正确；规划收益必须在闭环干预和分布外状态中验证。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`dyna`。
- 后续工作：`tdmpc`。
- 分类：`milestone`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：同时报告单步预测、多步 rollout、规划回报与真实环境样本量；用闭环干预检查模型是否学到动作相关动力学。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/1911.08265)
- 官方代码：未确认。
