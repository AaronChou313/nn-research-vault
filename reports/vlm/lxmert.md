# LXMERT: Learning Cross-Modality Encoder Representations from Transformers

> `lxmert` · 2019 · `vlm` · `major`

## 标题对照

- **English** — LXMERT: Learning Cross-Modality Encoder Representations from Transformers
- **中文** — LXMERT：从 Transformer 学习跨模态编码器表示

## 一句话定位

以语言、对象关系和跨模态编码器学习视觉语言连接。

## 研究背景与问题

该工作位于视觉语言路线，需要同时处理视觉表征、跨模态对齐以及理解或生成接口。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Hao Tan、Mohit Bansal。

## 核心方法

从技术脉络看，核心设计可以概括为：以语言、对象关系和跨模态编码器学习视觉语言连接。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — In LXMERT, we build a large-scale Transformer model that consists of three encoders: an object relationship encoder, a language encoder, and a cross-modality encoder.
>
> **中文** — 在 LXMERT 中，我们构建了一个大规模 Transformer 模型，该模型由三个编码器组成：对象关系编码器、语言编码器和跨模态编码器。

> **English** — Next, to endow our model with the capability of connecting vision and language semantics, we pre-train the model with large amounts of image-and-sentence pairs, via five diverse representative pre-training tasks: masked language modeling, masked object prediction (feature regression and label classification), cross-modality matching, and image question answering.
>
> **中文** — 接下来，为了赋予我们的模型连接视觉和语言语义的能力，我们通过五个不同的代表性预训练任务，使用大量图像和句子对来预训练模型：掩码语言建模、掩码对象预测（特征回归和标签分类）、跨模态匹配和图像问答。

> **English** — After fine-tuning from our pre-trained parameters, our model achieves the state-of-the-art results on two visual question answering datasets (i.e., VQA and GQA).
>
> **中文** — 经过预训练参数的微调后，我们的模型在两个视觉问答数据集（即 VQA 和 GQA）上实现了最先进的结果。

### 论文摘要（英文原文）

> Vision-and-language reasoning requires an understanding of visual concepts, language semantics, and, most importantly, the alignment and relationships between these two modalities. We thus propose the LXMERT (Learning Cross-Modality Encoder Representations from Transformers) framework to learn these vision-and-language connections. In LXMERT, we build a large-scale Transformer model that consists of three encoders: an object relationship encoder, a language encoder, and a cross-modality encoder. Next, to endow our model with the capability of connecting vision and language semantics, we pre-train the model with large amounts of image-and-sentence pairs, via five diverse representative pre-training tasks: masked language modeling, masked object prediction (feature regression and label classification), cross-modality matching, and image question answering. These tasks help in learning both intra-modality and cross-modality relationships. After fine-tuning from our pre-trained parameters, our model achieves the state-of-the-art results on two visual question answering datasets (i.e., VQA and GQA). We also show the generalizability of our pre-trained cross-modality model by adapting it to a challenging visual-reasoning task, NLVR2, and improve the previous best result by 22% absolute (54% to 76%). Lastly, we demonstrate detailed ablation studies to prove that both our novel model components and pre-training strategies significantly contribute to our strong results; and also present several attention visualizations for the different encoders. Code and pre-trained models publicly available at: https://github.com/airsplay/lxmert

### 论文摘要（中文翻译）

> 视觉和语言推理需要理解视觉概念、语言语义，最重要的是，理解这两种模式之间的一致性和关系。因此，我们提出了 LXMERT（从 Transformers 学习跨模态编码器表示）框架来学习这些视觉和语言的联系。在 LXMERT 中，我们构建了一个大规模 Transformer 模型，该模型由三个编码器组成：对象关系编码器、语言编码器和跨模态编码器。接下来，为了赋予我们的模型连接视觉和语言语义的能力，我们通过五个不同的代表性预训练任务，使用大量图像和句子对来预训练模型：掩码语言建模、掩码对象预测（特征回归和标签分类）、跨模态匹配和图像问答。这些任务有助于学习模态内和跨模态关系。经过预训练参数的微调后，我们的模型在两个视觉问答数据集（即 VQA 和 GQA）上实现了最先进的结果。我们还通过将预训练的跨模态模型应用于具有挑战性的视觉推理任务 NLVR2 来展示其通用性，并将之前的最佳结果绝对提高了 22%（54% 至 76%）。最后，我们展示了详细的消融研究，以证明我们的新颖模型组件和预训练策略都对我们的强劲结果做出了重大贡献；并且还呈现了不同编码器的几种注意力可视化效果。公开提供的代码和预训练模型：https://github.com/airsplay/lxmert

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — After fine-tuning from our pre-trained parameters, our model achieves the state-of-the-art results on two visual question answering datasets (i.e., VQA and GQA).
>
> **中文** — 经过预训练参数的微调后，我们的模型在两个视觉问答数据集（即 VQA 和 GQA）上实现了最先进的结果。

> **English** — We also show the generalizability of our pre-trained cross-modality model by adapting it to a challenging visual-reasoning task, NLVR2, and improve the previous best result by 22% absolute (54% to 76%).
>
> **中文** — 我们还通过将预训练的跨模态模型应用于具有挑战性的视觉推理任务 NLVR2 来展示其通用性，并将之前的最佳结果绝对提高了 22%（54% 至 76%）。

> **English** — Lastly, we demonstrate detailed ablation studies to prove that both our novel model components and pre-training strategies significantly contribute to our strong results; and also present several attention visualizations for the different encoders.
>
> **中文** — 最后，我们展示了详细的消融研究，以证明我们的新颖模型组件和预训练策略都对我们的强劲结果做出了重大贡献；并且还呈现了不同编码器的几种注意力可视化效果。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：以语言、对象关系和跨模态编码器学习视觉语言连接。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

图文共现不等于细粒度视觉接地，模型容易借助语言先验作答；分辨率、OCR、空间关系和幻觉需要单独评测。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`bert`、`resnet`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/airsplay/lxmert)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：锁定视觉编码器、输入分辨率/图像切片方式、连接器和语言模型版本；同时测试视觉接地与语言先验对照。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/1908.07490)
- [官方代码仓库](https://github.com/airsplay/lxmert)
