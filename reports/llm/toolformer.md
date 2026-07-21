# Toolformer: Language Models Can Teach Themselves to Use Tools

> `toolformer` · 2023 · `llm` · `major`

## 标题对照

- **English** — Toolformer: Language Models Can Teach Themselves to Use Tools
- **中文** — Toolformer：语言模型可以自学使用工具

## 一句话定位

让模型自行生成并筛选 API 调用示例，把工具使用转化为自监督语言建模数据。

## 研究背景与问题

该工作位于语言模型路线，核心变量通常是预训练目标、模型/数据规模、适配方式、对齐或测试时推理。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Timo Schick、Jane Dwivedi-Yu、Roberto Dessì、Roberta Raileanu、Maria Lomeli、Luke Zettlemoyer、Nicola Cancedda、Thomas Scialom。

## 核心方法

从技术脉络看，核心设计可以概括为：让模型自行生成并筛选 API 调用示例，把工具使用转化为自监督语言建模数据。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — We introduce Toolformer, a model trained to decide which APIs to call, when to call them, what arguments to pass, and how to best incorporate the results into future token prediction.
>
> **中文** — 我们引入了 Toolformer，这是一个经过训练的模型，用于决定调用哪些 API、何时调用它们、传递哪些参数以及如何最好地将结果合并到未来的令牌预测中。

### 论文摘要（英文原文）

> Language models (LMs) exhibit remarkable abilities to solve new tasks from just a few examples or textual instructions, especially at scale. They also, paradoxically, struggle with basic functionality, such as arithmetic or factual lookup, where much simpler and smaller models excel. In this paper, we show that LMs can teach themselves to use external tools via simple APIs and achieve the best of both worlds. We introduce Toolformer, a model trained to decide which APIs to call, when to call them, what arguments to pass, and how to best incorporate the results into future token prediction. This is done in a self-supervised way, requiring nothing more than a handful of demonstrations for each API. We incorporate a range of tools, including a calculator, a Q\&A system, two different search engines, a translation system, and a calendar. Toolformer achieves substantially improved zero-shot performance across a variety of downstream tasks, often competitive with much larger models, without sacrificing its core language modeling abilities.

### 论文摘要（中文翻译）

> 语言模型 (LM) 表现出非凡的能力，可以仅通过几个示例或文本指令来解决新任务，尤其是大规模任务。矛盾的是，它们还难以实现基本功能，例如算术或事实查找，而更简单和更小的模型在这些功能上表现出色。在本文中，我们展示了 LM 可以通过简单的 API 自学使用外部工具，并实现两全其美。我们引入了 Toolformer，这是一个经过训练的模型，用于决定调用哪些 API、何时调用它们、传递哪些参数以及如何最好地将结果合并到未来的令牌预测中。这是通过自我监督的方式完成的，只需要为每个 API 进行少量演示即可。我们整合了一系列工具，包括计算器、问答系统、两个不同的搜索引擎、翻译系统和日历。 Toolformer 在各种下游任务中显着提高了零样本性能，通常可以与更大的模型竞争，而无需牺牲其核心语言建模能力。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — In this paper, we show that LMs can teach themselves to use external tools via simple APIs and achieve the best of both worlds.
>
> **中文** — 在本文中，我们展示了 LM 可以通过简单的 API 自学使用外部工具，并实现两全其美。

> **English** — Toolformer achieves substantially improved zero-shot performance across a variety of downstream tasks, often competitive with much larger models, without sacrificing its core language modeling abilities.
>
> **中文** — Toolformer 在各种下游任务中显着提高了零样本性能，通常可以与更大的模型竞争，而无需牺牲其核心语言建模能力。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：让模型自行生成并筛选 API 调用示例，把工具使用转化为自监督语言建模数据。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

预训练数据、算力和后训练细节往往难以完全复现；基准增益也不能自动推出事实可靠性、安全性或真实任务泛化。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`gpt3`、`react`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：记录 tokenizer、语料版本、有效 token 数、上下文长度和后训练阶段；基础模型、指令模型与解码策略必须分开比较。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2302.04761)
- 官方代码：未确认。
