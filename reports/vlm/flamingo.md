# Flamingo: a Visual Language Model for Few-Shot Learning

> `flamingo` · 2022 · `vlm` · `milestone`

## 标题对照

- **English** — Flamingo: a Visual Language Model for Few-Shot Learning
- **中文** — Flamingo：用于少样本学习的视觉语言模型

## 一句话定位

以门控交叉注意力连接冻结视觉编码器与 LLM。

## 研究背景与问题

该工作位于视觉语言路线，需要同时处理视觉表征、跨模态对齐以及理解或生成接口。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Jean-Baptiste Alayrac、Jeff Donahue、Pauline Luc、Antoine Miech、Iain Barr、Yana Hasson、Karel Lenc、Arthur Mensch、Katie Millican、Malcolm Reynolds、Roman Ring、Eliza Rutherford 等。

## 核心方法

从技术脉络看，核心设计可以概括为：以门控交叉注意力连接冻结视觉编码器与 LLM。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — We introduce Flamingo, a family of Visual Language Models (VLM) with this ability.
>
> **中文** — 我们介绍 Flamingo，它是具有此功能的视觉语言模型 (VLM) 系列。

> **English** — We propose key architectural innovations to: (i) bridge powerful pretrained vision-only and language-only models, (ii) handle sequences of arbitrarily interleaved visual and textual data, and (iii) seamlessly ingest images or videos as inputs.
>
> **中文** — 我们提出了关键的架构创新：（i）桥接强大的预训练纯视觉和纯语言模型，（ii）处理任意交错的视觉和文本数据序列，以及（iii）无缝摄取图像或视频作为输入。

> **English** — We perform a thorough evaluation of our models, exploring and measuring their ability to rapidly adapt to a variety of image and video tasks.
>
> **中文** — 我们对我们的模型进行了彻底的评估，探索和测量它们快速适应各种图像和视频任务的能力。

### 论文摘要（英文原文）

> Building models that can be rapidly adapted to novel tasks using only a handful of annotated examples is an open challenge for multimodal machine learning research. We introduce Flamingo, a family of Visual Language Models (VLM) with this ability. We propose key architectural innovations to: (i) bridge powerful pretrained vision-only and language-only models, (ii) handle sequences of arbitrarily interleaved visual and textual data, and (iii) seamlessly ingest images or videos as inputs. Thanks to their flexibility, Flamingo models can be trained on large-scale multimodal web corpora containing arbitrarily interleaved text and images, which is key to endow them with in-context few-shot learning capabilities. We perform a thorough evaluation of our models, exploring and measuring their ability to rapidly adapt to a variety of image and video tasks. These include open-ended tasks such as visual question-answering, where the model is prompted with a question which it has to answer; captioning tasks, which evaluate the ability to describe a scene or an event; and close-ended tasks such as multiple-choice visual question-answering. For tasks lying anywhere on this spectrum, a single Flamingo model can achieve a new state of the art with few-shot learning, simply by prompting the model with task-specific examples. On numerous benchmarks, Flamingo outperforms models fine-tuned on thousands of times more task-specific data.

### 论文摘要（中文翻译）

> 仅使用少量带注释的示例来构建可以快速适应新任务的模型对于多模态机器学习研究来说是一个公开的挑战。我们介绍 Flamingo，它是具有此功能的视觉语言模型 (VLM) 系列。我们提出了关键的架构创新：（i）桥接强大的预训练纯视觉和纯语言模型，（ii）处理任意交错的视觉和文本数据序列，以及（iii）无缝摄取图像或视频作为输入。由于其灵活性，Flamingo 模型可以在包含任意交错的文本和图像的大规模多模态网络语料库上进行训练，这是赋予它们上下文中的小样本学习能力的关键。我们对我们的模型进行了彻底的评估，探索和测量它们快速适应各种图像和视频任务的能力。其中包括开放式任务，例如视觉问答，其中模型会被提示必须回答的问题；字幕任务，评估描述场景或事件的能力；以及封闭式任务，例如多项选择视觉问答。对于此范围内任何位置的任务，单个 Flamingo 模型可以通过几次学习达到新的最先进水平，只需用特定于任务的示例提示模型即可。在众多基准测试中，Flamingo 的性能优于根据数千倍的特定任务数据进行微调的模型。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — For tasks lying anywhere on this spectrum, a single Flamingo model can achieve a new state of the art with few-shot learning, simply by prompting the model with task-specific examples.
>
> **中文** — 对于此范围内任何位置的任务，单个 Flamingo 模型可以通过几次学习达到新的最先进水平，只需用特定于任务的示例提示模型即可。

> **English** — On numerous benchmarks, Flamingo outperforms models fine-tuned on thousands of times more task-specific data.
>
> **中文** — 在众多基准测试中，Flamingo 的性能优于根据数千倍的特定任务数据进行微调的模型。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：以门控交叉注意力连接冻结视觉编码器与 LLM。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `milestone`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

图文共现不等于细粒度视觉接地，模型容易借助语言先验作答；分辨率、OCR、空间关系和幻觉需要单独评测。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`clip`、`gpt3`。
- 后续工作：`blip2`。
- 分类：`milestone`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：锁定视觉编码器、输入分辨率/图像切片方式、连接器和语言模型版本；同时测试视觉接地与语言先验对照。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2204.14198)
- 官方代码：未确认。
