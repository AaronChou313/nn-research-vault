# Attention Is All You Need

> `transformer` · 2017 · `nn` · `milestone`

## 标题对照

- **English** — Attention Is All You Need
- **中文** — 您所需要的就是关注

## 一句话定位

自注意力取代循环计算，成为六条路线共享的架构底座。

## 研究背景与问题

该工作位于通用神经网络主干，关注表示能力、可优化性、生成建模或从高维感知到决策的基本机制。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Ashish Vaswani、Noam Shazeer、Niki Parmar、Jakob Uszkoreit、Llion Jones、Aidan N. Gomez、Lukasz Kaiser、Illia Polosukhin。

## 核心方法

从技术脉络看，核心设计可以概括为：自注意力取代循环计算，成为六条路线共享的架构底座。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — The dominant sequence transduction models are based on complex recurrent or convolutional neural networks in an encoder-decoder configuration.
>
> **中文** — 主要序列转导模型基于编码器-解码器配置中的复杂循环或卷积神经网络。

> **English** — We propose a new simple network architecture, the Transformer, based solely on attention mechanisms, dispensing with recurrence and convolutions entirely.
>
> **中文** — 我们提出了一种新的简单网络架构——Transformer，它完全基于注意力机制，完全不需要递归和卷积。

> **English** — Our model achieves 28.4 BLEU on the WMT 2014 English-to-German translation task, improving over the existing best results, including ensembles by over 2 BLEU.
>
> **中文** — 我们的模型在 WMT 2014 英语到德语翻译任务中取得了 28.4 BLEU，比现有的最佳结果有所提高，包括超过 2 BLEU 的集成。

### 论文摘要（英文原文）

> The dominant sequence transduction models are based on complex recurrent or convolutional neural networks in an encoder-decoder configuration. The best performing models also connect the encoder and decoder through an attention mechanism. We propose a new simple network architecture, the Transformer, based solely on attention mechanisms, dispensing with recurrence and convolutions entirely. Experiments on two machine translation tasks show these models to be superior in quality while being more parallelizable and requiring significantly less time to train. Our model achieves 28.4 BLEU on the WMT 2014 English-to-German translation task, improving over the existing best results, including ensembles by over 2 BLEU. On the WMT 2014 English-to-French translation task, our model establishes a new single-model state-of-the-art BLEU score of 41.8 after training for 3.5 days on eight GPUs, a small fraction of the training costs of the best models from the literature. We show that the Transformer generalizes well to other tasks by applying it successfully to English constituency parsing both with large and limited training data.

### 论文摘要（中文翻译）

> 主要序列转导模型基于编码器-解码器配置中的复杂循环或卷积神经网络。性能最好的模型还通过注意力机制连接编码器和解码器。我们提出了一种新的简单网络架构——Transformer，它完全基于注意力机制，完全不需要递归和卷积。对两个机器翻译任务的实验表明，这些模型具有卓越的质量，同时具有更高的并行性，并且需要的训练时间显着减少。我们的模型在 WMT 2014 英语到德语翻译任务中取得了 28.4 BLEU，比现有的最佳结果有所提高，包括超过 2 BLEU 的集成。在 WMT 2014 英法翻译任务中，我们的模型在 8 个 GPU 上训练 3.5 天后，建立了新的单模型最先进 BLEU 分数 41.8，这只是文献中最佳模型训练成本的一小部分。我们通过将 Transformer 成功应用于具有大量和有限训练数据的英语选区解析，证明 Transformer 可以很好地推广到其他任务。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Our model achieves 28.4 BLEU on the WMT 2014 English-to-German translation task, improving over the existing best results, including ensembles by over 2 BLEU.
>
> **中文** — 我们的模型在 WMT 2014 英语到德语翻译任务中取得了 28.4 BLEU，比现有的最佳结果有所提高，包括超过 2 BLEU 的集成。

> **English** — We show that the Transformer generalizes well to other tasks by applying it successfully to English constituency parsing both with large and limited training data.
>
> **中文** — 我们通过将 Transformer 成功应用于具有大量和有限训练数据的英语选区解析，证明 Transformer 可以很好地推广到其他任务。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：自注意力取代循环计算，成为六条路线共享的架构底座。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `milestone`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

结果通常依赖特定数据分布、网络规模和优化配方；方法是否在不同模态与规模下保持优势，需要由后续工作检验。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`attention`、`seq2seq`。
- 后续工作：`gpt1`、`bert`、`gpt3`、`vit`、`gato`、`rt1`、`t5`、`switch`、`vima`、`act`、`iris`、`dust3r`、`cut3r`、`vggt`。
- 分类：`milestone`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：固定数据划分与增强策略，报告参数量、训练步数、优化器和随机种子；生成模型还要分别评估保真度、覆盖度和采样成本。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/1706.03762)
- 官方代码：未确认。
