# RT-H: Action Hierarchies Using Language

> `rth` · 2024 · `vla` · `improvement`

## 标题对照

- **English** — RT-H: Action Hierarchies Using Language
- **中文** — RT-H：使用语言的操作层次结构

## 一句话定位

在 RT-2 类策略中引入语言动作层级，让模型先预测中间语言动作再生成控制，从而提升可干预性和组合泛化。

## 研究背景与问题

该工作位于视觉语言动作路线，难点是把互联网语义知识落到具身状态和连续、实时、可执行的控制信号。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Suneel Belkhale、Tianli Ding、Ted Xiao、Pierre Sermanet、Quon Vuong、Jonathan Tompson、Yevgen Chebotar、Debidatta Dwibedi、Dorsa Sadigh。

## 核心方法

从技术脉络看，核心设计可以概括为：在 RT-2 类策略中引入语言动作层级，让模型先预测中间语言动作再生成控制，从而提升可干预性和组合泛化。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — Our method RT-H builds an action hierarchy using language motions: it first learns to predict language motions, and conditioned on this and the high-level task, it predicts actions, using visual context at all stages.
>
> **中文** — 我们的方法 RT-H 使用语言动作构建动作层次结构：它首先学习预测语言动作，并以此和高级任务为条件，在所有阶段使用视觉上下文来预测动作。

### 论文摘要（英文原文）

> Language provides a way to break down complex concepts into digestible pieces. Recent works in robot imitation learning use language-conditioned policies that predict actions given visual observations and the high-level task specified in language. These methods leverage the structure of natural language to share data between semantically similar tasks (e.g., "pick coke can" and "pick an apple") in multi-task datasets. However, as tasks become more semantically diverse (e.g., "pick coke can" and "pour cup"), sharing data between tasks becomes harder, so learning to map high-level tasks to actions requires much more demonstration data. To bridge tasks and actions, our insight is to teach the robot the language of actions, describing low-level motions with more fine-grained phrases like "move arm forward". Predicting these language motions as an intermediate step between tasks and actions forces the policy to learn the shared structure of low-level motions across seemingly disparate tasks. Furthermore, a policy that is conditioned on language motions can easily be corrected during execution through human-specified language motions. This enables a new paradigm for flexible policies that can learn from human intervention in language. Our method RT-H builds an action hierarchy using language motions: it first learns to predict language motions, and conditioned on this and the high-level task, it predicts actions, using visual context at all stages. We show that RT-H leverages this language-action hierarchy to learn policies that are more robust and flexible by effectively tapping into multi-task datasets. We show that these policies not only allow for responding to language interventions, but can also learn from such interventions and outperform methods that learn from teleoperated interventions. Our website and videos are found at https://rt-hierarchy.github.io.

### 论文摘要（中文翻译）

> 语言提供了一种将复杂概念分解为易于理解的部分的方法。最近的机器人模仿学习工作使用语言条件策略来预测给定视觉观察和语言指定的高级任务的动作。这些方法利用自然语言的结构在多任务数据集中语义相似的任务（例如“挑选可乐罐”和“挑选苹果”）之间共享数据。然而，随着任务在语义上变得更加多样化（例如，“拿起可乐罐”和“倒杯子”），任务之间共享数据变得更加困难，因此学习将高级任务映射到操作需要更多的演示数据。为了连接任务和动作，我们的见解是教机器人动作语言，用更细粒度的短语（如“向前移动手臂”）描述低级动作。将这些语言动作预测为任务和动作之间的中间步骤，迫使策略学习看似不同的任务中低级动作的共享结构。此外，以语言动作为条件的策略可以在执行过程中通过人类指定的语言动作轻松纠正。这为灵活的政策提供了一种新的范式，可以从人类对语言的干预中学习。我们的方法 RT-H 使用语言动作构建动作层次结构：它首先学习预测语言动作，并以此和高级任务为条件，在所有阶段使用视觉上下文来预测动作。我们表明，RT-H 利用这种语言-动作层次结构，通过有效利用多任务数据集来学习更强大、更灵活的策略。我们表明，这些政策不仅可以对语言干预做出反应，而且还可以从此类干预中学习，并且优于从远程操作干预中学习的方法。我们的网站和视频位于 https://rt-hierarchy.github.io。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — We show that RT-H leverages this language-action hierarchy to learn policies that are more robust and flexible by effectively tapping into multi-task datasets.
>
> **中文** — 我们表明，RT-H 利用这种语言-动作层次结构，通过有效利用多任务数据集来学习更强大、更灵活的策略。

> **English** — We show that these policies not only allow for responding to language interventions, but can also learn from such interventions and outperform methods that learn from teleoperated interventions.
>
> **中文** — 我们表明，这些政策不仅可以对语言干预做出反应，而且还可以从此类干预中学习，并且优于从远程操作干预中学习的方法。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：在 RT-2 类策略中引入语言动作层级，让模型先预测中间语言动作再生成控制，从而提升可干预性和组合泛化。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **相对上游的改动**：该工作被标为改进项，直接基线是 `rt2`；阅读消融时应优先判断增益来自新模块、更多数据还是训练预算。


## 局限与争议

机器人数据规模远小于网络数据，动作空间又依赖硬件；跨形态迁移、闭环安全、时延与失败恢复仍是主要边界。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`rt2`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`improvement`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：记录机器人本体、相机标定、控制频率、动作表示、动作块长度和数据混合比例；离线指标不能替代真实闭环成功率。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2403.01823)
- 官方代码：未确认。
