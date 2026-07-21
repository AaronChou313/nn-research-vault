# A Recurrent Vision-and-Language BERT for Navigation

> `recurrentvln` · 2021 · `vln` · `improvement`

## 标题对照

- **English** — A Recurrent Vision-and-Language BERT for Navigation
- **中文** — 用于导航的循环视觉和语言 BERT

## 一句话定位

用循环状态把预训练 Transformer 改造成逐步导航策略。

## 研究背景与问题

该工作位于视觉语言导航路线，必须把自然语言指令、第一视角观测、空间记忆和序列动作闭环起来。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Yicong Hong、Qi Wu、Yuankai Qi、Cristian Rodriguez-Opazo、Stephen Gould。

## 核心方法

从技术脉络看，核心设计可以概括为：用循环状态把预训练 Transformer 改造成逐步导航策略。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — In this paper we propose a recurrent BERT model that is time-aware for use in VLN.
>
> **中文** — 在本文中，我们提出了一种用于 VLN 的时间感知循环 BERT 模型。

> **English** — Through extensive experiments on R2R and REVERIE we demonstrate that our model can replace more complex encoder-decoder models to achieve state-of-the-art results.
>
> **中文** — 通过对 R2R 和 REVERIE 的大量实验，我们证明我们的模型可以取代更复杂的编码器-解码器模型，以实现最先进的结果。

### 论文摘要（英文原文）

> Accuracy of many visiolinguistic tasks has benefited significantly from the application of vision-and-language(V&L) BERT. However, its application for the task of vision-and-language navigation (VLN) remains limited. One reason for this is the difficulty adapting the BERT architecture to the partially observable Markov decision process present in VLN, requiring history-dependent attention and decision making. In this paper we propose a recurrent BERT model that is time-aware for use in VLN. Specifically, we equip the BERT model with a recurrent function that maintains cross-modal state information for the agent. Through extensive experiments on R2R and REVERIE we demonstrate that our model can replace more complex encoder-decoder models to achieve state-of-the-art results. Moreover, our approach can be generalised to other transformer-based architectures, supports pre-training, and is capable of solving navigation and referring expression tasks simultaneously.

### 论文摘要（中文翻译）

> 视觉和语言 (V&L) BERT 的应用显着提高了许多视觉语言任务的准确性。然而，它在视觉和语言导航（VLN）任务中的应用仍然有限。原因之一是 BERT 架构很难适应 VLN 中存在的部分可观察马尔可夫决策过程，需要依赖于历史的注意力和决策。在本文中，我们提出了一种用于 VLN 的时间感知循环 BERT 模型。具体来说，我们为 BERT 模型配备了一个循环函数，用于维护代理的跨模式状态信息。通过对 R2R 和 REVERIE 的大量实验，我们证明我们的模型可以取代更复杂的编码器-解码器模型，以实现最先进的结果。此外，我们的方法可以推广到其他基于 Transformer 的架构，支持预训练，并且能够同时解决导航和引用表达任务。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Through extensive experiments on R2R and REVERIE we demonstrate that our model can replace more complex encoder-decoder models to achieve state-of-the-art results.
>
> **中文** — 通过对 R2R 和 REVERIE 的大量实验，我们证明我们的模型可以取代更复杂的编码器-解码器模型，以实现最先进的结果。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：用循环状态把预训练 Transformer 改造成逐步导航策略。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **相对上游的改动**：该工作被标为改进项，直接基线是 `vlnbert`；阅读消融时应优先判断增益来自新模块、更多数据还是训练预算。


## 局限与争议

模拟器、预定义可导航图和静态扫描会简化真实感知与控制；未见环境得分不能完全代表真实机器人部署能力。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`vlnbert`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`improvement`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/YicongHong/Recurrent-VLN-BERT)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：使用官方 simulator、特征文件和评测脚本，分别报告 seen/unseen、SR、SPL 等指标；连续环境还要固定低层控制器。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2011.13922)
- [官方代码仓库](https://github.com/YicongHong/Recurrent-VLN-BERT)
