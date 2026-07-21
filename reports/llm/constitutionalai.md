# Constitutional AI: Harmlessness from AI Feedback

> `constitutionalai` · 2023 · `llm` · `major`

## 标题对照

- **English** — Constitutional AI: Harmlessness from AI Feedback
- **中文** — 宪法人工智能：人工智能反馈的无害性

## 一句话定位

用显式原则指导模型自我批评、修订和 AI 偏好反馈，减少无害性训练对逐条人工标签的依赖。

## 研究背景与问题

该工作位于语言模型路线，核心变量通常是预训练目标、模型/数据规模、适配方式、对齐或测试时推理。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Yuntao Bai、Saurav Kadavath、Sandipan Kundu、Amanda Askell、Jackson Kernion、Andy Jones、Anna Chen、Anna Goldie、Azalia Mirhoseini、Cameron McKinnon、Carol Chen、Catherine Olsson 等。

## 核心方法

从技术脉络看，核心设计可以概括为：用显式原则指导模型自我批评、修订和 AI 偏好反馈，减少无害性训练对逐条人工标签的依赖。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — We experiment with methods for training a harmless AI assistant through self-improvement, without any human labels identifying harmful outputs.
>
> **中文** — 我们尝试通过自我改进来训练无害的人工智能助手，而无需任何识别有害输出的人类标签。

> **English** — The only human oversight is provided through a list of rules or principles, and so we refer to the method as 'Constitutional AI'.
>
> **中文** — 唯一的人类监督是通过一系列规则或原则提供的，因此我们将该方法称为“宪法人工智能”。

### 论文摘要（英文原文）

> As AI systems become more capable, we would like to enlist their help to supervise other AIs. We experiment with methods for training a harmless AI assistant through self-improvement, without any human labels identifying harmful outputs. The only human oversight is provided through a list of rules or principles, and so we refer to the method as 'Constitutional AI'. The process involves both a supervised learning and a reinforcement learning phase. In the supervised phase we sample from an initial model, then generate self-critiques and revisions, and then finetune the original model on revised responses. In the RL phase, we sample from the finetuned model, use a model to evaluate which of the two samples is better, and then train a preference model from this dataset of AI preferences. We then train with RL using the preference model as the reward signal, i.e. we use 'RL from AI Feedback' (RLAIF). As a result we are able to train a harmless but non-evasive AI assistant that engages with harmful queries by explaining its objections to them. Both the SL and RL methods can leverage chain-of-thought style reasoning to improve the human-judged performance and transparency of AI decision making. These methods make it possible to control AI behavior more precisely and with far fewer human labels.

### 论文摘要（中文翻译）

> 随着人工智能系统变得更加强大，我们希望获得它们的帮助来监督其他人工智能。我们尝试通过自我改进来训练无害的人工智能助手，而无需任何识别有害输出的人类标签。唯一的人类监督是通过一系列规则或原则提供的，因此我们将该方法称为“宪法人工智能”。该过程涉及监督学习和强化学习阶段。在监督阶段，我们从初始模型中进行采样，然后进行自我批评和修订，然后根据修订后的响应对原始模型进行微调。在 RL 阶段，我们从微调模型中进行采样，使用模型来评估两个样本中哪一个更好，然后从这个 AI 偏好数据集中训练偏好模型。然后，我们使用偏好模型作为奖励信号来进行 RL 训练，即我们使用“来自 AI 反馈的 RL”(RLAIF)。因此，我们能够训练一个无害但非回避的人工智能助手，通过向有害查询解释其反对意见来处理有害查询。 SL 和 RL 方法都可以利用思维链式推理来提高人工智能决策的人类判断性能和透明度。这些方法使得更精确地控制人工智能行为成为可能，并且使用更少的人类标签。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — We experiment with methods for training a harmless AI assistant through self-improvement, without any human labels identifying harmful outputs.
>
> **中文** — 我们尝试通过自我改进来训练无害的人工智能助手，而无需任何识别有害输出的人类标签。

> **English** — Both the SL and RL methods can leverage chain-of-thought style reasoning to improve the human-judged performance and transparency of AI decision making.
>
> **中文** — SL 和 RL 方法都可以利用思维链式推理来提高人工智能决策的人类判断性能和透明度。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：用显式原则指导模型自我批评、修订和 AI 偏好反馈，减少无害性训练对逐条人工标签的依赖。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

预训练数据、算力和后训练细节往往难以完全复现；基准增益也不能自动推出事实可靠性、安全性或真实任务泛化。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`instructgpt`、`humanprefs`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：记录 tokenizer、语料版本、有效 token 数、上下文长度和后训练阶段；基础模型、指令模型与解码策略必须分开比较。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2212.08073)
- 官方代码：未确认。
