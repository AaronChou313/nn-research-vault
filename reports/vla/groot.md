# GR00T N1: An Open Foundation Model for Generalist Humanoid Robots

> `groot` · 2025 · `vla` · `major`

## 标题对照

- **English** — GR00T N1: An Open Foundation Model for Generalist Humanoid Robots
- **中文** — GR00T N1：通用人形机器人的开放基础模型

## 一句话定位

以双系统架构连接多模态推理与连续人形机器人动作。

## 研究背景与问题

该工作位于视觉语言动作路线，难点是把互联网语义知识落到具身状态和连续、实时、可执行的控制信号。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者： NVIDIA、 :、Johan Bjorck、Fernando Castañeda、Nikita Cherniadev、Xingye Da、Runyu Ding、Linxi "Jim" Fan、Yu Fang、Dieter Fox、Fengyuan Hu、Spencer Huang 等。

## 核心方法

从技术脉络看，核心设计可以概括为：以双系统架构连接多模态推理与连续人形机器人动作。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — To this end, we introduce GR00T N1, an open foundation model for humanoid robots.
>
> **中文** — 为此，我们推出了 GR00T N1，一种人形机器人的开放基础模型。

> **English** — We train GR00T N1 with a heterogeneous mixture of real-robot trajectories, human videos, and synthetically generated datasets.
>
> **中文** — 我们使用真实机器人轨迹、人类视频和综合生成的数据集的异构混合物来训练 GR00T N1。

> **English** — Furthermore, we deploy our model on the Fourier GR-1 humanoid robot for language-conditioned bimanual manipulation tasks, achieving strong performance with high data efficiency.
>
> **中文** — 此外，我们将我们的模型部署在 Fourier GR-1 人形机器人上，用于语言调节的双手操作任务，实现了强大的性能和高数据效率。

### 论文摘要（英文原文）

> General-purpose robots need a versatile body and an intelligent mind. Recent advancements in humanoid robots have shown great promise as a hardware platform for building generalist autonomy in the human world. A robot foundation model, trained on massive and diverse data sources, is essential for enabling the robots to reason about novel situations, robustly handle real-world variability, and rapidly learn new tasks. To this end, we introduce GR00T N1, an open foundation model for humanoid robots. GR00T N1 is a Vision-Language-Action (VLA) model with a dual-system architecture. The vision-language module (System 2) interprets the environment through vision and language instructions. The subsequent diffusion transformer module (System 1) generates fluid motor actions in real time. Both modules are tightly coupled and jointly trained end-to-end. We train GR00T N1 with a heterogeneous mixture of real-robot trajectories, human videos, and synthetically generated datasets. We show that our generalist robot model GR00T N1 outperforms the state-of-the-art imitation learning baselines on standard simulation benchmarks across multiple robot embodiments. Furthermore, we deploy our model on the Fourier GR-1 humanoid robot for language-conditioned bimanual manipulation tasks, achieving strong performance with high data efficiency.

### 论文摘要（中文翻译）

> 通用机器人需要多才多艺的身体和聪明的头脑。人形机器人的最新进展显示出作为在人类世界中构建通用自治的硬件平台的巨大前景。在海量且多样化的数据源上进行训练的机器人基础模型对于使机器人能够推理新情况、稳健地处理现实世界的变化以及快速学习新任务至关重要。为此，我们推出了 GR00T N1，一种人形机器人的开放基础模型。 GR00T N1是一款双系统架构的视觉-语言-动作（VLA）模型。视觉语言模块（系统2）通过视觉和语言指令解释环境。随后的扩散变压器模块（系统 1）实时生成流体马达动作。两个模块紧密耦合并进行端到端联合训练。我们使用真实机器人轨迹、人类视频和综合生成的数据集的异构混合物来训练 GR00T N1。我们证明，我们的通用机器人模型 GR00T N1 在多个机器人实施例的标准仿真基准上优于最先进的模仿学习基线。此外，我们将我们的模型部署在 Fourier GR-1 人形机器人上，用于语言调节的双手操作任务，实现了强大的性能和高数据效率。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — We show that our generalist robot model GR00T N1 outperforms the state-of-the-art imitation learning baselines on standard simulation benchmarks across multiple robot embodiments.
>
> **中文** — 我们证明，我们的通用机器人模型 GR00T N1 在多个机器人实施例的标准仿真基准上优于最先进的模仿学习基线。

> **English** — Furthermore, we deploy our model on the Fourier GR-1 humanoid robot for language-conditioned bimanual manipulation tasks, achieving strong performance with high data efficiency.
>
> **中文** — 此外，我们将我们的模型部署在 Fourier GR-1 人形机器人上，用于语言调节的双手操作任务，实现了强大的性能和高数据效率。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：以双系统架构连接多模态推理与连续人形机器人动作。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

机器人数据规模远小于网络数据，动作空间又依赖硬件；跨形态迁移、闭环安全、时延与失败恢复仍是主要边界。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`rt2`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/NVIDIA/Isaac-GR00T)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：记录机器人本体、相机标定、控制频率、动作表示、动作块长度和数据混合比例；离线指标不能替代真实闭环成功率。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2503.14734)
- [官方代码仓库](https://github.com/NVIDIA/Isaac-GR00T)
