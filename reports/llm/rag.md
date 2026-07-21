# Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks

> `rag` · 2020 · `llm` · `major`

## 标题对照

- **English** — Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks
- **中文** — 知识密集型 NLP 任务的检索增强生成

## 一句话定位

把外部知识检索与生成结合，形成可更新知识路线。

## 研究背景与问题

该工作位于语言模型路线，核心变量通常是预训练目标、模型/数据规模、适配方式、对齐或测试时推理。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Patrick Lewis、Ethan Perez、Aleksandra Piktus、Fabio Petroni、Vladimir Karpukhin、Naman Goyal、Heinrich Küttler、Mike Lewis、Wen-tau Yih、Tim Rocktäschel、Sebastian Riedel、Douwe Kiela。

## 核心方法

从技术脉络看，核心设计可以概括为：把外部知识检索与生成结合，形成可更新知识路线。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — We introduce RAG models where the parametric memory is a pre-trained seq2seq model and the non-parametric memory is a dense vector index of Wikipedia, accessed with a pre-trained neural retriever.
>
> **中文** — 我们引入 RAG 模型，其中参数存储器是预训练的 seq2seq 模型，非参数存储器是维基百科的密集向量索引，可通过预训练的神经检索器访问。

> **English** — We fine-tune and evaluate our models on a wide range of knowledge-intensive NLP tasks and set the state-of-the-art on three open domain QA tasks, outperforming parametric seq2seq models and task-specific retrieve-and-extract architectures.
>
> **中文** — 我们在广泛的知识密集型 NLP 任务上微调和评估我们的模型，并在三个开放域 QA 任务上设置最先进的技术，优于参数化 seq2seq 模型和特定于任务的检索和提取架构。

### 论文摘要（英文原文）

> Large pre-trained language models have been shown to store factual knowledge in their parameters, and achieve state-of-the-art results when fine-tuned on downstream NLP tasks. However, their ability to access and precisely manipulate knowledge is still limited, and hence on knowledge-intensive tasks, their performance lags behind task-specific architectures. Additionally, providing provenance for their decisions and updating their world knowledge remain open research problems. Pre-trained models with a differentiable access mechanism to explicit non-parametric memory can overcome this issue, but have so far been only investigated for extractive downstream tasks. We explore a general-purpose fine-tuning recipe for retrieval-augmented generation (RAG) -- models which combine pre-trained parametric and non-parametric memory for language generation. We introduce RAG models where the parametric memory is a pre-trained seq2seq model and the non-parametric memory is a dense vector index of Wikipedia, accessed with a pre-trained neural retriever. We compare two RAG formulations, one which conditions on the same retrieved passages across the whole generated sequence, the other can use different passages per token. We fine-tune and evaluate our models on a wide range of knowledge-intensive NLP tasks and set the state-of-the-art on three open domain QA tasks, outperforming parametric seq2seq models and task-specific retrieve-and-extract architectures. For language generation tasks, we find that RAG models generate more specific, diverse and factual language than a state-of-the-art parametric-only seq2seq baseline.

### 论文摘要（中文翻译）

> 大型预训练语言模型已被证明可以在其参数中存储事实知识，并在下游 NLP 任务上进行微调时实现最先进的结果。然而，它们访问和精确操作知识的能力仍然有限，因此在知识密集型任务上，它们的性能落后于特定于任务的架构。此外，为他们的决策提供依据并更新他们的世界知识仍然是悬而未决的研究问题。具有对显式非参数内存的可微访问机制的预训练模型可以克服这个问题，但迄今为止仅针对提取性下游任务进行了研究。我们探索了一种用于检索增强生成（RAG）的通用微调方法——结合了预先训练的参数和非参数记忆来生成语言的模型。我们引入 RAG 模型，其中参数存储器是预训练的 seq2seq 模型，非参数存储器是维基百科的密集向量索引，可通过预训练的神经检索器访问。我们比较了两种 RAG 公式，一种以整个生成序列中相同的检索段落为条件，另一种可以为每个标记使用不同的段落。我们在广泛的知识密集型 NLP 任务上微调和评估我们的模型，并在三个开放域 QA 任务上设置最先进的技术，优于参数化 seq2seq 模型和特定于任务的检索和提取架构。对于语言生成任务，我们发现 RAG 模型比最先进的纯参数 seq2seq 基线生成更具体、更多样化和更真实的语言。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Large pre-trained language models have been shown to store factual knowledge in their parameters, and achieve state-of-the-art results when fine-tuned on downstream NLP tasks.
>
> **中文** — 大型预训练语言模型已被证明可以在其参数中存储事实知识，并在下游 NLP 任务上进行微调时实现最先进的结果。

> **English** — We fine-tune and evaluate our models on a wide range of knowledge-intensive NLP tasks and set the state-of-the-art on three open domain QA tasks, outperforming parametric seq2seq models and task-specific retrieve-and-extract architectures.
>
> **中文** — 我们在广泛的知识密集型 NLP 任务上微调和评估我们的模型，并在三个开放域 QA 任务上设置最先进的技术，优于参数化 seq2seq 模型和特定于任务的检索和提取架构。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：把外部知识检索与生成结合，形成可更新知识路线。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

预训练数据、算力和后训练细节往往难以完全复现；基准增益也不能自动推出事实可靠性、安全性或真实任务泛化。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`bert`、`gpt3`。
- 后续工作：`react`。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：记录 tokenizer、语料版本、有效 token 数、上下文长度和后训练阶段；基础模型、指令模型与解码策略必须分开比较。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2005.11401)
- 官方代码：未确认。
