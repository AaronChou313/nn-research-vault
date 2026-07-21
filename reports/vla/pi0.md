# π₀: A Vision-Language-Action Flow Model for General Robot Control

> `pi0` · 2024 · `vla` · `major`

## 标题对照

- **English** — π₀: A Vision-Language-Action Flow Model for General Robot Control
- **中文** — π₀：通用机器人控制的视觉-语言-动作流模型

## 一句话定位

用流匹配生成连续高频动作块，连接语义知识与灵巧控制。

## 研究背景与问题

该工作位于视觉语言动作路线，难点是把互联网语义知识落到具身状态和连续、实时、可执行的控制信号。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Kevin Black、Noah Brown、Danny Driess、Adnan Esmail、Michael Equi、Chelsea Finn、Niccolo Fusai、Lachy Groom、Karol Hausman、Brian Ichter、Szymon Jakubczak、Tim Jones 等。

## 核心方法

从技术脉络看，核心设计可以概括为：用流匹配生成连续高频动作块，连接语义知识与灵巧控制。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — We propose a novel flow matching architecture built on top of a pre-trained vision-language model (VLM) to inherit Internet-scale semantic knowledge.
>
> **中文** — 我们提出了一种基于预训练视觉语言模型（VLM）的新型流匹配架构，以继承互联网规模的语义知识。

> **English** — We evaluate our model in terms of its ability to perform tasks in zero shot after pre-training, follow language instructions from people and from a high-level VLM policy, and its ability to acquire new skills via fine-tuning.
>
> **中文** — 我们根据预训练后零样本执行任务的能力、遵循人们和高级 VLM 策略的语言指令以及通过微调获取新技能的能力来评估我们的模型。

### 论文摘要（英文原文）

> Robot learning holds tremendous promise to unlock the full potential of flexible, general, and dexterous robot systems, as well as to address some of the deepest questions in artificial intelligence. However, bringing robot learning to the level of generality required for effective real-world systems faces major obstacles in terms of data, generalization, and robustness. In this paper, we discuss how generalist robot policies (i.e., robot foundation models) can address these challenges, and how we can design effective generalist robot policies for complex and highly dexterous tasks. We propose a novel flow matching architecture built on top of a pre-trained vision-language model (VLM) to inherit Internet-scale semantic knowledge. We then discuss how this model can be trained on a large and diverse dataset from multiple dexterous robot platforms, including single-arm robots, dual-arm robots, and mobile manipulators. We evaluate our model in terms of its ability to perform tasks in zero shot after pre-training, follow language instructions from people and from a high-level VLM policy, and its ability to acquire new skills via fine-tuning. Our results cover a wide variety of tasks, such as laundry folding, table cleaning, and assembling boxes.

### 论文摘要（中文翻译）

> 机器人学习有望释放灵活、通用和灵巧的机器人系统的全部潜力，并解决人工智能中一些最深层次的问题。然而，将机器人学习提升到有效的现实世界系统所需的通用性水平在数据、通用性和鲁棒性方面面临着重大障碍。在本文中，我们讨论通用机器人策略（即机器人基础模型）如何应对这些挑战，以及如何为复杂和高度灵巧的任务设计有效的通用机器人策略。我们提出了一种基于预训练视觉语言模型（VLM）的新型流匹配架构，以继承互联网规模的语义知识。然后，我们讨论如何在来自多个灵巧机器人平台（包括单臂机器人、双臂机器人和移动机械手）的大型且多样化的数据集上训练该模型。我们根据预训练后零样本执行任务的能力、遵循人们和高级 VLM 策略的语言指令以及通过微调获取新技能的能力来评估我们的模型。我们的结果涵盖了各种各样的任务，例如衣物折叠、桌子清洁和组装盒子。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — We evaluate our model in terms of its ability to perform tasks in zero shot after pre-training, follow language instructions from people and from a high-level VLM policy, and its ability to acquire new skills via fine-tuning.
>
> **中文** — 我们根据预训练后零样本执行任务的能力、遵循人们和高级 VLM 策略的语言指令以及通过微调获取新技能的能力来评估我们的模型。

> **English** — Our results cover a wide variety of tasks, such as laundry folding, table cleaning, and assembling boxes.
>
> **中文** — 我们的结果涵盖了各种各样的任务，例如衣物折叠、桌子清洁和组装盒子。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：用流匹配生成连续高频动作块，连接语义知识与灵巧控制。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

机器人数据规模远小于网络数据，动作空间又依赖硬件；跨形态迁移、闭环安全、时延与失败恢复仍是主要边界。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`rt2`。
- 后续工作：`pi05`、`fast`。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/Physical-Intelligence/openpi)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：记录机器人本体、相机标定、控制频率、动作表示、动作块长度和数据混合比例；离线指标不能替代真实闭环成功率。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2410.24164)
- [官方代码仓库](https://github.com/Physical-Intelligence/openpi)
