# Beyond the Nav-Graph: Vision-and-Language Navigation in Continuous Environments

> `vlnce` · 2020 · `vln` · `benchmark`

## 标题对照

- **English** — Beyond the Nav-Graph: Vision-and-Language Navigation in Continuous Environments
- **中文** — 超越导航图：连续环境中的视觉和语言导航

## 一句话定位

把离散全景图上的 VLN 推进到连续 3D 环境和低层动作空间，暴露导航图假设与真实机器人控制之间的差距。

## 研究背景与问题

该工作位于视觉语言导航路线，必须把自然语言指令、第一视角观测、空间记忆和序列动作闭环起来。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Jacob Krantz、Erik Wijmans、Arjun Majumdar、Dhruv Batra、Stefan Lee。

## 核心方法

从技术脉络看，核心设计可以概括为：把离散全景图上的 VLN 推进到连续 3D 环境和低层动作空间，暴露导航图假设与真实机器人控制之间的差距。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — By being situated in continuous environments, this setting lifts a number of assumptions implicit in prior work that represents environments as a sparse graph of panoramas with edges corresponding to navigability.
>
> **中文** — 通过位于连续的环境中，此设置提升了先前工作中隐含的许多假设，这些假设将环境表示为具有与可导航性相对应的边缘的稀疏全景图。

> **English** — Specifically, our setting drops the presumptions of known environment topologies, short-range oracle navigation, and perfect agent localization.
>
> **中文** — 具体来说，我们的设置放弃了已知环境拓扑、短程预言机导航和完美代理本地化的假设。

### 论文摘要（英文原文）

> We develop a language-guided navigation task set in a continuous 3D environment where agents must execute low-level actions to follow natural language navigation directions. By being situated in continuous environments, this setting lifts a number of assumptions implicit in prior work that represents environments as a sparse graph of panoramas with edges corresponding to navigability. Specifically, our setting drops the presumptions of known environment topologies, short-range oracle navigation, and perfect agent localization. To contextualize this new task, we develop models that mirror many of the advances made in prior settings as well as single-modality baselines. While some of these techniques transfer, we find significantly lower absolute performance in the continuous setting -- suggesting that performance in prior `navigation-graph' settings may be inflated by the strong implicit assumptions.

### 论文摘要（中文翻译）

> 我们在连续 3D 环境中开发语言引导的导航任务集，其中代理必须执行低级操作才能遵循自然语言导航方向。通过位于连续的环境中，此设置提升了先前工作中隐含的许多假设，这些假设将环境表示为具有与可导航性相对应的边缘的稀疏全景图。具体来说，我们的设置放弃了已知环境拓扑、短程预言机导航和完美代理本地化的假设。为了将这项新任务置于背景中，我们开发了反映先前设置以及单模态基线中取得的许多进步的模型。虽然其中一些技术发生了转移，但我们发现连续设置中的绝对性能明显较低，这表明先前“导航图”设置中的性能可能会因强烈的隐含假设而夸大。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — To contextualize this new task, we develop models that mirror many of the advances made in prior settings as well as single-modality baselines.
>
> **中文** — 为了将这项新任务置于背景中，我们开发了反映先前设置以及单模态基线中取得的许多进步的模型。

> **English** — While some of these techniques transfer, we find significantly lower absolute performance in the continuous setting -- suggesting that performance in prior `navigation-graph' settings may be inflated by the strong implicit assumptions.
>
> **中文** — 虽然其中一些技术发生了转移，但我们发现连续设置中的绝对性能明显较低，这表明先前“导航图”设置中的性能可能会因强烈的隐含假设而夸大。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：把离散全景图上的 VLN 推进到连续 3D 环境和低层动作空间，暴露导航图假设与真实机器人控制之间的差距。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `benchmark`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

模拟器、预定义可导航图和静态扫描会简化真实感知与控制；未见环境得分不能完全代表真实机器人部署能力。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`r2r`。
- 后续工作：`etpnav`、`navillm`。
- 分类：`benchmark`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/jacobkrantz/VLN-CE)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：使用官方 simulator、特征文件和评测脚本，分别报告 seen/unseen、SR、SPL 等指标；连续环境还要固定低层控制器。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2004.02857)
- [官方代码仓库](https://github.com/jacobkrantz/VLN-CE)
