# Vision-and-Language Navigation: Interpreting Visually-Grounded Navigation Instructions in Real Environments

> `r2r` · 2017 · `vln` · `benchmark`

## 标题对照

- **English** — Vision-and-Language Navigation: Interpreting Visually-Grounded Navigation Instructions in Real Environments
- **中文** — 视觉和语言导航：在真实环境中解释基于视觉的导航指令

## 一句话定位

在 Matterport3D 中建立自然语言指令到第一视角导航的标准任务，VLN 由此分枝。

## 研究背景与问题

该工作位于视觉语言导航路线，必须把自然语言指令、第一视角观测、空间记忆和序列动作闭环起来。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Peter Anderson、Qi Wu、Damien Teney、Jake Bruce、Mark Johnson、Niko Sünderhauf、Ian Reid、Stephen Gould、Anton van den Hengel。

## 核心方法

从技术脉络看，核心设计可以概括为：在 Matterport3D 中建立自然语言指令到第一视角导航的标准任务，VLN 由此分枝。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — To enable and encourage the application of vision and language methods to the problem of interpreting visually-grounded navigation instructions, we present the Matterport3D Simulator -- a large-scale reinforcement learning environment based on real imagery.
>
> **中文** — 为了实现并鼓励应用视觉和语言方法来解决基于视觉的导航指令的解释问题，我们推出了 Matterport3D 模拟器——一个基于真实图像的大规模强化学习环境。

### 论文摘要（英文原文）

> A robot that can carry out a natural-language instruction has been a dream since before the Jetsons cartoon series imagined a life of leisure mediated by a fleet of attentive robot helpers. It is a dream that remains stubbornly distant. However, recent advances in vision and language methods have made incredible progress in closely related areas. This is significant because a robot interpreting a natural-language navigation instruction on the basis of what it sees is carrying out a vision and language process that is similar to Visual Question Answering. Both tasks can be interpreted as visually grounded sequence-to-sequence translation problems, and many of the same methods are applicable. To enable and encourage the application of vision and language methods to the problem of interpreting visually-grounded navigation instructions, we present the Matterport3D Simulator -- a large-scale reinforcement learning environment based on real imagery. Using this simulator, which can in future support a range of embodied vision and language tasks, we provide the first benchmark dataset for visually-grounded natural language navigation in real buildings -- the Room-to-Room (R2R) dataset.

### 论文摘要（中文翻译）

> 在杰森一家卡通系列想象由一群细心的机器人助手介导的休闲生活之前，能够执行自然语言指令的机器人一直是一个梦想。这是一个依然遥不可及的梦想。然而，视觉和语言方法的最新进展在密切相关的领域取得了令人难以置信的进展。这很重要，因为机器人根据所看到的内容解释自然语言导航指令，正在执行类似于视觉问答的视觉和语言过程。这两个任务都可以解释为基于视觉的序列到序列的翻译问题，并且许多相同的方法都是适用的。为了实现并鼓励应用视觉和语言方法来解决基于视觉的导航指令的解释问题，我们推出了 Matterport3D 模拟器——一个基于真实图像的大规模强化学习环境。使用这个模拟器（未来可以支持一系列具体视觉和语言任务），我们为真实建筑中基于视觉的自然语言导航提供了第一个基准数据集——房间到房间（R2R）数据集。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — To enable and encourage the application of vision and language methods to the problem of interpreting visually-grounded navigation instructions, we present the Matterport3D Simulator -- a large-scale reinforcement learning environment based on real imagery.
>
> **中文** — 为了实现并鼓励应用视觉和语言方法来解决基于视觉的导航指令的解释问题，我们推出了 Matterport3D 模拟器——一个基于真实图像的大规模强化学习环境。

> **English** — Using this simulator, which can in future support a range of embodied vision and language tasks, we provide the first benchmark dataset for visually-grounded natural language navigation in real buildings -- the Room-to-Room (R2R) dataset.
>
> **中文** — 使用这个模拟器（未来可以支持一系列具体视觉和语言任务），我们为真实建筑中基于视觉的自然语言导航提供了第一个基准数据集——房间到房间（R2R）数据集。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：在 Matterport3D 中建立自然语言指令到第一视角导航的标准任务，VLN 由此分枝。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `benchmark`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

模拟器、预定义可导航图和静态扫描会简化真实感知与控制；未见环境得分不能完全代表真实机器人部署能力。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`showtell`。
- 后续工作：`speaker`、`vlnbert`、`rxr`、`hamt`、`navgpt`、`envdrop`、`vlnce`。
- 分类：`benchmark`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：使用官方 simulator、特征文件和评测脚本，分别报告 seen/unseen、SR、SPL 等指标；连续环境还要固定低层控制器。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/1711.07280)
- 官方代码：未确认。
