# NavGPT: Explicit Reasoning in Vision-and-Language Navigation with Large Language Models

> `navgpt` · 2023 · `vln` · `major`

## 标题对照

- **English** — NavGPT: Explicit Reasoning in Vision-and-Language Navigation with Large Language Models
- **中文** — NavGPT：使用大型语言模型进行视觉和语言导航的显式推理

## 一句话定位

用 LLM 显式描述、分解并推理导航决策。

## 研究背景与问题

该工作位于视觉语言导航路线，必须把自然语言指令、第一视角观测、空间记忆和序列动作闭环起来。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Gengze Zhou、Yicong Hong、Qi Wu。

## 核心方法

从技术脉络看，核心设计可以概括为：用 LLM 显式描述、分解并推理导航决策。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — In this work, we introduce the NavGPT, a purely LLM-based instruction-following navigation agent, to reveal the reasoning capability of GPT models in complex embodied scenes by performing zero-shot sequential action prediction for vision-and-language navigation (VLN).
>
> **中文** — 在这项工作中，我们引入了 NavGPT，一种纯粹基于 LLM 的指令跟踪导航代理，通过对视觉和语言导航（VLN）执行零样本顺序动作预测来揭示 GPT 模型在复杂具体场景中的推理能力。

### 论文摘要（英文原文）

> Trained with an unprecedented scale of data, large language models (LLMs) like ChatGPT and GPT-4 exhibit the emergence of significant reasoning abilities from model scaling. Such a trend underscored the potential of training LLMs with unlimited language data, advancing the development of a universal embodied agent. In this work, we introduce the NavGPT, a purely LLM-based instruction-following navigation agent, to reveal the reasoning capability of GPT models in complex embodied scenes by performing zero-shot sequential action prediction for vision-and-language navigation (VLN). At each step, NavGPT takes the textual descriptions of visual observations, navigation history, and future explorable directions as inputs to reason the agent's current status, and makes the decision to approach the target. Through comprehensive experiments, we demonstrate NavGPT can explicitly perform high-level planning for navigation, including decomposing instruction into sub-goal, integrating commonsense knowledge relevant to navigation task resolution, identifying landmarks from observed scenes, tracking navigation progress, and adapting to exceptions with plan adjustment. Furthermore, we show that LLMs is capable of generating high-quality navigational instructions from observations and actions along a path, as well as drawing accurate top-down metric trajectory given the agent's navigation history. Despite the performance of using NavGPT to zero-shot R2R tasks still falling short of trained models, we suggest adapting multi-modality inputs for LLMs to use as visual navigation agents and applying the explicit reasoning of LLMs to benefit learning-based models.

### 论文摘要（中文翻译）

> ChatGPT 和 GPT-4 等大型语言模型 (LLM) 经过前所未有的数据规模训练，通过模型扩展展现出显着的推理能力。这种趋势凸显了用无限语言数据训练法学硕士的潜力，推动了通用实体代理的开发。在这项工作中，我们引入了 NavGPT，一种纯粹基于 LLM 的指令跟踪导航代理，通过对视觉和语言导航（VLN）执行零样本顺序动作预测来揭示 GPT 模型在复杂具体场景中的推理能力。在每一步中，NavGPT 都会将视觉观察、导航历史和未来可探索方向的文本描述作为输入来推理智能体的当前状态，并做出接近目标的决定。通过全面的实验，我们证明 NavGPT 可以明确地执行高级导航规划，包括将指令分解为子目标、整合与导航任务分辨率相关的常识知识、从观察到的场景中识别地标、跟踪导航进度以及通过计划调整来适应异常情况。此外，我们还表明，LLM 能够根据路径上的观察和动作生成高质量的导航指令，并根据代理的导航历史绘制准确的自上而下的度量轨迹。尽管使用 NavGPT 执行零样本 R2R 任务的性能仍然低于经过训练的模型，但我们建议采用 LLM 的多模态输入作为视觉导航代理，并应用 LLM 的显式推理来使基于学习的模型受益。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Through comprehensive experiments, we demonstrate NavGPT can explicitly perform high-level planning for navigation, including decomposing instruction into sub-goal, integrating commonsense knowledge relevant to navigation task resolution, identifying landmarks from observed scenes, tracking navigation progress, and adapting to exceptions with plan adjustment.
>
> **中文** — 通过全面的实验，我们证明 NavGPT 可以明确地执行高级导航规划，包括将指令分解为子目标、整合与导航任务分辨率相关的常识知识、从观察到的场景中识别地标、跟踪导航进度以及通过计划调整来适应异常情况。

> **English** — Furthermore, we show that LLMs is capable of generating high-quality navigational instructions from observations and actions along a path, as well as drawing accurate top-down metric trajectory given the agent's navigation history.
>
> **中文** — 此外，我们还表明，LLM 能够根据路径上的观察和动作生成高质量的导航指令，并根据代理的导航历史绘制准确的自上而下的度量轨迹。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：用 LLM 显式描述、分解并推理导航决策。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

模拟器、预定义可导航图和静态扫描会简化真实感知与控制；未见环境得分不能完全代表真实机器人部署能力。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`r2r`、`gpt3`。
- 后续工作：`navillm`。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/GengzeZhou/NavGPT)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：使用官方 simulator、特征文件和评测脚本，分别报告 seen/unseen、SR、SPL 等指标；连续环境还要固定低层控制器。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2305.16986)
- [官方代码仓库](https://github.com/GengzeZhou/NavGPT)
