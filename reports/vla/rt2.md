# RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control

> `rt2` · 2023.07 · `vla` · `milestone`

## 标题对照

- **English** — RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control
- **中文** — RT-2：视觉-语言-动作模型将网络知识转移到机器人控制

## 一句话定位

首次明确提出 VLA 类别，把机器人动作表示成文本 token。

## 研究背景与问题

该工作位于视觉语言动作路线，难点是把互联网语义知识落到具身状态和连续、实时、可执行的控制信号。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Anthony Brohan、Noah Brown、Justice Carbajal、Yevgen Chebotar、Xi Chen、Krzysztof Choromanski、Tianli Ding、Danny Driess、Avinava Dubey、Chelsea Finn、Pete Florence、Chuyuan Fu 等。

## 核心方法

从技术脉络看，核心设计可以概括为：首次明确提出 VLA 类别，把机器人动作表示成文本 token。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — To this end, we propose to co-fine-tune state-of-the-art vision-language models on both robotic trajectory data and Internet-scale vision-language tasks, such as visual question answering.
>
> **中文** — 为此，我们建议在机器人轨迹数据和互联网规模的视觉语言任务（例如视觉问答）上共同微调最先进的视觉语言模型。

> **English** — In contrast to other approaches, we propose a simple, general recipe to achieve this goal: in order to fit both natural language responses and robotic actions into the same format, we express the actions as text tokens and incorporate them directly into the training set of the model in the same way as natural language tokens.
>
> **中文** — 与其他方法相比，我们提出了一个简单、通用的方法来实现这一目标：为了使自然语言响应和机器人动作符合相同的格式，我们将动作表示为文本标记，并以与自然语言标记相同的方式将它们直接合并到模型的训练集中。

### 论文摘要（英文原文）

> We study how vision-language models trained on Internet-scale data can be incorporated directly into end-to-end robotic control to boost generalization and enable emergent semantic reasoning. Our goal is to enable a single end-to-end trained model to both learn to map robot observations to actions and enjoy the benefits of large-scale pretraining on language and vision-language data from the web. To this end, we propose to co-fine-tune state-of-the-art vision-language models on both robotic trajectory data and Internet-scale vision-language tasks, such as visual question answering. In contrast to other approaches, we propose a simple, general recipe to achieve this goal: in order to fit both natural language responses and robotic actions into the same format, we express the actions as text tokens and incorporate them directly into the training set of the model in the same way as natural language tokens. We refer to such category of models as vision-language-action models (VLA) and instantiate an example of such a model, which we call RT-2. Our extensive evaluation (6k evaluation trials) shows that our approach leads to performant robotic policies and enables RT-2 to obtain a range of emergent capabilities from Internet-scale training. This includes significantly improved generalization to novel objects, the ability to interpret commands not present in the robot training data (such as placing an object onto a particular number or icon), and the ability to perform rudimentary reasoning in response to user commands (such as picking up the smallest or largest object, or the one closest to another object). We further show that incorporating chain of thought reasoning allows RT-2 to perform multi-stage semantic reasoning, for example figuring out which object to pick up for use as an improvised hammer (a rock), or which type of drink is best suited for someone who is tired (an energy drink).

### 论文摘要（中文翻译）

> 我们研究如何将在互联网规模数据上训练的视觉语言模型直接纳入端到端机器人控制中，以促进泛化并实现紧急语义推理。我们的目标是使单个端到端训练模型能够学习将机器人观察映射到动作，并享受对来自网络的语言和视觉语言数据进行大规模预训练的好处。为此，我们建议在机器人轨迹数据和互联网规模的视觉语言任务（例如视觉问答）上共同微调最先进的视觉语言模型。与其他方法相比，我们提出了一个简单、通用的方法来实现这一目标：为了使自然语言响应和机器人动作符合相同的格式，我们将动作表示为文本标记，并以与自然语言标记相同的方式将它们直接合并到模型的训练集中。我们将此类模型称为视觉-语言-动作模型（VLA），并实例化此类模型的一个示例，我们将其称为 RT-2。我们广泛的评估（6000 次评估试验）表明，我们的方法可以产生高性能的机器人策略，并使 RT-2 能够从互联网规模的训练中获得一系列新兴能力。这包括显着改进对新物体的泛化能力、解释机器人训练数据中不存在的命令的能力（例如将物体放置到特定数字或图标上）以及响应用户命令执行基本推理的能力（例如拾取最小或最大的物体，或最接近另一个物体的物体）。我们进一步表明，结合思维推理链允许 RT-2 执行多阶段语义推理，例如找出要拿起哪个物体用作临时锤子（一块石头），或者哪种类型的饮料最适合疲劳的人（能量饮料）。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — In contrast to other approaches, we propose a simple, general recipe to achieve this goal: in order to fit both natural language responses and robotic actions into the same format, we express the actions as text tokens and incorporate them directly into the training set of the model in the same way as natural language tokens.
>
> **中文** — 与其他方法相比，我们提出了一个简单、通用的方法来实现这一目标：为了使自然语言响应和机器人动作符合相同的格式，我们将动作表示为文本标记，并以与自然语言标记相同的方式将它们直接合并到模型的训练集中。

> **English** — This includes significantly improved generalization to novel objects, the ability to interpret commands not present in the robot training data (such as placing an object onto a particular number or icon), and the ability to perform rudimentary reasoning in response to user commands (such as picking up the smallest or largest object, or the one closest to another object).
>
> **中文** — 这包括显着改进对新物体的泛化能力、解释机器人训练数据中不存在的命令的能力（例如将物体放置到特定数字或图标上）以及响应用户命令执行基本推理的能力（例如拾取最小或最大的物体，或最接近另一个物体的物体）。

> **English** — We further show that incorporating chain of thought reasoning allows RT-2 to perform multi-stage semantic reasoning, for example figuring out which object to pick up for use as an improvised hammer (a rock), or which type of drink is best suited for someone who is tired (an energy drink).
>
> **中文** — 我们进一步表明，结合思维推理链允许 RT-2 执行多阶段语义推理，例如找出要拿起哪个物体用作临时锤子（一块石头），或者哪种类型的饮料最适合疲劳的人（能量饮料）。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：首次明确提出 VLA 类别，把机器人动作表示成文本 token。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `milestone`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

机器人数据规模远小于网络数据，动作空间又依赖硬件；跨形态迁移、闭环安全、时延与失败恢复仍是主要边界。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`rt1`、`palme`。
- 后续工作：`openvla`、`pi0`、`geminirobotics`、`groot`、`helix`、`rth`、`cogact`、`fast`。
- 分类：`milestone`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：记录机器人本体、相机标定、控制频率、动作表示、动作块长度和数据混合比例；离线指标不能替代真实闭环成功率。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2307.15818)
- 官方代码：未确认。
