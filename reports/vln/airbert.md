# Airbert: In-domain Pretraining for Vision-and-Language Navigation

> `airbert` · 2021 · `vln` · `major`

## 标题对照

- **English** — Airbert: In-domain Pretraining for Vision-and-Language Navigation
- **中文** — Airbert：视觉和语言导航的域内预训练

## 一句话定位

从房源图文构造室内环境代理数据，并设计轨迹级预训练任务以缩小通用图文预训练与 VLN 的领域差距。

## 研究背景与问题

该工作位于视觉语言导航路线，必须把自然语言指令、第一视角观测、空间记忆和序列动作闭环起来。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Pierre-Louis Guhur、Makarand Tapaswi、Shizhe Chen、Ivan Laptev、Cordelia Schmid。

## 核心方法

从技术脉络看，核心设计可以概括为：从房源图文构造室内环境代理数据，并设计轨迹级预训练任务以缩小通用图文预训练与 VLN 的领域差距。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — In this work, we introduce BnB, a large-scale and diverse in-domain VLN dataset.
>
> **中文** — 在这项工作中，我们介绍了 BnB，一个大规模且多样化的域内 VLN 数据集。

> **English** — Moreover, our in-domain pretraining significantly increases performance on a challenging few-shot VLN evaluation, where we train the model only on VLN instructions from a few houses.
>
> **中文** — 此外，我们的域内预训练显着提高了具有挑战性的几次 VLN 评估的性能，其中我们仅根据来自几个房子的 VLN 指令训练模型。

### 论文摘要（英文原文）

> Vision-and-language navigation (VLN) aims to enable embodied agents to navigate in realistic environments using natural language instructions. Given the scarcity of domain-specific training data and the high diversity of image and language inputs, the generalization of VLN agents to unseen environments remains challenging. Recent methods explore pretraining to improve generalization, however, the use of generic image-caption datasets or existing small-scale VLN environments is suboptimal and results in limited improvements. In this work, we introduce BnB, a large-scale and diverse in-domain VLN dataset. We first collect image-caption (IC) pairs from hundreds of thousands of listings from online rental marketplaces. Using IC pairs we next propose automatic strategies to generate millions of VLN path-instruction (PI) pairs. We further propose a shuffling loss that improves the learning of temporal order inside PI pairs. We use BnB pretrain our Airbert model that can be adapted to discriminative and generative settings and show that it outperforms state of the art for Room-to-Room (R2R) navigation and Remote Referring Expression (REVERIE) benchmarks. Moreover, our in-domain pretraining significantly increases performance on a challenging few-shot VLN evaluation, where we train the model only on VLN instructions from a few houses.

### 论文摘要（中文翻译）

> 视觉和语言导航（VLN）旨在使实体代理能够使用自然语言指令在现实环境中进行导航。鉴于特定领域训练数据的稀缺以及图像和语言输入的高度多样性，将 VLN 代理推广到未见过的环境仍然具有挑战性。最近的方法探索预训练来提高泛化能力，然而，使用通用图像描述数据集或现有的小规模 VLN 环境并不是最理想的，并且导致的改进有限。在这项工作中，我们介绍了 BnB，一个大规模且多样化的域内 VLN 数据集。我们首先从在线租赁市场的数十万个列表中收集图像标题 (IC) 对。接下来，我们使用 IC 对提出自动策略来生成数百万个 VLN 路径指令 (PI) 对。我们进一步提出了一种改组损失，可以改善 PI 对内时间顺序的学习。我们使用 BnB 预训练我们的 Airbert 模型，该模型可以适应判别性和生成性设置，并表明它优于房间到房间 (R2R) 导航和远程引用表达 (REVERIE) 基准的最新技术。此外，我们的域内预训练显着提高了具有挑战性的几次 VLN 评估的性能，其中我们仅根据来自几个房子的 VLN 指令训练模型。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Recent methods explore pretraining to improve generalization, however, the use of generic image-caption datasets or existing small-scale VLN environments is suboptimal and results in limited improvements.
>
> **中文** — 最近的方法探索预训练来提高泛化能力，然而，使用通用图像描述数据集或现有的小规模 VLN 环境并不是最理想的，并且导致的改进有限。

> **English** — We further propose a shuffling loss that improves the learning of temporal order inside PI pairs.
>
> **中文** — 我们进一步提出了一种改组损失，可以改善 PI 对内时间顺序的学习。

> **English** — We use BnB pretrain our Airbert model that can be adapted to discriminative and generative settings and show that it outperforms state of the art for Room-to-Room (R2R) navigation and Remote Referring Expression (REVERIE) benchmarks.
>
> **中文** — 我们使用 BnB 预训练我们的 Airbert 模型，该模型可以适应判别性和生成性设置，并表明它优于房间到房间 (R2R) 导航和远程引用表达 (REVERIE) 基准的最新技术。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：从房源图文构造室内环境代理数据，并设计轨迹级预训练任务以缩小通用图文预训练与 VLN 的领域差距。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

模拟器、预定义可导航图和静态扫描会简化真实感知与控制；未见环境得分不能完全代表真实机器人部署能力。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`vlnbert`、`bert`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/airbert-vln/airbert)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：使用官方 simulator、特征文件和评测脚本，分别报告 seen/unseen、SR、SPL 等指标；连续环境还要固定低层控制器。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2108.09105)
- [官方代码仓库](https://github.com/airbert-vln/airbert)
