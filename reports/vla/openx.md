# Open X-Embodiment: Robotic Learning Datasets and RT-X Models

> `openx` · 2023.10 · `vla` · `benchmark`

## 标题对照

- **English** — Open X-Embodiment: Robotic Learning Datasets and RT-X Models
- **中文** — Open X-Embodiment：机器人学习数据集和 RT-X 模型

## 一句话定位

汇聚 22 种机器人和 60 个数据集，证明跨形态数据正迁移。

## 研究背景与问题

该工作位于视觉语言动作路线，难点是把互联网语义知识落到具身状态和连续、实时、可执行的控制信号。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Open X-Embodiment Collaboration、Abby O'Neill、Abdul Rehman、Abhinav Gupta、Abhiram Maddukuri、Abhishek Gupta、Abhishek Padalkar、Abraham Lee、Acorn Pooley、Agrim Gupta、Ajay Mandlekar、Ajinkya Jain 等。

## 核心方法

从技术脉络看，核心设计可以概括为：汇聚 22 种机器人和 60 个数据集，证明跨形态数据正迁移。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — In domains from NLP to Computer Vision, this has led to a consolidation of pretrained models, with general pretrained backbones serving as a starting point for many applications.
>
> **中文** — 在从 NLP 到计算机视觉的领域，这导致了预训练模型的整合，通用预训练主干网成为许多应用程序的起点。

> **English** — Can such a consolidation happen in robotics?
>
> **中文** — 机器人技术领域能否实现这样的整合？

### 论文摘要（英文原文）

> Large, high-capacity models trained on diverse datasets have shown remarkable successes on efficiently tackling downstream applications. In domains from NLP to Computer Vision, this has led to a consolidation of pretrained models, with general pretrained backbones serving as a starting point for many applications. Can such a consolidation happen in robotics? Conventionally, robotic learning methods train a separate model for every application, every robot, and even every environment. Can we instead train generalist X-robot policy that can be adapted efficiently to new robots, tasks, and environments? In this paper, we provide datasets in standardized data formats and models to make it possible to explore this possibility in the context of robotic manipulation, alongside experimental results that provide an example of effective X-robot policies. We assemble a dataset from 22 different robots collected through a collaboration between 21 institutions, demonstrating 527 skills (160266 tasks). We show that a high-capacity model trained on this data, which we call RT-X, exhibits positive transfer and improves the capabilities of multiple robots by leveraging experience from other platforms. More details can be found on the project website https://robotics-transformer-x.github.io.

### 论文摘要（中文翻译）

> 在不同数据集上训练的大型高容量模型在有效处理下游应用程序方面取得了显着的成功。在从 NLP 到计算机视觉的领域，这导致了预训练模型的整合，通用预训练主干网成为许多应用程序的起点。机器人技术领域能否实现这样的整合？传统上，机器人学习方法为每个应用程序、每个机器人甚至每个环境训练一个单独的模型。我们是否可以训练能够有效适应新机器人、任务和环境的通用 X 机器人策略？在本文中，我们提供了标准化数据格式和模型的数据集，以便在机器人操作的背景下探索这种可能性，同时实验结果提供了有效的 X 机器人策略的示例。我们通过 21 个机构之间的合作收集了 22 个不同机器人的数据集，展示了 527 项技能（160266 项任务）。我们证明，基于这些数据训练的高容量模型（我们称之为 RT-X）表现出正迁移，并通过利用其他平台的经验来提高多个机器人的能力。更多详细信息可以在项目网站 https://robotics-transformer-x.github.io 上找到。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — We show that a high-capacity model trained on this data, which we call RT-X, exhibits positive transfer and improves the capabilities of multiple robots by leveraging experience from other platforms.
>
> **中文** — 我们证明，基于这些数据训练的高容量模型（我们称之为 RT-X）表现出正迁移，并通过利用其他平台的经验来提高多个机器人的能力。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：汇聚 22 种机器人和 60 个数据集，证明跨形态数据正迁移。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `benchmark`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

机器人数据规模远小于网络数据，动作空间又依赖硬件；跨形态迁移、闭环安全、时延与失败恢复仍是主要边界。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`rt1`。
- 后续工作：`openvla`、`octo`。
- 分类：`benchmark`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/google-deepmind/open_x_embodiment)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：记录机器人本体、相机标定、控制频率、动作表示、动作块长度和数据混合比例；离线指标不能替代真实闭环成功率。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2310.08864)
- [官方代码仓库](https://github.com/google-deepmind/open_x_embodiment)
