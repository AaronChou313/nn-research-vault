# Learning to Navigate Unseen Environments: Back Translation with Environmental Dropout

> `envdrop` · 2019 · `vln` · `major`

## 标题对照

- **English** — Learning to Navigate Unseen Environments: Back Translation with Environmental Dropout
- **中文** — 学习驾驭看不见的环境：使用环境 Dropout 进行反向翻译

## 一句话定位

用环境一致的特征丢弃模拟未见环境，并结合回译构造新路径—指令数据，直接针对 VLN 泛化鸿沟。

## 研究背景与问题

该工作位于视觉语言导航路线，必须把自然语言指令、第一视角观测、空间记忆和序列动作闭环起来。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Hao Tan、Licheng Yu、Mohit Bansal。

## 核心方法

从技术脉络看，核心设计可以概括为：用环境一致的特征丢弃模拟未见环境，并结合回译构造新路径—指令数据，直接针对 VLN 泛化鸿沟。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — A grand goal in AI is to build a robot that can accurately navigate based on natural language instructions, which requires the agent to perceive the scene, understand and ground language, and act in the real-world environment.
>
> **中文** — 人工智能的一个宏伟目标是构建一个能够基于自然语言指令精确导航的机器人，这需要代理感知场景、理解地面语言并在现实环境中采取行动。

> **English** — In this paper, we present a generalizable navigational agent.
>
> **中文** — 在本文中，我们提出了一种可推广的导航代理。

> **English** — To generate these unseen triplets, we propose a simple but effective 'environmental dropout' method to mimic unseen environments, which overcomes the problem of limited seen environment variability.
>
> **中文** — 为了生成这些看不见的三元组，我们提出了一种简单但有效的“环境退出”方法来模仿看不见的环境，这克服了有限的可见环境变化的问题。

### 论文摘要（英文原文）

> A grand goal in AI is to build a robot that can accurately navigate based on natural language instructions, which requires the agent to perceive the scene, understand and ground language, and act in the real-world environment. One key challenge here is to learn to navigate in new environments that are unseen during training. Most of the existing approaches perform dramatically worse in unseen environments as compared to seen ones. In this paper, we present a generalizable navigational agent. Our agent is trained in two stages. The first stage is training via mixed imitation and reinforcement learning, combining the benefits from both off-policy and on-policy optimization. The second stage is fine-tuning via newly-introduced 'unseen' triplets (environment, path, instruction). To generate these unseen triplets, we propose a simple but effective 'environmental dropout' method to mimic unseen environments, which overcomes the problem of limited seen environment variability. Next, we apply semi-supervised learning (via back-translation) on these dropped-out environments to generate new paths and instructions. Empirically, we show that our agent is substantially better at generalizability when fine-tuned with these triplets, outperforming the state-of-art approaches by a large margin on the private unseen test set of the Room-to-Room task, and achieving the top rank on the leaderboard.

### 论文摘要（中文翻译）

> 人工智能的一个宏伟目标是构建一个能够基于自然语言指令精确导航的机器人，这需要代理感知场景、理解地面语言并在现实环境中采取行动。这里的一个关键挑战是学习如何在训练期间看不见的新环境中导航。与可见环境相比，大多数现有方法在不可见环境中的表现要差得多。在本文中，我们提出了一种可推广的导航代理。我们的代理分两个阶段进行培训。第一阶段是通过混合模仿和强化学习进行训练，结合离策略和在策略优化的好处。第二阶段是通过新引入的“看不见的”三元组（环境、路径、指令）进行微调。为了生成这些看不见的三元组，我们提出了一种简单但有效的“环境退出”方法来模仿看不见的环境，这克服了有限的可见环境变化的问题。接下来，我们在这些退出环境上应用半监督学习（通过反向翻译）来生成新的路径和指令。根据经验，我们表明，当对这些三元组进行微调时，我们的代理在泛化性方面要好得多，在 Room-to-Room 任务的私人未见过的测试集上大大优于最先进的方法，并在排行榜上名列前茅。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Empirically, we show that our agent is substantially better at generalizability when fine-tuned with these triplets, outperforming the state-of-art approaches by a large margin on the private unseen test set of the Room-to-Room task, and achieving the top rank on the leaderboard.
>
> **中文** — 根据经验，我们表明，当对这些三元组进行微调时，我们的代理在泛化性方面要好得多，在 Room-to-Room 任务的私人未见过的测试集上大大优于最先进的方法，并在排行榜上名列前茅。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：用环境一致的特征丢弃模拟未见环境，并结合回译构造新路径—指令数据，直接针对 VLN 泛化鸿沟。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

模拟器、预定义可导航图和静态扫描会简化真实感知与控制；未见环境得分不能完全代表真实机器人部署能力。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`speaker`、`r2r`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/airsplay/R2R-EnvDrop)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：使用官方 simulator、特征文件和评测脚本，分别报告 seen/unseen、SR、SPL 等指标；连续环境还要固定低层控制器。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/1904.04195)
- [官方代码仓库](https://github.com/airsplay/R2R-EnvDrop)
