# Visual Instruction Tuning

> `llava` · 2023 · `vlm` · `milestone`

## 标题对照

- **English** — Visual Instruction Tuning
- **中文** — 视觉指令调整

## 一句话定位

用合成视觉指令数据对齐 CLIP 与 Vicuna，确立开源多模态助手配方。

## 研究背景与问题

该工作位于视觉语言路线，需要同时处理视觉表征、跨模态对齐以及理解或生成接口。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Haotian Liu、Chunyuan Li、Qingyang Wu、Yong Jae Lee。

## 核心方法

从技术脉络看，核心设计可以概括为：用合成视觉指令数据对齐 CLIP 与 Vicuna，确立开源多模态助手配方。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — In this paper, we present the first attempt to use language-only GPT-4 to generate multimodal language-image instruction-following data.
>
> **中文** — 在本文中，我们首次尝试使用纯语言 GPT-4 生成多模态语言图像指令跟踪数据。

> **English** — By instruction tuning on such generated data, we introduce LLaVA: Large Language and Vision Assistant, an end-to-end trained large multimodal model that connects a vision encoder and LLM for general-purpose visual and language understanding.Our early experiments show that LLaVA demonstrates impressive multimodel chat abilities, sometimes exhibiting the behaviors of multimodal GPT-4 on unseen images/instructions, and yields a 85.1% relative score compared with GPT-4 on a synthetic multimodal instruction-following dataset.
>
> **中文** — 通过对此类生成数据进行指令调整，我们引入了 LLaVA：大型语言和视觉助手，这是一种端到端训练的大型多模态模型，可连接视觉编码器和 LLM 以实现通用视觉和语言理解。我们的早期实验表明，LLaVA 表现出令人印象深刻的多模型聊天能力，有时在未见过的图像/指令上表现出多模态 GPT-4 的行为，并且与合成多模态指令跟踪数据集上的 GPT-4 相比，相对得分为 85.1%。

> **English** — We make GPT-4 generated visual instruction tuning data, our model and code base publicly available.
>
> **中文** — 我们公开 GPT-4 生成的视觉指令调整数据、我们的模型和代码库。

### 论文摘要（英文原文）

> Instruction tuning large language models (LLMs) using machine-generated instruction-following data has improved zero-shot capabilities on new tasks, but the idea is less explored in the multimodal field. In this paper, we present the first attempt to use language-only GPT-4 to generate multimodal language-image instruction-following data. By instruction tuning on such generated data, we introduce LLaVA: Large Language and Vision Assistant, an end-to-end trained large multimodal model that connects a vision encoder and LLM for general-purpose visual and language understanding.Our early experiments show that LLaVA demonstrates impressive multimodel chat abilities, sometimes exhibiting the behaviors of multimodal GPT-4 on unseen images/instructions, and yields a 85.1% relative score compared with GPT-4 on a synthetic multimodal instruction-following dataset. When fine-tuned on Science QA, the synergy of LLaVA and GPT-4 achieves a new state-of-the-art accuracy of 92.53%. We make GPT-4 generated visual instruction tuning data, our model and code base publicly available.

### 论文摘要（中文翻译）

> 使用机器生成的指令跟踪数据进行指令调优大型语言模型（LLM）提高了新任务的零样本能力，但这一想法在多模态领域的探索较少。在本文中，我们首次尝试使用纯语言 GPT-4 生成多模态语言图像指令跟踪数据。通过对此类生成数据进行指令调整，我们引入了 LLaVA：大型语言和视觉助手，这是一种端到端训练的大型多模态模型，可连接视觉编码器和 LLM 以实现通用视觉和语言理解。我们的早期实验表明，LLaVA 表现出令人印象深刻的多模型聊天能力，有时在未见过的图像/指令上表现出多模态 GPT-4 的行为，并且与合成多模态指令跟踪数据集上的 GPT-4 相比，相对得分为 85.1%。在 Science QA 上进行微调后，LLaVA 和 GPT-4 的协同作用达到了 92.53% 的最新准确率。我们公开 GPT-4 生成的视觉指令调整数据、我们的模型和代码库。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Instruction tuning large language models (LLMs) using machine-generated instruction-following data has improved zero-shot capabilities on new tasks, but the idea is less explored in the multimodal field.
>
> **中文** — 使用机器生成的指令跟踪数据进行指令调优大型语言模型（LLM）提高了新任务的零样本能力，但这一想法在多模态领域的探索较少。

> **English** — When fine-tuned on Science QA, the synergy of LLaVA and GPT-4 achieves a new state-of-the-art accuracy of 92.53%.
>
> **中文** — 在 Science QA 上进行微调后，LLaVA 和 GPT-4 的协同作用达到了 92.53% 的最新准确率。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：用合成视觉指令数据对齐 CLIP 与 Vicuna，确立开源多模态助手配方。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `milestone`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

图文共现不等于细粒度视觉接地，模型容易借助语言先验作答；分辨率、OCR、空间关系和幻觉需要单独评测。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`clip`、`llama`。
- 后续工作：`qwen2vl`、`minigpt4`、`qwenvl`、`internvl`。
- 分类：`milestone`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/haotian-liu/LLaVA)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：锁定视觉编码器、输入分辨率/图像切片方式、连接器和语言模型版本；同时测试视觉接地与语言先验对照。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2304.08485)
- [官方代码仓库](https://github.com/haotian-liu/LLaVA)
