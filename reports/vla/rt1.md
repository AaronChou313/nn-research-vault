# RT-1: Robotics Transformer for Real-World Control at Scale

> `rt1` · 2022 · `vla` · `major`

## 标题对照

- **English** — RT-1: Robotics Transformer for Real-World Control at Scale
- **中文** — RT-1：用于大规模现实世界控制的机器人变压器

## 一句话定位

在真实机器人与 700 多项任务上验证机器人策略规模化。

## 研究背景与问题

该工作位于视觉语言动作路线，难点是把互联网语义知识落到具身状态和连续、实时、可执行的控制信号。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Anthony Brohan、Noah Brown、Justice Carbajal、Yevgen Chebotar、Joseph Dabis、Chelsea Finn、Keerthana Gopalakrishnan、Karol Hausman、Alex Herzog、Jasmine Hsu、Julian Ibarz、Brian Ichter 等。

## 核心方法

从技术脉络看，核心设计可以概括为：在真实机器人与 700 多项任务上验证机器人策略规模化。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — In this paper, we present a model class, dubbed Robotics Transformer, that exhibits promising scalable model properties.
>
> **中文** — 在本文中，我们提出了一个名为 Robotics Transformer 的模型类，它展现了有前途的可扩展模型属性。

> **English** — We verify our conclusions in a study of different model classes and their ability to generalize as a function of the data size, model size, and data diversity based on a large-scale data collection on real robots performing real-world tasks.
>
> **中文** — 我们通过对不同模型类别的研究以及它们作为数据大小、模型大小和数据多样性的函数的概括能力来验证我们的结论，这些能力基于执行现实世界任务的真实机器人的大规模数据收集。

### 论文摘要（英文原文）

> By transferring knowledge from large, diverse, task-agnostic datasets, modern machine learning models can solve specific downstream tasks either zero-shot or with small task-specific datasets to a high level of performance. While this capability has been demonstrated in other fields such as computer vision, natural language processing or speech recognition, it remains to be shown in robotics, where the generalization capabilities of the models are particularly critical due to the difficulty of collecting real-world robotic data. We argue that one of the keys to the success of such general robotic models lies with open-ended task-agnostic training, combined with high-capacity architectures that can absorb all of the diverse, robotic data. In this paper, we present a model class, dubbed Robotics Transformer, that exhibits promising scalable model properties. We verify our conclusions in a study of different model classes and their ability to generalize as a function of the data size, model size, and data diversity based on a large-scale data collection on real robots performing real-world tasks. The project's website and videos can be found at robotics-transformer1.github.io

### 论文摘要（中文翻译）

> 通过从大型、多样化、与任务无关的数据集中转移知识，现代机器学习模型可以零样本或使用小型特定于任务的数据集来解决特定的下游任务，从而达到高水平的性能。虽然这种能力已经在计算机视觉、自然语言处理或语音识别等其他领域得到了证明，但它仍有待在机器人技术中得到证明，由于收集现实世界的机器人数据的困难，模型的泛化能力尤其重要。我们认为，此类通用机器人模型成功的关键之一在于开放式任务无关训练，与可以吸收所有多样化机器人数据的高容量架构相结合。在本文中，我们提出了一个名为 Robotics Transformer 的模型类，它展现了有前途的可扩展模型属性。我们通过对不同模型类别的研究以及它们作为数据大小、模型大小和数据多样性的函数的概括能力来验证我们的结论，这些能力基于执行现实世界任务的真实机器人的大规模数据收集。该项目的网站和视频可以在 robots-transformer1.github.io 上找到

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — We verify our conclusions in a study of different model classes and their ability to generalize as a function of the data size, model size, and data diversity based on a large-scale data collection on real robots performing real-world tasks.
>
> **中文** — 我们通过对不同模型类别的研究以及它们作为数据大小、模型大小和数据多样性的函数的概括能力来验证我们的结论，这些能力基于执行现实世界任务的真实机器人的大规模数据收集。

> **English** — The project's website and videos can be found at robotics-transformer1.github.io
>
> **中文** — 该项目的网站和视频可以在 robots-transformer1.github.io 上找到

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：在真实机器人与 700 多项任务上验证机器人策略规模化。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

机器人数据规模远小于网络数据，动作空间又依赖硬件；跨形态迁移、闭环安全、时延与失败恢复仍是主要边界。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`transformer`。
- 后续工作：`rt2`、`openx`。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：记录机器人本体、相机标定、控制频率、动作表示、动作块长度和数据混合比例；离线指标不能替代真实闭环成功率。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2212.06817)
- 官方代码：未确认。
