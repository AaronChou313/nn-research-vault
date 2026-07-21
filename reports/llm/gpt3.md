# Language Models are Few-Shot Learners

> `gpt3` · 2020 · `llm` · `milestone`

## 标题对照

- **English** — Language Models are Few-Shot Learners
- **中文** — 语言模型是小样本学习者

## 一句话定位

1750 亿参数展示上下文少样本学习，模型转向通用接口。

## 研究背景与问题

该工作位于语言模型路线，核心变量通常是预训练目标、模型/数据规模、适配方式、对齐或测试时推理。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Tom B. Brown、Benjamin Mann、Nick Ryder、Melanie Subbiah、Jared Kaplan、Prafulla Dhariwal、Arvind Neelakantan、Pranav Shyam、Girish Sastry、Amanda Askell、Sandhini Agarwal、Ariel Herbert-Voss 等。

## 核心方法

从技术脉络看，核心设计可以概括为：1750 亿参数展示上下文少样本学习，模型转向通用接口。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — Specifically, we train GPT-3, an autoregressive language model with 175 billion parameters, 10x more than any previous non-sparse language model, and test its performance in the few-shot setting.
>
> **中文** — 具体来说，我们训练了 GPT-3，这是一种具有 1750 亿个参数的自回归语言模型，比任何以前的非稀疏语言模型多 10 倍，并在少数样本设置中测试其性能。

### 论文摘要（英文原文）

> Recent work has demonstrated substantial gains on many NLP tasks and benchmarks by pre-training on a large corpus of text followed by fine-tuning on a specific task. While typically task-agnostic in architecture, this method still requires task-specific fine-tuning datasets of thousands or tens of thousands of examples. By contrast, humans can generally perform a new language task from only a few examples or from simple instructions - something which current NLP systems still largely struggle to do. Here we show that scaling up language models greatly improves task-agnostic, few-shot performance, sometimes even reaching competitiveness with prior state-of-the-art fine-tuning approaches. Specifically, we train GPT-3, an autoregressive language model with 175 billion parameters, 10x more than any previous non-sparse language model, and test its performance in the few-shot setting. For all tasks, GPT-3 is applied without any gradient updates or fine-tuning, with tasks and few-shot demonstrations specified purely via text interaction with the model. GPT-3 achieves strong performance on many NLP datasets, including translation, question-answering, and cloze tasks, as well as several tasks that require on-the-fly reasoning or domain adaptation, such as unscrambling words, using a novel word in a sentence, or performing 3-digit arithmetic. At the same time, we also identify some datasets where GPT-3's few-shot learning still struggles, as well as some datasets where GPT-3 faces methodological issues related to training on large web corpora. Finally, we find that GPT-3 can generate samples of news articles which human evaluators have difficulty distinguishing from articles written by humans. We discuss broader societal impacts of this finding and of GPT-3 in general.

### 论文摘要（中文翻译）

> 最近的工作已经证明，通过对大量文本进行预训练，然后对特定任务进行微调，在许多 NLP 任务和基准测试中取得了巨大的成果。虽然在架构中通常与任务无关，但该方法仍然需要针对特定​​任务的数千或数万个示例的数据集进行微调。相比之下，人类通常只需几个例子或简单的指令就可以执行新的语言任务，而当前的 NLP 系统在很大程度上仍然难以做到这一点。在这里，我们表明，扩展语言模型极大地提高了与任务无关的、少量的性能，有时甚至达到了与先前最先进的微调方法的竞争力。具体来说，我们训练了 GPT-3，这是一种具有 1750 亿个参数的自回归语言模型，比任何以前的非稀疏语言模型多 10 倍，并在少数样本设置中测试其性能。对于所有任务，应用 GPT-3 时无需任何梯度更新或微调，任务和少量演示纯粹通过与模型的文本交互来指定。 GPT-3 在许多 NLP 数据集上实现了强大的性能，包括翻译、问答和完形填空任务，以及一些需要即时推理或领域适应的任务，例如解读单词、在句子中使用新词或执行 3 位算术。同时，我们还确定了一些 GPT-3 的少样本学习仍然存在问题的数据集，以及一些 GPT-3 面临与大型网络语料库训练相关的方法问题的数据集。最后，我们发现 GPT-3 可以生成人类评估者难以区分的新闻文章样本和人类撰写的文章。我们总体上讨论了这一发现和 GPT-3 的更广泛的社会影响。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Here we show that scaling up language models greatly improves task-agnostic, few-shot performance, sometimes even reaching competitiveness with prior state-of-the-art fine-tuning approaches.
>
> **中文** — 在这里，我们表明，扩展语言模型极大地提高了与任务无关的、少量的性能，有时甚至达到了与先前最先进的微调方法的竞争力。

> **English** — GPT-3 achieves strong performance on many NLP datasets, including translation, question-answering, and cloze tasks, as well as several tasks that require on-the-fly reasoning or domain adaptation, such as unscrambling words, using a novel word in a sentence, or performing 3-digit arithmetic.
>
> **中文** — GPT-3 在许多 NLP 数据集上实现了强大的性能，包括翻译、问答和完形填空任务，以及一些需要即时推理或领域适应的任务，例如解读单词、在句子中使用新词或执行 3 位算术。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：1750 亿参数展示上下文少样本学习，模型转向通用接口。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `milestone`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

预训练数据、算力和后训练细节往往难以完全复现；基准增益也不能自动推出事实可靠性、安全性或真实任务泛化。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`gpt1`、`transformer`。
- 后续工作：`scaling`、`rag`、`flan`、`cot`、`instructgpt`、`flamingo`、`saycan`、`palme`、`navgpt`、`lora`、`palm`、`toolformer`、`kosmos1`。
- 分类：`milestone`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：记录 tokenizer、语料版本、有效 token 数、上下文长度和后训练阶段；基础模型、指令模型与解码策略必须分开比较。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2005.14165)
- 官方代码：未确认。
