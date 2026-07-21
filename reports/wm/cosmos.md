# Cosmos World Foundation Model Platform for Physical AI

> `cosmos` · 2025 · `wm` · `major`

## 标题对照

- **English** — Cosmos World Foundation Model Platform for Physical AI
- **中文** — 物理人工智能的 Cosmos World 基础模型平台

## 一句话定位

开放视频世界基础模型与物理数据管线，服务机器人和自动驾驶。

## 研究背景与问题

该工作位于世界模型路线，通过学习环境动力学支持预测、规划、策略学习或交互式生成；模型误差累积是共同风险。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者： NVIDIA、 :、Niket Agarwal、Arslan Ali、Maciej Bala、Yogesh Balaji、Erik Barker、Tiffany Cai、Prithvijit Chattopadhyay、Yongxin Chen、Yin Cui、Yifan Ding 等。

## 核心方法

从技术脉络看，核心设计可以概括为：开放视频世界基础模型与物理数据管线，服务机器人和自动驾驶。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — In this paper, we present the Cosmos World Foundation Model Platform to help developers build customized world models for their Physical AI setups.
>
> **中文** — 在本文中，我们提出了 Cosmos World 基础模型平台，以帮助开发人员为其物理 AI 设置构建定制的世界模型。

> **English** — To help Physical AI builders solve the most critical problems of our society, we make Cosmos open-source and our models open-weight with permissive licenses available via https://github.com/nvidia-cosmos/cosmos-predict1.
>
> **中文** — 为了帮助物理人工智能构建者解决我们社会最关键的问题，我们将 Cosmos 开源，并将我们的模型开放权重，并通过 https://github.com/nvidia-cosmos/cosmos-predict1 提供许可。

### 论文摘要（英文原文）

> Physical AI needs to be trained digitally first. It needs a digital twin of itself, the policy model, and a digital twin of the world, the world model. In this paper, we present the Cosmos World Foundation Model Platform to help developers build customized world models for their Physical AI setups. We position a world foundation model as a general-purpose world model that can be fine-tuned into customized world models for downstream applications. Our platform covers a video curation pipeline, pre-trained world foundation models, examples of post-training of pre-trained world foundation models, and video tokenizers. To help Physical AI builders solve the most critical problems of our society, we make Cosmos open-source and our models open-weight with permissive licenses available via https://github.com/nvidia-cosmos/cosmos-predict1.

### 论文摘要（中文翻译）

> 物理人工智能首先需要进行数字化训练。它需要自身的数字孪生，即政策模型，以及世界的数字孪生，即世界模型。在本文中，我们提出了 Cosmos World 基础模型平台，以帮助开发人员为其物理 AI 设置构建定制的世界模型。我们将世界基础模型定位为通用世界模型，可以微调为下游应用程序的定制世界模型。我们的平台涵盖视频管理管道、预训练的世界基础模型、预训练的世界基础模型的后训练示例以及视频标记器。为了帮助物理人工智能构建者解决我们社会最关键的问题，我们将 Cosmos 开源，并将我们的模型开放权重，并通过 https://github.com/nvidia-cosmos/cosmos-predict1 提供许可。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Our platform covers a video curation pipeline, pre-trained world foundation models, examples of post-training of pre-trained world foundation models, and video tokenizers.
>
> **中文** — 我们的平台涵盖视频管理管道、预训练的世界基础模型、预训练的世界基础模型的后训练示例以及视频标记器。

> **English** — To help Physical AI builders solve the most critical problems of our society, we make Cosmos open-source and our models open-weight with permissive licenses available via https://github.com/nvidia-cosmos/cosmos-predict1.
>
> **中文** — 为了帮助物理人工智能构建者解决我们社会最关键的问题，我们将 Cosmos 开源，并将我们的模型开放权重，并通过 https://github.com/nvidia-cosmos/cosmos-predict1 提供许可。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：开放视频世界基础模型与物理数据管线，服务机器人和自动驾驶。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

多步生成会放大微小模型误差，视觉逼真也不保证动力学正确；规划收益必须在闭环干预和分布外状态中验证。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`videopred`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/NVIDIA/Cosmos)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：同时报告单步预测、多步 rollout、规划回报与真实环境样本量；用闭环干预检查模型是否学到动作相关动力学。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2501.03575)
- [官方代码仓库](https://github.com/NVIDIA/Cosmos)
