# Do As I Can, Not As I Say: Grounding Language in Robotic Affordances

> `saycan` · 2022 · `vla` · `major`

## 标题对照

- **English** — Do As I Can, Not As I Say: Grounding Language in Robotic Affordances
- **中文** — 做我能做的，而不是照我说的：机器人可供性中的语言基础

## 一句话定位

用 LLM 提供任务可用性、机器人价值函数提供动作可行性。

## 研究背景与问题

该工作位于视觉语言动作路线，难点是把互联网语义知识落到具身状态和连续、实时、可执行的控制信号。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Michael Ahn、Anthony Brohan、Noah Brown、Yevgen Chebotar、Omar Cortes、Byron David、Chelsea Finn、Chuyuan Fu、Keerthana Gopalakrishnan、Karol Hausman、Alex Herzog、Daniel Ho 等。

## 核心方法

从技术脉络看，核心设计可以概括为：用 LLM 提供任务可用性、机器人价值函数提供动作可行性。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — We propose to provide real-world grounding by means of pretrained skills, which are used to constrain the model to propose natural language actions that are both feasible and contextually appropriate.
>
> **中文** — 我们建议通过预先训练的技能来提供现实世界的基础，这些技能用于约束模型以提出既可行又适合上下文的自然语言动作。

> **English** — We evaluate our method on a number of real-world robotic tasks, where we show the need for real-world grounding and that this approach is capable of completing long-horizon, abstract, natural language instructions on a mobile manipulator.
>
> **中文** — 我们在许多现实世界的机器人任务上评估了我们的方法，其中我们展示了现实世界接地的需要，并且这种方法能够在移动操纵器上完成长视野、抽象、自然语言指令。

### 论文摘要（英文原文）

> Large language models can encode a wealth of semantic knowledge about the world. Such knowledge could be extremely useful to robots aiming to act upon high-level, temporally extended instructions expressed in natural language. However, a significant weakness of language models is that they lack real-world experience, which makes it difficult to leverage them for decision making within a given embodiment. For example, asking a language model to describe how to clean a spill might result in a reasonable narrative, but it may not be applicable to a particular agent, such as a robot, that needs to perform this task in a particular environment. We propose to provide real-world grounding by means of pretrained skills, which are used to constrain the model to propose natural language actions that are both feasible and contextually appropriate. The robot can act as the language model's "hands and eyes," while the language model supplies high-level semantic knowledge about the task. We show how low-level skills can be combined with large language models so that the language model provides high-level knowledge about the procedures for performing complex and temporally-extended instructions, while value functions associated with these skills provide the grounding necessary to connect this knowledge to a particular physical environment. We evaluate our method on a number of real-world robotic tasks, where we show the need for real-world grounding and that this approach is capable of completing long-horizon, abstract, natural language instructions on a mobile manipulator. The project's website and the video can be found at https://say-can.github.io/.

### 论文摘要（中文翻译）

> 大型语言模型可以编码有关世界的丰富语义知识。这些知识对于旨在执行以自然语言表达的高级、时间扩展指令的机器人来说非常有用。然而，语言模型的一个显着弱点是它们缺乏现实世界的经验，这使得很难在给定的实施例中利用它们进行决策。例如，要求语言模型描述如何清理溢出物可能会产生合理的叙述，但它可能不适用于需要在特定环境中执行此任务的特定代理，例如机器人。我们建议通过预先训练的技能来提供现实世界的基础，这些技能用于约束模型以提出既可行又适合上下文的自然语言动作。机器人可以充当语​​言模型的“手和眼睛”，而语言模型则提供有关任务的高级语义知识。我们展示了如何将低级技能与大型语言模型相结合，以便语言模型提供有关执行复杂和临时扩展指令的过程的高级知识，而与这些技能相关的价值函数提供了将这些知识连接到特定物理环境所需的基础。我们在许多现实世界的机器人任务上评估了我们的方法，其中我们展示了现实世界接地的需要，并且这种方法能够在移动操纵器上完成长视野、抽象、自然语言指令。该项目的网站和视频可以在 https://say-can.github.io/ 找到。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — We show how low-level skills can be combined with large language models so that the language model provides high-level knowledge about the procedures for performing complex and temporally-extended instructions, while value functions associated with these skills provide the grounding necessary to connect this knowledge to a particular physical environment.
>
> **中文** — 我们展示了如何将低级技能与大型语言模型相结合，以便语言模型提供有关执行复杂和临时扩展指令的过程的高级知识，而与这些技能相关的价值函数提供了将这些知识连接到特定物理环境所需的基础。

> **English** — We evaluate our method on a number of real-world robotic tasks, where we show the need for real-world grounding and that this approach is capable of completing long-horizon, abstract, natural language instructions on a mobile manipulator.
>
> **中文** — 我们在许多现实世界的机器人任务上评估了我们的方法，其中我们展示了现实世界接地的需要，并且这种方法能够在移动操纵器上完成长视野、抽象、自然语言指令。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：用 LLM 提供任务可用性、机器人价值函数提供动作可行性。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

机器人数据规模远小于网络数据，动作空间又依赖硬件；跨形态迁移、闭环安全、时延与失败恢复仍是主要边界。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`gpt3`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：记录机器人本体、相机标定、控制频率、动作表示、动作块长度和数据混合比例；离线指标不能替代真实闭环成功率。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2204.01691)
- 官方代码：未确认。
