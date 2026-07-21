# Qwen-VL: A Versatile Vision-Language Model for Understanding, Localization, Text Reading, and Beyond

> `qwenvl` · 2023 · `vlm` · `major`

## 标题对照

- **English** — Qwen-VL: A Versatile Vision-Language Model for Understanding, Localization, Text Reading, and Beyond
- **中文** — Qwen-VL：用于理解、本地化、文本阅读等的多功能视觉语言模型

## 一句话定位

在通用图文理解之外显式支持框坐标定位、细粒度文字读取和多语言交互，扩展开源 VLM 的任务表面。

## 研究背景与问题

该工作位于视觉语言路线，需要同时处理视觉表征、跨模态对齐以及理解或生成接口。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Jinze Bai、Shuai Bai、Shusheng Yang、Shijie Wang、Sinan Tan、Peng Wang、Junyang Lin、Chang Zhou、Jingren Zhou。

## 核心方法

从技术脉络看，核心设计可以概括为：在通用图文理解之外显式支持框坐标定位、细粒度文字读取和多语言交互，扩展开源 VLM 的任务表面。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — In this work, we introduce the Qwen-VL series, a set of large-scale vision-language models (LVLMs) designed to perceive and understand both texts and images.
>
> **中文** — 在这项工作中，我们介绍了 Qwen-VL 系列，这是一组旨在感知和理解文本和图像的大规模视觉语言模型 (LVLM)。

### 论文摘要（英文原文）

> In this work, we introduce the Qwen-VL series, a set of large-scale vision-language models (LVLMs) designed to perceive and understand both texts and images. Starting from the Qwen-LM as a foundation, we endow it with visual capacity by the meticulously designed (i) visual receptor, (ii) input-output interface, (iii) 3-stage training pipeline, and (iv) multilingual multimodal cleaned corpus. Beyond the conventional image description and question-answering, we implement the grounding and text-reading ability of Qwen-VLs by aligning image-caption-box tuples. The resulting models, including Qwen-VL and Qwen-VL-Chat, set new records for generalist models under similar model scales on a broad range of visual-centric benchmarks (e.g., image captioning, question answering, visual grounding) and different settings (e.g., zero-shot, few-shot). Moreover, on real-world dialog benchmarks, our instruction-tuned Qwen-VL-Chat also demonstrates superiority compared to existing vision-language chatbots. Code, demo and models are available at https://github.com/QwenLM/Qwen-VL.

### 论文摘要（中文翻译）

> 在这项工作中，我们介绍了 Qwen-VL 系列，这是一组旨在感知和理解文本和图像的大规模视觉语言模型 (LVLM)。以Qwen-LM为基础，我们通过精心设计的（i）视觉感受器、（ii）输入输出接口、（iii）三阶段训练管道和（iv）多语言多模态清理语料库赋予其视觉能力。除了传统的图像描述和问答之外，我们还通过对齐图像标题框元组来实现 Qwen-VL 的基础和文本阅读能力。由此产生的模型，包括 Qwen-VL 和 Qwen-VL-Chat，在广泛的以视觉为中心的基准（例如，图像字幕、问答、视觉基础）和不同的设置（例如，零样本、少样本）上，为类似模型规模下的通才模型创造了新记录。此外，在现实世界的对话基准测试中，我们的指令调整 Qwen-VL-Chat 也表现出了比现有视觉语言聊天机器人的优越性。代码、演示和模型可在 https://github.com/QwenLM/Qwen-VL 获取。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Moreover, on real-world dialog benchmarks, our instruction-tuned Qwen-VL-Chat also demonstrates superiority compared to existing vision-language chatbots.
>
> **中文** — 此外，在现实世界的对话基准测试中，我们的指令调整 Qwen-VL-Chat 也表现出了比现有视觉语言聊天机器人的优越性。

> **English** — Code, demo and models are available at https://github.com/QwenLM/Qwen-VL.
>
> **中文** — 代码、演示和模型可在 https://github.com/QwenLM/Qwen-VL 获取。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：在通用图文理解之外显式支持框坐标定位、细粒度文字读取和多语言交互，扩展开源 VLM 的任务表面。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

图文共现不等于细粒度视觉接地，模型容易借助语言先验作答；分辨率、OCR、空间关系和幻觉需要单独评测。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`llava`、`pali`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/QwenLM/Qwen-VL)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：锁定视觉编码器、输入分辨率/图像切片方式、连接器和语言模型版本；同时测试视觉接地与语言先验对照。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2308.12966)
- [官方代码仓库](https://github.com/QwenLM/Qwen-VL)
