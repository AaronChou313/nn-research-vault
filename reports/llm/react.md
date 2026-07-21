# ReAct: Synergizing Reasoning and Acting in Language Models

> `react` · 2023 · `llm` · `milestone`

## 标题对照

- **English** — ReAct: Synergizing Reasoning and Acting in Language Models
- **中文** — ReAct：在语言模型中协同推理和行动

## 一句话定位

交错生成推理轨迹与环境动作，使语言模型能查询外部信息、更新状态并形成可检查的智能体循环。

## 研究背景与问题

该工作位于语言模型路线，核心变量通常是预训练目标、模型/数据规模、适配方式、对齐或测试时推理。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Shunyu Yao、Jeffrey Zhao、Dian Yu、Nan Du、Izhak Shafran、Karthik Narasimhan、Yuan Cao。

## 核心方法

从技术脉络看，核心设计可以概括为：交错生成推理轨迹与环境动作，使语言模型能查询外部信息、更新状态并形成可检查的智能体循环。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — chain-of-thought prompting) and acting (e.g.
>
> **中文** — 思维链提示）和行动（例如

> **English** — action plan generation) have primarily been studied as separate topics.
>
> **中文** — 行动计划生成）主要作为单独的主题进行研究。

### 论文摘要（英文原文）

> While large language models (LLMs) have demonstrated impressive capabilities across tasks in language understanding and interactive decision making, their abilities for reasoning (e.g. chain-of-thought prompting) and acting (e.g. action plan generation) have primarily been studied as separate topics. In this paper, we explore the use of LLMs to generate both reasoning traces and task-specific actions in an interleaved manner, allowing for greater synergy between the two: reasoning traces help the model induce, track, and update action plans as well as handle exceptions, while actions allow it to interface with external sources, such as knowledge bases or environments, to gather additional information. We apply our approach, named ReAct, to a diverse set of language and decision making tasks and demonstrate its effectiveness over state-of-the-art baselines, as well as improved human interpretability and trustworthiness over methods without reasoning or acting components. Concretely, on question answering (HotpotQA) and fact verification (Fever), ReAct overcomes issues of hallucination and error propagation prevalent in chain-of-thought reasoning by interacting with a simple Wikipedia API, and generates human-like task-solving trajectories that are more interpretable than baselines without reasoning traces. On two interactive decision making benchmarks (ALFWorld and WebShop), ReAct outperforms imitation and reinforcement learning methods by an absolute success rate of 34% and 10% respectively, while being prompted with only one or two in-context examples. Project site with code: https://react-lm.github.io

### 论文摘要（中文翻译）

> 虽然大型语言模型（LLM）在语言理解和交互式决策制定等任务中表现出了令人印象深刻的能力，但它们的推理（例如思维链提示）和行动（例如行动计划生成）能力主要作为单独的主题进行研究。在本文中，我们探索使用 LLM 以交错的方式生成推理轨迹和特定于任务的操作，从而实现两者之间更大的协同作用：推理轨迹帮助模型诱导、跟踪和更新操作计划以及处理异常，而操作允许模型与外部源（例如知识库或环境）交互，以收集更多信息。我们将名为 ReAct 的方法应用于多种语言和决策任务，并证明其在最先进的基线上的有效性，以及比没有推理或行动组件的方法提高的人类可解释性和可信度。具体来说，在问答（HotpotQA）和事实验证（Fever）方面，ReAct 通过与简单的维基百科 API 交互，克服了思维链推理中普遍存在的幻觉和错误传播问题，并生成比没有推理痕迹的基线更容易解释的类人任务解决轨迹。在两个交互式决策基准（ALFWorld 和 WebShop）上，ReAct 的表现优于模仿和强化学习方法，绝对成功率分别为 34% 和 10%，同时仅用一两个上下文示例进行提示。项目站点及代码：https://react-lm.github.io

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — We apply our approach, named ReAct, to a diverse set of language and decision making tasks and demonstrate its effectiveness over state-of-the-art baselines, as well as improved human interpretability and trustworthiness over methods without reasoning or acting components.
>
> **中文** — 我们将名为 ReAct 的方法应用于多种语言和决策任务，并证明其在最先进的基线上的有效性，以及比没有推理或行动组件的方法提高的人类可解释性和可信度。

> **English** — On two interactive decision making benchmarks (ALFWorld and WebShop), ReAct outperforms imitation and reinforcement learning methods by an absolute success rate of 34% and 10% respectively, while being prompted with only one or two in-context examples.
>
> **中文** — 在两个交互式决策基准（ALFWorld 和 WebShop）上，ReAct 的表现优于模仿和强化学习方法，绝对成功率分别为 34% 和 10%，同时仅用一两个上下文示例进行提示。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：交错生成推理轨迹与环境动作，使语言模型能查询外部信息、更新状态并形成可检查的智能体循环。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `milestone`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

预训练数据、算力和后训练细节往往难以完全复现；基准增益也不能自动推出事实可靠性、安全性或真实任务泛化。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`cot`、`rag`。
- 后续工作：`toolformer`。
- 分类：`milestone`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/ysymyth/ReAct)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：记录 tokenizer、语料版本、有效 token 数、上下文长度和后训练阶段；基础模型、指令模型与解码策略必须分开比较。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2210.03629)
- [官方代码仓库](https://github.com/ysymyth/ReAct)
