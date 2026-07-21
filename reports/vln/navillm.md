# Towards Learning a Generalist Model for Embodied Navigation

> `navillm` · 2024 · `vln` · `major`

## 标题对照

- **English** — Towards Learning a Generalist Model for Embodied Navigation
- **中文** — 学习具体化导航的通才模型

## 一句话定位

以统一语言接口和多任务指令微调覆盖对象目标、图像目标与语言指令导航，代表导航基础模型路线。

## 研究背景与问题

该工作位于视觉语言导航路线，必须把自然语言指令、第一视角观测、空间记忆和序列动作闭环起来。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Duo Zheng、Shijia Huang、Lin Zhao、Yiwu Zhong、Liwei Wang。

## 核心方法

从技术脉络看，核心设计可以概括为：以统一语言接口和多任务指令微调覆盖对象目标、图像目标与语言指令导航，代表导航基础模型路线。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — Drawing on this, we propose the first generalist model for embodied navigation, NaviLLM.
>
> **中文** — 以此为基础，我们提出了第一个实体导航通用模型 NaviLLM。

> **English** — We conduct extensive experiments to evaluate the performance and generalizability of our model.
>
> **中文** — 我们进行了大量的实验来评估我们模型的性能和通用性。

> **English** — Moreover, our model also demonstrates strong generalizability and presents impressive results on unseen tasks, e.g., embodied question answering and 3D captioning.
>
> **中文** — 此外，我们的模型还表现出很强的通用性，并在看不见的任务上呈现出令人印象深刻的结果，例如，具体问题回答和 3D 字幕。

### 论文摘要（英文原文）

> Building a generalist agent that can interact with the world is the intriguing target of AI systems, thus spurring the research for embodied navigation, where an agent is required to navigate according to instructions or respond to queries. Despite the major progress attained, previous works primarily focus on task-specific agents and lack generalizability to unseen scenarios. Recently, LLMs have presented remarkable capabilities across various fields, and provided a promising opportunity for embodied navigation. Drawing on this, we propose the first generalist model for embodied navigation, NaviLLM. It adapts LLMs to embodied navigation by introducing schema-based instruction. The schema-based instruction flexibly casts various tasks into generation problems, thereby unifying a wide range of tasks. This approach allows us to integrate diverse data sources from various datasets into the training, equipping NaviLLM with a wide range of capabilities required by embodied navigation. We conduct extensive experiments to evaluate the performance and generalizability of our model. The experimental results demonstrate that our unified model achieves state-of-the-art performance on CVDN, SOON, and ScanQA. Specifically, it surpasses the previous stats-of-the-art method by a significant margin of 29% in goal progress on CVDN. Moreover, our model also demonstrates strong generalizability and presents impressive results on unseen tasks, e.g., embodied question answering and 3D captioning.

### 论文摘要（中文翻译）

> 构建一个可以与世界交互的多面手智能体是人工智能系统的有趣目标，从而刺激了对实体导航的研究，其中智能体需要根据指令进行导航或响应查询。尽管取得了重大进展，但以前的工作主要集中在特定于任务的代理上，缺乏对未见过的场景的概括性。最近，法学硕士在各个领域展现了卓越的能力，并为体现导航提供了有前途的机会。以此为基础，我们提出了第一个实体导航通用模型 NaviLLM。它通过引入基于模式的教学使法学硕士适应具体导航。基于模式的指令灵活地将各种任务转化为生成问题，从而统一了广泛的任务。这种方法使我们能够将来自不同数据集的不同数据源集成到训练中，为 NaviLLM 配备体现导航所需的广泛功能。我们进行了大量的实验来评估我们模型的性能和通用性。实验结果表明，我们的统一模型在 CVDN、SOON 和 ScanQA 上实现了最先进的性能。具体来说，它在 CVDN 上的目标进度显着超过了之前最先进的统计方法 29%。此外，我们的模型还表现出很强的通用性，并在看不见的任务上呈现出令人印象深刻的结果，例如，具体问题回答和 3D 字幕。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — The experimental results demonstrate that our unified model achieves state-of-the-art performance on CVDN, SOON, and ScanQA.
>
> **中文** — 实验结果表明，我们的统一模型在 CVDN、SOON 和 ScanQA 上实现了最先进的性能。

> **English** — Specifically, it surpasses the previous stats-of-the-art method by a significant margin of 29% in goal progress on CVDN.
>
> **中文** — 具体来说，它在 CVDN 上的目标进度显着超过了之前最先进的统计方法 29%。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：以统一语言接口和多任务指令微调覆盖对象目标、图像目标与语言指令导航，代表导航基础模型路线。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

模拟器、预定义可导航图和静态扫描会简化真实感知与控制；未见环境得分不能完全代表真实机器人部署能力。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`navgpt`、`vlnce`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/zd11024/NaviLLM)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：使用官方 simulator、特征文件和评测脚本，分别报告 seen/unseen、SR、SPL 等指标；连续环境还要固定低层控制器。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2312.02010)
- [官方代码仓库](https://github.com/zd11024/NaviLLM)
