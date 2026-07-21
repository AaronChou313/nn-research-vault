# PaLI: A Jointly-Scaled Multilingual Language-Image Model

> `pali` · 2022 · `vlm` · `major`

## 标题对照

- **English** — PaLI: A Jointly-Scaled Multilingual Language-Image Model
- **中文** — PaLI：联合缩放的多语言语言图像模型

## 一句话定位

联合扩展视觉与语言组件，并以统一生成接口覆盖多语言视觉问答、描述、OCR 和定位任务。

## 研究背景与问题

该工作位于视觉语言路线，需要同时处理视觉表征、跨模态对齐以及理解或生成接口。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Xi Chen、Xiao Wang、Soravit Changpinyo、AJ Piergiovanni、Piotr Padlewski、Daniel Salz、Sebastian Goodman、Adam Grycner、Basil Mustafa、Lucas Beyer、Alexander Kolesnikov、Joan Puigcerver 等。

## 核心方法

从技术脉络看，核心设计可以概括为：联合扩展视觉与语言组件，并以统一生成接口覆盖多语言视觉问答、描述、OCR 和定位任务。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — We present PaLI (Pathways Language and Image model), a model that extends this approach to the joint modeling of language and vision.
>
> **中文** — 我们提出了 PaLI（Pathways Language and Image model），该模型将这种方法扩展到语言和视觉的联合建模。

> **English** — PaLI generates text based on visual and textual inputs, and with this interface performs many vision, language, and multimodal tasks, in many languages.
>
> **中文** — PaLI 基于视觉和文本输入生成文本，并通过该界面以多种语言执行多种视觉、语言和多模式任务。

> **English** — Since existing Transformers for language are much larger than their vision counterparts, we train a large, 4-billion parameter ViT (ViT-e) to quantify the benefits from even larger-capacity vision models.
>
> **中文** — 由于现有的语言 Transformer 比视觉 Transformer 大得多，因此我们训练了 40 亿个大型参数 ViT (ViT-e)，以量化更大容量视觉模型的好处。

### 论文摘要（英文原文）

> Effective scaling and a flexible task interface enable large language models to excel at many tasks. We present PaLI (Pathways Language and Image model), a model that extends this approach to the joint modeling of language and vision. PaLI generates text based on visual and textual inputs, and with this interface performs many vision, language, and multimodal tasks, in many languages. To train PaLI, we make use of large pre-trained encoder-decoder language models and Vision Transformers (ViTs). This allows us to capitalize on their existing capabilities and leverage the substantial cost of training them. We find that joint scaling of the vision and language components is important. Since existing Transformers for language are much larger than their vision counterparts, we train a large, 4-billion parameter ViT (ViT-e) to quantify the benefits from even larger-capacity vision models. To train PaLI, we create a large multilingual mix of pretraining tasks, based on a new image-text training set containing 10B images and texts in over 100 languages. PaLI achieves state-of-the-art in multiple vision and language tasks (such as captioning, visual question-answering, scene-text understanding), while retaining a simple, modular, and scalable design.

### 论文摘要（中文翻译）

> 有效的扩展和灵活的任务接口使大型语言模型能够在许多任务上表现出色。我们提出了 PaLI（Pathways Language and Image model），该模型将这种方法扩展到语言和视觉的联合建模。 PaLI 基于视觉和文本输入生成文本，并通过该界面以多种语言执行多种视觉、语言和多模式任务。为了训练 PaLI，我们利用大型预训练编码器-解码器语言模型和视觉变换器 (ViT)。这使我们能够利用他们现有的能力并利用培训他们的大量成本。我们发现视觉和语言组件的联合缩放很重要。由于现有的语言 Transformer 比视觉 Transformer 大得多，因此我们训练了 40 亿个大型参数 ViT (ViT-e)，以量化更大容量视觉模型的好处。为了训练 PaLI，我们基于新的图像文本训练集创建了一个大型的多语言预训练任务组合，其中包含 100 多种语言的 10B 个图像和文本。 PaLI 在多种视觉和语言任务（例如字幕、视觉问答、场景文本理解）中实现了最先进的水平，同时保留了简单、模块化和可扩展的设计。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — PaLI achieves state-of-the-art in multiple vision and language tasks (such as captioning, visual question-answering, scene-text understanding), while retaining a simple, modular, and scalable design.
>
> **中文** — PaLI 在多种视觉和语言任务（例如字幕、视觉问答、场景文本理解）中实现了最先进的水平，同时保留了简单、模块化和可扩展的设计。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：联合扩展视觉与语言组件，并以统一生成接口覆盖多语言视觉问答、描述、OCR 和定位任务。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

图文共现不等于细粒度视觉接地，模型容易借助语言先验作答；分辨率、OCR、空间关系和幻觉需要单独评测。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`vit`、`t5`。
- 后续工作：`qwenvl`。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：锁定视觉编码器、输入分辨率/图像切片方式、连接器和语言模型版本；同时测试视觉接地与语言先验对照。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2209.06794)
- 官方代码：未确认。
