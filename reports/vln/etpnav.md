# ETPNav: Evolving Topological Planning for Vision-Language Navigation in Continuous Environments

> `etpnav` · 2023 · `vln` · `major`

## 标题对照

- **English** — ETPNav: Evolving Topological Planning for Vision-Language Navigation in Continuous Environments
- **中文** — ETPNav：连续环境中视觉语言导航的演化拓扑规划

## 一句话定位

在线构建并更新拓扑图，在连续环境中分离全局规划与局部控制，增强长程决策和避障。

## 研究背景与问题

该工作位于视觉语言导航路线，必须把自然语言指令、第一视角观测、空间记忆和序列动作闭环起来。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Dong An、Hanqing Wang、Wenguan Wang、Zun Wang、Yan Huang、Keji He、Liang Wang。

## 核心方法

从技术脉络看，核心设计可以概括为：在线构建并更新拓扑图，在连续环境中分离全局规划与局部控制，增强长程决策和避障。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — In this paper, we propose to address a more practical yet challenging counterpart setting - vision-language navigation in continuous environments (VLN-CE).
>
> **中文** — 在本文中，我们建议解决一个更实用但更具挑战性的对应设置 - 连续环境中的视觉语言导航（VLN-CE）。

> **English** — To develop a robust VLN-CE agent, we propose a new navigation framework, ETPNav, which focuses on two critical skills: 1) the capability to abstract environments and generate long-range navigation plans, and 2) the ability of obstacle-avoiding control in continuous environments.
>
> **中文** — 为了开发强大的 VLN-CE 代理，我们提出了一种新的导航框架 ETPNav，该框架侧重于两项关键技能：1）抽象环境并生成远程导航计划的能力，2）连续环境中避障控制的能力。

> **English** — Concurrently, ETPNav utilizes a transformer-based cross-modal planner to generate navigation plans based on topological maps and instructions.
>
> **中文** — 同时，ETPNav 利用基于变压器的跨模式规划器根据拓扑图和指令生成导航计划。

### 论文摘要（英文原文）

> Vision-language navigation is a task that requires an agent to follow instructions to navigate in environments. It becomes increasingly crucial in the field of embodied AI, with potential applications in autonomous navigation, search and rescue, and human-robot interaction. In this paper, we propose to address a more practical yet challenging counterpart setting - vision-language navigation in continuous environments (VLN-CE). To develop a robust VLN-CE agent, we propose a new navigation framework, ETPNav, which focuses on two critical skills: 1) the capability to abstract environments and generate long-range navigation plans, and 2) the ability of obstacle-avoiding control in continuous environments. ETPNav performs online topological mapping of environments by self-organizing predicted waypoints along a traversed path, without prior environmental experience. It privileges the agent to break down the navigation procedure into high-level planning and low-level control. Concurrently, ETPNav utilizes a transformer-based cross-modal planner to generate navigation plans based on topological maps and instructions. The plan is then performed through an obstacle-avoiding controller that leverages a trial-and-error heuristic to prevent navigation from getting stuck in obstacles. Experimental results demonstrate the effectiveness of the proposed method. ETPNav yields more than 10% and 20% improvements over prior state-of-the-art on R2R-CE and RxR-CE datasets, respectively. Our code is available at https://github.com/MarSaKi/ETPNav.

### 论文摘要（中文翻译）

> 视觉语言导航是一项要求代理按照指令在环境中导航的任务。它在嵌入式人工智能领域变得越来越重要，在自主导航、搜索和救援以及人机交互方面具有潜在的应用前景。在本文中，我们建议解决一个更实用但更具挑战性的对应设置 - 连续环境中的视觉语言导航（VLN-CE）。为了开发强大的 VLN-CE 代理，我们提出了一种新的导航框架 ETPNav，该框架侧重于两项关键技能：1）抽象环境并生成远程导航计划的能力，2）连续环境中避障控制的能力。 ETPNav 通过沿着遍历的路径自组织预测航路点来执行环境的在线拓扑映射，无需事先的环境经验。它使代理能够将导航过程分解为高层规划和低层控制。同时，ETPNav 利用基于变压器的跨模式规划器根据拓扑图和指令生成导航计划。然后通过避障控制器执行该计划，该控制器利用试错启发式方法来防止导航卡在障碍物中。实验结果证明了该方法的有效性。 ETPNav 在 R2R-CE 和 RxR-CE 数据集上分别比之前最先进的技术提高了 10% 和 20% 以上。我们的代码可在 https://github.com/MarSaKi/ETPNav 获取。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — ETPNav yields more than 10% and 20% improvements over prior state-of-the-art on R2R-CE and RxR-CE datasets, respectively.
>
> **中文** — ETPNav 在 R2R-CE 和 RxR-CE 数据集上分别比之前最先进的技术提高了 10% 和 20% 以上。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：在线构建并更新拓扑图，在连续环境中分离全局规划与局部控制，增强长程决策和避障。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

模拟器、预定义可导航图和静态扫描会简化真实感知与控制；未见环境得分不能完全代表真实机器人部署能力。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`vlnce`、`duet`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/MarSaKi/ETPNav)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：使用官方 simulator、特征文件和评测脚本，分别报告 seen/unseen、SR、SPL 等指标；连续环境还要固定低层控制器。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2304.03047)
- [官方代码仓库](https://github.com/MarSaKi/ETPNav)
