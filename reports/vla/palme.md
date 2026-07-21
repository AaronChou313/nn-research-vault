# PaLM-E: An Embodied Multimodal Language Model

> `palme` · 2023 · `vla` · `major`

## 标题对照

- **English** — PaLM-E: An Embodied Multimodal Language Model
- **中文** — PaLM-E：一种具体的多模态语言模型

## 一句话定位

把连续传感器嵌入注入 LLM，连接具身规划与多模态理解。

## 研究背景与问题

该工作位于视觉语言动作路线，难点是把互联网语义知识落到具身状态和连续、实时、可执行的控制信号。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Danny Driess、Fei Xia、Mehdi S. M. Sajjadi、Corey Lynch、Aakanksha Chowdhery、Brian Ichter、Ayzaan Wahid、Jonathan Tompson、Quan Vuong、Tianhe Yu、Wenlong Huang、Yevgen Chebotar 等。

## 核心方法

从技术脉络看，核心设计可以概括为：把连续传感器嵌入注入 LLM，连接具身规划与多模态理解。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — We propose embodied language models to directly incorporate real-world continuous sensor modalities into language models and thereby establish the link between words and percepts.
>
> **中文** — 我们提出体现语言模型，将现实世界的连续传感器模态直接纳入语言模型中，从而建立单词和感知之间的联系。

> **English** — We train these encodings end-to-end, in conjunction with a pre-trained large language model, for multiple embodied tasks including sequential robotic manipulation planning, visual question answering, and captioning.
>
> **中文** — 我们结合预先训练的大型语言模型对这些编码进行端到端训练，以执行多种具体任务，包括顺序机器人操作规划、视觉问答和字幕。

### 论文摘要（英文原文）

> Large language models excel at a wide range of complex tasks. However, enabling general inference in the real world, e.g., for robotics problems, raises the challenge of grounding. We propose embodied language models to directly incorporate real-world continuous sensor modalities into language models and thereby establish the link between words and percepts. Input to our embodied language model are multi-modal sentences that interleave visual, continuous state estimation, and textual input encodings. We train these encodings end-to-end, in conjunction with a pre-trained large language model, for multiple embodied tasks including sequential robotic manipulation planning, visual question answering, and captioning. Our evaluations show that PaLM-E, a single large embodied multimodal model, can address a variety of embodied reasoning tasks, from a variety of observation modalities, on multiple embodiments, and further, exhibits positive transfer: the model benefits from diverse joint training across internet-scale language, vision, and visual-language domains. Our largest model, PaLM-E-562B with 562B parameters, in addition to being trained on robotics tasks, is a visual-language generalist with state-of-the-art performance on OK-VQA, and retains generalist language capabilities with increasing scale.

### 论文摘要（中文翻译）

> 大型语言模型擅长处理各种复杂的任务。然而，在现实世界中实现一般推理（例如机器人问题）会带来基础的挑战。我们提出体现语言模型，将现实世界的连续传感器模态直接纳入语言模型中，从而建立单词和感知之间的联系。我们的具体语言模型的输入是多模态句子，它们交织视觉、连续状态估计和文本输入编码。我们结合预先训练的大型语言模型对这些编码进行端到端训练，以执行多种具体任务，包括顺序机器人操作规划、视觉问答和字幕。我们的评估表明，PaLM-E，一个单一的大型具身多模态模型，可以在多个实施例上从各种观察模式解决各种具身推理任务，并且进一步表现出正迁移：该模型受益于跨互联网规模语言、视觉和视觉语言领域的多样化联合训练。我们最大的模型 PaLM-E-562B 具有 562B 参数，除了接受过机器人任务训练之外，还是一个视觉语言通才，在 OK-VQA 上具有最先进的性能，并且随着规模的增加保留了通才语言能力。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Our evaluations show that PaLM-E, a single large embodied multimodal model, can address a variety of embodied reasoning tasks, from a variety of observation modalities, on multiple embodiments, and further, exhibits positive transfer: the model benefits from diverse joint training across internet-scale language, vision, and visual-language domains.
>
> **中文** — 我们的评估表明，PaLM-E，一个单一的大型具身多模态模型，可以在多个实施例上从各种观察模式解决各种具身推理任务，并且进一步表现出正迁移：该模型受益于跨互联网规模语言、视觉和视觉语言领域的多样化联合训练。

> **English** — Our largest model, PaLM-E-562B with 562B parameters, in addition to being trained on robotics tasks, is a visual-language generalist with state-of-the-art performance on OK-VQA, and retains generalist language capabilities with increasing scale.
>
> **中文** — 我们最大的模型 PaLM-E-562B 具有 562B 参数，除了接受过机器人任务训练之外，还是一个视觉语言通才，在 OK-VQA 上具有最先进的性能，并且随着规模的增加保留了通才语言能力。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：把连续传感器嵌入注入 LLM，连接具身规划与多模态理解。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

机器人数据规模远小于网络数据，动作空间又依赖硬件；跨形态迁移、闭环安全、时延与失败恢复仍是主要边界。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`gpt3`、`vit`。
- 后续工作：`rt2`。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：记录机器人本体、相机标定、控制频率、动作表示、动作块长度和数据混合比例；离线指标不能替代真实闭环成功率。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2303.03378)
- 官方代码：未确认。
