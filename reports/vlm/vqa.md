# VQA: Visual Question Answering

> `vqa` · 2015 · `vlm` · `benchmark`

## 标题对照

- **English** — VQA: Visual Question Answering
- **中文** — VQA：视觉问答

## 一句话定位

把图像理解、自然语言问题与开放式回答统一为标准基准。

## 研究背景与问题

该工作位于视觉语言路线，需要同时处理视觉表征、跨模态对齐以及理解或生成接口。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Aishwarya Agrawal、Jiasen Lu、Stanislaw Antol、Margaret Mitchell、C. Lawrence Zitnick、Dhruv Batra、Devi Parikh。

## 核心方法

从技术脉络看，核心设计可以概括为：把图像理解、自然语言问题与开放式回答统一为标准基准。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — We propose the task of free-form and open-ended Visual Question Answering (VQA).
>
> **中文** — 我们提出了自由形式和开放式的视觉问答（VQA）任务。

### 论文摘要（英文原文）

> We propose the task of free-form and open-ended Visual Question Answering (VQA). Given an image and a natural language question about the image, the task is to provide an accurate natural language answer. Mirroring real-world scenarios, such as helping the visually impaired, both the questions and answers are open-ended. Visual questions selectively target different areas of an image, including background details and underlying context. As a result, a system that succeeds at VQA typically needs a more detailed understanding of the image and complex reasoning than a system producing generic image captions. Moreover, VQA is amenable to automatic evaluation, since many open-ended answers contain only a few words or a closed set of answers that can be provided in a multiple-choice format. We provide a dataset containing ~0.25M images, ~0.76M questions, and ~10M answers (www.visualqa.org), and discuss the information it provides. Numerous baselines and methods for VQA are provided and compared with human performance. Our VQA demo is available on CloudCV (http://cloudcv.org/vqa).

### 论文摘要（中文翻译）

> 我们提出了自由形式和开放式的视觉问答（VQA）任务。给定图像和有关该图像的自然语言问题，任务是提供准确的自然语言答案。反映现实世界的场景，例如帮助视障人士，问题和答案都是开放式的。视觉问题有选择地针对图像的不同区域，包括背景细节和底层上下文。因此，与生成通用图像说明的系统相比，在 VQA 方面取得成功的系统通常需要对图像有更详细的理解和复杂的推理。此外，VQA 适合自动评估，因为许多开放式答案仅包含几个单词或一组可以以多项选择格式提供的封闭答案。我们提供了一个包含约 25 万张图像、约 0.76 万个问题和约 1000 万个答案的数据集 (www.visualqa.org)，并讨论了它提供的信息。提供了许多 VQA 基线和方法，并与人类表现进行比较。我们的 VQA 演示可在 CloudCV (http://cloudcv.org/vqa) 上获取。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Numerous baselines and methods for VQA are provided and compared with human performance.
>
> **中文** — 提供了许多 VQA 基线和方法，并与人类表现进行比较。

> **English** — Our VQA demo is available on CloudCV (http://cloudcv.org/vqa).
>
> **中文** — 我们的 VQA 演示可在 CloudCV (http://cloudcv.org/vqa) 上获取。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：把图像理解、自然语言问题与开放式回答统一为标准基准。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `benchmark`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

图文共现不等于细粒度视觉接地，模型容易借助语言先验作答；分辨率、OCR、空间关系和幻觉需要单独评测。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`showtell`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`benchmark`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：锁定视觉编码器、输入分辨率/图像切片方式、连接器和语言模型版本；同时测试视觉接地与语言先验对照。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/1505.00468)
- 官方代码：未确认。
