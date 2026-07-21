# Finetuned Language Models Are Zero-Shot Learners

> `flan` · 2021 · `llm` · `milestone`

## 标题对照

- **English** — Finetuned Language Models Are Zero-Shot Learners
- **中文** — 微调语言模型是零样本学习者

## 一句话定位

多任务指令微调显著改善零样本指令遵循。

## 研究背景与问题

该工作位于语言模型路线，核心变量通常是预训练目标、模型/数据规模、适配方式、对齐或测试时推理。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Jason Wei、Maarten Bosma、Vincent Y. Zhao、Kelvin Guu、Adams Wei Yu、Brian Lester、Nan Du、Andrew M. Dai、Quoc V. Le。

## 核心方法

从技术脉络看，核心设计可以概括为：多任务指令微调显著改善零样本指令遵循。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — We show that instruction tuning -- finetuning language models on a collection of tasks described via instructions -- substantially improves zero-shot performance on unseen tasks.
>
> **中文** — 我们表明，指令调优（对通过指令描述的任务集合微调语言模型）可以显着提高未见过的任务的零样本性能。

> **English** — We take a 137B parameter pretrained language model and instruction-tune it on over 60 NLP tasks verbalized via natural language instruction templates.
>
> **中文** — 我们采用 137B 参数预训练语言模型，并针对通过自然语言指令模板表达的 60 多个 NLP 任务对其进行指令调整。

### 论文摘要（英文原文）

> This paper explores a simple method for improving the zero-shot learning abilities of language models. We show that instruction tuning -- finetuning language models on a collection of tasks described via instructions -- substantially improves zero-shot performance on unseen tasks. We take a 137B parameter pretrained language model and instruction-tune it on over 60 NLP tasks verbalized via natural language instruction templates. We evaluate this instruction-tuned model, which we call FLAN, on unseen task types. FLAN substantially improves the performance of its unmodified counterpart and surpasses zero-shot 175B GPT-3 on 20 of 25 tasks that we evaluate. FLAN even outperforms few-shot GPT-3 by a large margin on ANLI, RTE, BoolQ, AI2-ARC, OpenbookQA, and StoryCloze. Ablation studies reveal that number of finetuning datasets, model scale, and natural language instructions are key to the success of instruction tuning.

### 论文摘要（中文翻译）

> 本文探索了一种提高语言模型零样本学习能力的简单方法。我们表明，指令调优（对通过指令描述的任务集合微调语言模型）可以显着提高未见过的任务的零样本性能。我们采用 137B 参数预训练语言模型，并针对通过自然语言指令模板表达的 60 多个 NLP 任务对其进行指令调整。我们在未见过的任务类型上评估这个指令调整模型（我们称之为 FLAN）。 FLAN 显着提高了其未修改对应项的性能，并在我们评估的 25 项任务中的 20 项上超越了零样本 175B GPT-3。 FLAN 甚至在 ANLI、RTE、BoolQ、AI2-ARC、OpenbookQA 和 StoryCloze 上大幅优于少样本 GPT-3。消融研究表明，微调数据集的数量、模型规模和自然语言指令是指令调优成功的关键。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — This paper explores a simple method for improving the zero-shot learning abilities of language models.
>
> **中文** — 本文探索了一种提高语言模型零样本学习能力的简单方法。

> **English** — We show that instruction tuning -- finetuning language models on a collection of tasks described via instructions -- substantially improves zero-shot performance on unseen tasks.
>
> **中文** — 我们表明，指令调优（对通过指令描述的任务集合微调语言模型）可以显着提高未见过的任务的零样本性能。

> **English** — FLAN substantially improves the performance of its unmodified counterpart and surpasses zero-shot 175B GPT-3 on 20 of 25 tasks that we evaluate.
>
> **中文** — FLAN 显着提高了其未修改对应项的性能，并在我们评估的 25 项任务中的 20 项上超越了零样本 175B GPT-3。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：多任务指令微调显著改善零样本指令遵循。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `milestone`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

预训练数据、算力和后训练细节往往难以完全复现；基准增益也不能自动推出事实可靠性、安全性或真实任务泛化。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`gpt3`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`milestone`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/google-research/FLAN)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：记录 tokenizer、语料版本、有效 token 数、上下文长度和后训练阶段；基础模型、指令模型与解码策略必须分开比较。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2109.01652)
- [官方代码仓库](https://github.com/google-research/FLAN)
