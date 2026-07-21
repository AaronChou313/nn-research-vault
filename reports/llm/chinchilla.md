# Training Compute-Optimal Large Language Models

> `chinchilla` · 2022 · `llm` · `milestone`

## 标题对照

- **English** — Training Compute-Optimal Large Language Models
- **中文** — 训练计算最优的大型语言模型

## 一句话定位

指出参数量与训练 token 应近似同比扩展，改变训练配方。

## 研究背景与问题

该工作位于语言模型路线，核心变量通常是预训练目标、模型/数据规模、适配方式、对齐或测试时推理。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Jordan Hoffmann、Sebastian Borgeaud、Arthur Mensch、Elena Buchatskaya、Trevor Cai、Eliza Rutherford、Diego de Las Casas、Lisa Anne Hendricks、Johannes Welbl、Aidan Clark、Tom Hennigan、Eric Noland 等。

## 核心方法

从技术脉络看，核心设计可以概括为：指出参数量与训练 token 应近似同比扩展，改变训练配方。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — We find that current large language models are significantly undertrained, a consequence of the recent focus on scaling language models whilst keeping the amount of training data constant.
>
> **中文** — 我们发现，当前的大型语言模型训练明显不足，这是最近关注扩展语言模型同时保持训练数据量恒定的结果。

> **English** — By training over 400 language models ranging from 70 million to over 16 billion parameters on 5 to 500 billion tokens, we find that for compute-optimal training, the model size and the number of training tokens should be scaled equally: for every doubling of model size the number of training tokens should also be doubled.
>
> **中文** — 通过在 5 到 5000 亿个 token 上训练 400 多个语言模型，参数范围从 7000 万到超过 160 亿个参数，我们发现，对于计算最优的训练，模型大小和训练 token 的数量应该同等缩放：模型大小每增加一倍，训练 token 的数量也应该增加一倍。

### 论文摘要（英文原文）

> We investigate the optimal model size and number of tokens for training a transformer language model under a given compute budget. We find that current large language models are significantly undertrained, a consequence of the recent focus on scaling language models whilst keeping the amount of training data constant. By training over 400 language models ranging from 70 million to over 16 billion parameters on 5 to 500 billion tokens, we find that for compute-optimal training, the model size and the number of training tokens should be scaled equally: for every doubling of model size the number of training tokens should also be doubled. We test this hypothesis by training a predicted compute-optimal model, Chinchilla, that uses the same compute budget as Gopher but with 70B parameters and 4$\times$ more more data. Chinchilla uniformly and significantly outperforms Gopher (280B), GPT-3 (175B), Jurassic-1 (178B), and Megatron-Turing NLG (530B) on a large range of downstream evaluation tasks. This also means that Chinchilla uses substantially less compute for fine-tuning and inference, greatly facilitating downstream usage. As a highlight, Chinchilla reaches a state-of-the-art average accuracy of 67.5% on the MMLU benchmark, greater than a 7% improvement over Gopher.

### 论文摘要（中文翻译）

> 我们研究了在给定计算预算下训练 Transformer 语言模型的最佳模型大小和标记数量。我们发现，当前的大型语言模型训练明显不足，这是最近关注扩展语言模型同时保持训练数据量恒定的结果。通过在 5 到 5000 亿个 token 上训练 400 多个语言模型，参数范围从 7000 万到超过 160 亿个参数，我们发现，对于计算最优的训练，模型大小和训练 token 的数量应该同等缩放：模型大小每增加一倍，训练 token 的数量也应该增加一倍。我们通过训练一个预测的计算最优模型 Chinchilla 来测试这个假设，该模型使用与 Gopher 相同的计算预算，但具有 70B 个参数和 4 倍的数据。 Chinchilla 在大量下游评估任务上均显着优于 Gopher (280B)、GPT-3 (175B)、Jurassic-1 (178B) 和 Megatron-Turing NLG (530B)。这也意味着 Chinchilla 使用更少的计算来进行微调和推理，极大地方便了下游使用。值得一提的是，Chinchilla 在 MMLU 基准测试中达到了最先进的平均准确率 67.5%，比 Gopher 提高了 7% 以上。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Chinchilla uniformly and significantly outperforms Gopher (280B), GPT-3 (175B), Jurassic-1 (178B), and Megatron-Turing NLG (530B) on a large range of downstream evaluation tasks.
>
> **中文** — Chinchilla 在大量下游评估任务上均显着优于 Gopher (280B)、GPT-3 (175B)、Jurassic-1 (178B) 和 Megatron-Turing NLG (530B)。

> **English** — As a highlight, Chinchilla reaches a state-of-the-art average accuracy of 67.5% on the MMLU benchmark, greater than a 7% improvement over Gopher.
>
> **中文** — 值得一提的是，Chinchilla 在 MMLU 基准测试中达到了最先进的平均准确率 67.5%，比 Gopher 提高了 7% 以上。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：指出参数量与训练 token 应近似同比扩展，改变训练配方。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `milestone`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

预训练数据、算力和后训练细节往往难以完全复现；基准增益也不能自动推出事实可靠性、安全性或真实任务泛化。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`scaling`。
- 后续工作：`llama`、`deepseekv3`。
- 分类：`milestone`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：记录 tokenizer、语料版本、有效 token 数、上下文长度和后训练阶段；基础模型、指令模型与解码策略必须分开比较。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2203.15556)
- 官方代码：未确认。
