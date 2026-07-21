# Octo: An Open-Source Generalist Robot Policy

> `octo` · 2024 · `vla` · `major`

## 标题对照

- **English** — Octo: An Open-Source Generalist Robot Policy
- **中文** — Octo：开源多面手机器人政策

## 一句话定位

支持多种机器人观测与动作空间，并能高效适配新形态。

## 研究背景与问题

该工作位于视觉语言动作路线，难点是把互联网语义知识落到具身状态和连续、实时、可执行的控制信号。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者： Octo Model Team、Dibya Ghosh、Homer Walke、Karl Pertsch、Kevin Black、Oier Mees、Sudeep Dasari、Joey Hejna、Tobias Kreiman、Charles Xu、Jianlan Luo、You Liang Tan 等。

## 核心方法

从技术脉络看，核心设计可以概括为：支持多种机器人观测与动作空间，并能高效适配新形态。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — As a first step, we introduce Octo, a large transformer-based policy trained on 800k trajectories from the Open X-Embodiment dataset, the largest robot manipulation dataset to date.
>
> **中文** — 作为第一步，我们引入了 Octo，这是一个基于 Transformer 的大型策略，在 Open X-Embodiment 数据集（迄今为止最大的机器人操作数据集）的 800k 轨迹上进行了训练。

### 论文摘要（英文原文）

> Large policies pretrained on diverse robot datasets have the potential to transform robotic learning: instead of training new policies from scratch, such generalist robot policies may be finetuned with only a little in-domain data, yet generalize broadly. However, to be widely applicable across a range of robotic learning scenarios, environments, and tasks, such policies need to handle diverse sensors and action spaces, accommodate a variety of commonly used robotic platforms, and finetune readily and efficiently to new domains. In this work, we aim to lay the groundwork for developing open-source, widely applicable, generalist policies for robotic manipulation. As a first step, we introduce Octo, a large transformer-based policy trained on 800k trajectories from the Open X-Embodiment dataset, the largest robot manipulation dataset to date. It can be instructed via language commands or goal images and can be effectively finetuned to robot setups with new sensory inputs and action spaces within a few hours on standard consumer GPUs. In experiments across 9 robotic platforms, we demonstrate that Octo serves as a versatile policy initialization that can be effectively finetuned to new observation and action spaces. We also perform detailed ablations of design decisions for the Octo model, from architecture to training data, to guide future research on building generalist robot models.

### 论文摘要（中文翻译）

> 在不同的机器人数据集上预训练的大型策略有可能改变机器人的学习：这种通用的机器人策略可以只用少量的领域内数据进行微调，但可以广泛推广，而不是从头开始训练新策略。然而，为了广泛适用于各种机器人学习场景、环境和任务，此类策略需要处理不同的传感器和动作空间，适应各种常用的机器人平台，并轻松有效地针对新领域进行微调。在这项工作中，我们的目标是为开发开源、广泛适用的机器人操纵通用政策奠定基础。作为第一步，我们引入了 Octo，这是一个基于 Transformer 的大型策略，在 Open X-Embodiment 数据集（迄今为止最大的机器人操作数据集）的 800k 轨迹上进行了训练。它可以通过语言命令或目标图像进行指令，并且可以在标准消费级 GPU 上在几个小时内通过新的感官输入和动作空间有效地微调机器人设置。在 9 个机器人平台的实验中，我们证明了 Octo 作为一种多功能策略初始化，可以有效地微调到新的观察和行动空间。我们还对 Octo 模型的设计决策（从架构到训练数据）进行了详细的消融，以指导未来构建通用机器人模型的研究。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — In experiments across 9 robotic platforms, we demonstrate that Octo serves as a versatile policy initialization that can be effectively finetuned to new observation and action spaces.
>
> **中文** — 在 9 个机器人平台的实验中，我们证明了 Octo 作为一种多功能策略初始化，可以有效地微调到新的观察和行动空间。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：支持多种机器人观测与动作空间，并能高效适配新形态。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

机器人数据规模远小于网络数据，动作空间又依赖硬件；跨形态迁移、闭环安全、时延与失败恢复仍是主要边界。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`openx`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/octo-models/octo)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：记录机器人本体、相机标定、控制频率、动作表示、动作块长度和数据混合比例；离线指标不能替代真实闭环成功率。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2405.12213)
- [官方代码仓库](https://github.com/octo-models/octo)
