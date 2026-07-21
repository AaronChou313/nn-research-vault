# PREVALENT: Learning Transferable Visual Representations for Vision-and-Language Navigation

> `prevalent` · 2020 · `vln` · `improvement`

## 标题对照

- **English** — PREVALENT: Learning Transferable Visual Representations for Vision-and-Language Navigation
- **中文** — 流行：学习可迁移的视觉表示以进行视觉和语言导航

## 一句话定位

用图像—文本—动作三元组预训练提升未见环境泛化。

## 研究背景与问题

该工作位于视觉语言导航路线，必须把自然语言指令、第一视角观测、空间记忆和序列动作闭环起来。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Arjun Majumdar、Ayush Shrivastava、Stefan Lee、Peter Anderson、Devi Parikh、Dhruv Batra。

## 核心方法

从技术脉络看，核心设计可以概括为：用图像—文本—动作三元组预训练提升未见环境泛化。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — 'stairs') to visual content in the environment (pixels corresponding to 'stairs').
>
> **中文** — '楼梯'）到环境中的视觉内容（与'楼梯'相对应的像素）。

> **English** — We ask the following question -- can we leverage abundant 'disembodied' web-scraped vision-and-language corpora (e.g.
>
> **中文** — 我们提出以下问题——我们能否利用丰富的“脱离实体”的网络抓取视觉和语言语料库（例如

### 论文摘要（英文原文）

> Following a navigation instruction such as 'Walk down the stairs and stop at the brown sofa' requires embodied AI agents to ground scene elements referenced via language (e.g. 'stairs') to visual content in the environment (pixels corresponding to 'stairs'). We ask the following question -- can we leverage abundant 'disembodied' web-scraped vision-and-language corpora (e.g. Conceptual Captions) to learn visual groundings (what do 'stairs' look like?) that improve performance on a relatively data-starved embodied perception task (Vision-and-Language Navigation)? Specifically, we develop VLN-BERT, a visiolinguistic transformer-based model for scoring the compatibility between an instruction ('...stop at the brown sofa') and a sequence of panoramic RGB images captured by the agent. We demonstrate that pretraining VLN-BERT on image-text pairs from the web before fine-tuning on embodied path-instruction data significantly improves performance on VLN -- outperforming the prior state-of-the-art in the fully-observed setting by 4 absolute percentage points on success rate. Ablations of our pretraining curriculum show each stage to be impactful -- with their combination resulting in further positive synergistic effects.

### 论文摘要（中文翻译）

> 遵循诸如“走下楼梯并停在棕色沙发处”之类的导航指令需要具体的人工智能代理将通过语言（例如“楼梯”）引用的场景元素接地到环境中的视觉内容（与“楼梯”相对应的像素）。我们提出以下问题——我们能否利用丰富的“脱离实体”的网络抓取视觉和语言语料库（例如概念字幕）来学习视觉基础（“楼梯”是什么样子？），从而提高相对缺乏数据的实体感知任务（视觉和语言导航）的性能？具体来说，我们开发了 VLN-BERT，这是一种基于视觉语言变压器的模型，用于对指令（“……停在棕色沙发前”）与代理捕获的一系列全景 RGB 图像之间的兼容性进行评分。我们证明，在对具体路径指令数据进行微调之前，对来自网络的图像文本对进行 VLN-BERT 预训练可以显着提高 VLN 的性能——在完全观察的环境中，成功率比之前最先进的技术高出 4 个绝对百分点。我们对预培训课程的删减表明每个阶段都是有影响力的——它们的结合会产生进一步积极的协同效应。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Conceptual Captions) to learn visual groundings (what do 'stairs' look like?) that improve performance on a relatively data-starved embodied perception task (Vision-and-Language Navigation)?
>
> **中文** — 概念字幕）来学习视觉基础（“楼梯”是什么样子？），从而提高相对缺乏数据的具体感知任务（视觉和语言导航）的性能？

> **English** — We demonstrate that pretraining VLN-BERT on image-text pairs from the web before fine-tuning on embodied path-instruction data significantly improves performance on VLN -- outperforming the prior state-of-the-art in the fully-observed setting by 4 absolute percentage points on success rate.
>
> **中文** — 我们证明，在对具体路径指令数据进行微调之前，对来自网络的图像文本对进行 VLN-BERT 预训练可以显着提高 VLN 的性能——在完全观察的环境中，成功率比之前最先进的技术高出 4 个绝对百分点。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：用图像—文本—动作三元组预训练提升未见环境泛化。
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

- 代码：[作者/机构官方实现](https://github.com/weituo12321/PREVALENT)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：使用官方 simulator、特征文件和评测脚本，分别报告 seen/unseen、SR、SPL 等指标；连续环境还要固定低层控制器。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2004.14973)
- [官方代码仓库](https://github.com/weituo12321/PREVALENT)
