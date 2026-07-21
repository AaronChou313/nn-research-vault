# Neural Machine Translation by Jointly Learning to Align and Translate

> `attention` · 2015 · `llm` · `milestone`

## 标题对照

- **English** — Neural Machine Translation by Jointly Learning to Align and Translate
- **中文** — 通过联合学习对齐和翻译进行神经机器翻译

## 一句话定位

可微注意力让模型按需读取输入，影响 Transformer 与跨模态对齐。

## 研究背景与问题

该工作位于语言模型路线，核心变量通常是预训练目标、模型/数据规模、适配方式、对齐或测试时推理。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Dzmitry Bahdanau、Kyunghyun Cho、Yoshua Bengio。

## 核心方法

从技术脉络看，核心设计可以概括为：可微注意力让模型按需读取输入，影响 Transformer 与跨模态对齐。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — The models proposed recently for neural machine translation often belong to a family of encoder-decoders and consists of an encoder that encodes a source sentence into a fixed-length vector from which a decoder generates a translation.
>
> **中文** — 最近提出的神经机器翻译模型通常属于编码器-解码器系列，由一个编码器组成，该编码器将源句子编码为固定长度的向量，解码器根据该向量生成翻译。

### 论文摘要（英文原文）

> Neural machine translation is a recently proposed approach to machine translation. Unlike the traditional statistical machine translation, the neural machine translation aims at building a single neural network that can be jointly tuned to maximize the translation performance. The models proposed recently for neural machine translation often belong to a family of encoder-decoders and consists of an encoder that encodes a source sentence into a fixed-length vector from which a decoder generates a translation. In this paper, we conjecture that the use of a fixed-length vector is a bottleneck in improving the performance of this basic encoder-decoder architecture, and propose to extend this by allowing a model to automatically (soft-)search for parts of a source sentence that are relevant to predicting a target word, without having to form these parts as a hard segment explicitly. With this new approach, we achieve a translation performance comparable to the existing state-of-the-art phrase-based system on the task of English-to-French translation. Furthermore, qualitative analysis reveals that the (soft-)alignments found by the model agree well with our intuition.

### 论文摘要（中文翻译）

> 神经机器翻译是最近提出的一种机器翻译方法。与传统的统计机器翻译不同，神经机器翻译旨在构建一个可以联合调整的单一神经网络，以最大限度地提高翻译性能。最近提出的神经机器翻译模型通常属于编码器-解码器系列，由一个编码器组成，该编码器将源句子编码为固定长度的向量，解码器根据该向量生成翻译。在本文中，我们推测固定长度向量的使用是提高这种基本编码器-解码器架构性能的瓶颈，并建议通过允许模型自动（软）搜索源句子中与预测目标单词相关的部分来扩展这一点，而不必将这些部分显式地形成为硬段。通过这种新方法，我们在英法翻译任务中实现了与现有最​​先进的基于短语的系统相当的翻译性能。此外，定性分析表明，模型发现的（软）对齐与我们的直觉非常吻合。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — In this paper, we conjecture that the use of a fixed-length vector is a bottleneck in improving the performance of this basic encoder-decoder architecture, and propose to extend this by allowing a model to automatically (soft-)search for parts of a source sentence that are relevant to predicting a target word, without having to form these parts as a hard segment explicitly.
>
> **中文** — 在本文中，我们推测固定长度向量的使用是提高这种基本编码器-解码器架构性能的瓶颈，并建议通过允许模型自动（软）搜索源句子中与预测目标单词相关的部分来扩展这一点，而不必将这些部分显式地形成为硬段。

> **English** — With this new approach, we achieve a translation performance comparable to the existing state-of-the-art phrase-based system on the task of English-to-French translation.
>
> **中文** — 通过这种新方法，我们在英法翻译任务中实现了与现有最​​先进的基于短语的系统相当的翻译性能。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：可微注意力让模型按需读取输入，影响 Transformer 与跨模态对齐。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `milestone`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

预训练数据、算力和后训练细节往往难以完全复现；基准增益也不能自动推出事实可靠性、安全性或真实任务泛化。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`seq2seq`。
- 后续工作：`transformer`、`latentdiffusion`。
- 分类：`milestone`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：记录 tokenizer、语料版本、有效 token 数、上下文长度和后训练阶段；基础模型、指令模型与解码策略必须分开比较。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/1409.0473)
- 官方代码：未确认。
