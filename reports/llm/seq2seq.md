# Sequence to Sequence Learning with Neural Networks

> `seq2seq` · 2014 · `llm` · `milestone`

## 标题对照

- **English** — Sequence to Sequence Learning with Neural Networks
- **中文** — 使用神经网络进行序列到序列学习

## 一句话定位

编码器—解码器建立通用的可变长序列生成框架。

## 研究背景与问题

该工作位于语言模型路线，核心变量通常是预训练目标、模型/数据规模、适配方式、对齐或测试时推理。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Ilya Sutskever、Oriol Vinyals、Quoc V. Le。

## 核心方法

从技术脉络看，核心设计可以概括为：编码器—解码器建立通用的可变长序列生成框架。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — In this paper, we present a general end-to-end approach to sequence learning that makes minimal assumptions on the sequence structure.
>
> **中文** — 在本文中，我们提出了一种通用的端到端序列学习方法，该方法对序列结构做出最少的假设。

> **English** — Our method uses a multilayered Long Short-Term Memory (LSTM) to map the input sequence to a vector of a fixed dimensionality, and then another deep LSTM to decode the target sequence from the vector.
>
> **中文** — 我们的方法使用多层长短期记忆 (LSTM) 将输入序列映射到固定维度的向量，然后使用另一个深度 LSTM 从向量解码目标序列。

### 论文摘要（英文原文）

> Deep Neural Networks (DNNs) are powerful models that have achieved excellent performance on difficult learning tasks. Although DNNs work well whenever large labeled training sets are available, they cannot be used to map sequences to sequences. In this paper, we present a general end-to-end approach to sequence learning that makes minimal assumptions on the sequence structure. Our method uses a multilayered Long Short-Term Memory (LSTM) to map the input sequence to a vector of a fixed dimensionality, and then another deep LSTM to decode the target sequence from the vector. Our main result is that on an English to French translation task from the WMT'14 dataset, the translations produced by the LSTM achieve a BLEU score of 34.8 on the entire test set, where the LSTM's BLEU score was penalized on out-of-vocabulary words. Additionally, the LSTM did not have difficulty on long sentences. For comparison, a phrase-based SMT system achieves a BLEU score of 33.3 on the same dataset. When we used the LSTM to rerank the 1000 hypotheses produced by the aforementioned SMT system, its BLEU score increases to 36.5, which is close to the previous best result on this task. The LSTM also learned sensible phrase and sentence representations that are sensitive to word order and are relatively invariant to the active and the passive voice. Finally, we found that reversing the order of the words in all source sentences (but not target sentences) improved the LSTM's performance markedly, because doing so introduced many short term dependencies between the source and the target sentence which made the optimization problem easier.

### 论文摘要（中文翻译）

> 深度神经网络 (DNN) 是强大的模型，在困难的学习任务上取得了优异的性能。尽管只要有大型标记训练集可用，DNN 就能很好地工作，但它们不能用于将序列映射到序列。在本文中，我们提出了一种通用的端到端序列学习方法，该方法对序列结构做出最少的假设。我们的方法使用多层长短期记忆 (LSTM) 将输入序列映射到固定维度的向量，然后使用另一个深度 LSTM 从向量解码目标序列。我们的主要结果是，在 WMT'14 数据集的英语到法语翻译任务中，LSTM 生成的翻译在整个测试集上的 BLEU 得分为 34.8，其中 LSTM 的 BLEU 得分因词汇表外的单词而受到惩罚。此外，LSTM 在处理长句子时没有困难。作为比较，基于短语的 SMT 系统在同一数据集上的 BLEU 得分为 33.3。当我们使用 LSTM 对上述 SMT 系统产生的 1000 个假设进行重新排序时，其 BLEU 得分增加到 36.5，这接近于之前在该任务上的最佳结果。 LSTM 还学习了对词序敏感且对主动语态和被动语态相对不变的敏感短语和句子表示。最后，我们发现反转所有源句子（但不是目标句子）中的单词顺序可以显着提高 LSTM 的性能，因为这样做会在源句子和目标句子之间引入许多短期依赖关系，从而使优化问题变得更容易。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Deep Neural Networks (DNNs) are powerful models that have achieved excellent performance on difficult learning tasks.
>
> **中文** — 深度神经网络 (DNN) 是强大的模型，在困难的学习任务上取得了优异的性能。

> **English** — Our main result is that on an English to French translation task from the WMT'14 dataset, the translations produced by the LSTM achieve a BLEU score of 34.8 on the entire test set, where the LSTM's BLEU score was penalized on out-of-vocabulary words.
>
> **中文** — 我们的主要结果是，在 WMT'14 数据集的英语到法语翻译任务中，LSTM 生成的翻译在整个测试集上的 BLEU 得分为 34.8，其中 LSTM 的 BLEU 得分因词汇表外的单词而受到惩罚。

> **English** — For comparison, a phrase-based SMT system achieves a BLEU score of 33.3 on the same dataset.
>
> **中文** — 作为比较，基于短语的 SMT 系统在同一数据集上的 BLEU 得分为 33.3。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：编码器—解码器建立通用的可变长序列生成框架。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `milestone`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

预训练数据、算力和后训练细节往往难以完全复现；基准增益也不能自动推出事实可靠性、安全性或真实任务泛化。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`lstm`、`nplm`。
- 后续工作：`showtell`、`attention`、`transformer`、`speaker`。
- 分类：`milestone`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：记录 tokenizer、语料版本、有效 token 数、上下文长度和后训练阶段；基础模型、指令模型与解码策略必须分开比较。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/1409.3215)
- 官方代码：未确认。
