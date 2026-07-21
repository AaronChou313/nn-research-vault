# V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning

> `vjepa2` · 2025 · `wm` · `major`

## 标题对照

- **English** — V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning
- **中文** — V-JEPA 2：自我监督视频模型实现理解、预测和规划

## 一句话定位

在大规模视频潜表示预测基础上加入动作条件化世界模型，并展示少量机器人数据下的理解、预测和规划迁移。

## 研究背景与问题

该工作位于世界模型路线，通过学习环境动力学支持预测、规划、策略学习或交互式生成；模型误差累积是共同风险。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Mido Assran、Adrien Bardes、David Fan、Quentin Garrido、Russell Howes、 Mojtaba、 Komeili、Matthew Muckley、Ammar Rizvi、Claire Roberts、Koustuv Sinha、Artem Zholus 等。

## 核心方法

从技术脉络看，核心设计可以概括为：在大规模视频潜表示预测基础上加入动作条件化世界模型，并展示少量机器人数据下的理解、预测和规划迁移。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — This paper explores a self-supervised approach that combines internet-scale video data with a small amount of interaction data (robot trajectories), to develop models capable of understanding, predicting, and planning in the physical world.
>
> **中文** — 本文探索了一种自我监督的方法，将互联网规模的视频数据与少量交互数据（机器人轨迹）相结合，以开发能够理解、预测和规划物理世界的模型。

> **English** — We first pre-train an action-free joint-embedding-predictive architecture, V-JEPA 2, on a video and image dataset comprising over 1 million hours of internet video.
>
> **中文** — 我们首先在包含超过 100 万小时互联网视频的视频和图像数据集上预训练无动作联合嵌入预测架构 V-JEPA 2。

### 论文摘要（英文原文）

> A major challenge for modern AI is to learn to understand the world and learn to act largely by observation. This paper explores a self-supervised approach that combines internet-scale video data with a small amount of interaction data (robot trajectories), to develop models capable of understanding, predicting, and planning in the physical world. We first pre-train an action-free joint-embedding-predictive architecture, V-JEPA 2, on a video and image dataset comprising over 1 million hours of internet video. V-JEPA 2 achieves strong performance on motion understanding (77.3 top-1 accuracy on Something-Something v2) and state-of-the-art performance on human action anticipation (39.7 recall-at-5 on Epic-Kitchens-100) surpassing previous task-specific models. Additionally, after aligning V-JEPA 2 with a large language model, we demonstrate state-of-the-art performance on multiple video question-answering tasks at the 8 billion parameter scale (e.g., 84.0 on PerceptionTest, 76.9 on TempCompass). Finally, we show how self-supervised learning can be applied to robotic planning tasks by post-training a latent action-conditioned world model, V-JEPA 2-AC, using less than 62 hours of unlabeled robot videos from the Droid dataset. We deploy V-JEPA 2-AC zero-shot on Franka arms in two different labs and enable picking and placing of objects using planning with image goals. Notably, this is achieved without collecting any data from the robots in these environments, and without any task-specific training or reward. This work demonstrates how self-supervised learning from web-scale data and a small amount of robot interaction data can yield a world model capable of planning in the physical world.

### 论文摘要（中文翻译）

> 现代人工智能的一个主要挑战是学会理解世界并学会主要通过观察来采取行动。本文探索了一种自我监督的方法，将互联网规模的视频数据与少量交互数据（机器人轨迹）相结合，以开发能够理解、预测和规划物理世界的模型。我们首先在包含超过 100 万小时互联网视频的视频和图像数据集上预训练无动作联合嵌入预测架构 V-JEPA 2。 V-JEPA 2 在运动理解方面取得了优异的性能（在 Something-Something v2 上达到了 77.3 的 top-1 准确率），在人类动作预期方面达到了最先进的性能（在 Epic-Kitchens-100 上达到了 39.7 的召回率 5），超越了之前的特定任务模型。此外，在将 V-JEPA 2 与大型语言模型对齐后，我们在 80 亿参数规模的多个视频问答任务上展示了最先进的性能（例如，PerceptionTest 上为 84.0，TempCompass 上为 76.9）。最后，我们展示了如何通过使用 Droid 数据集中不到 62 小时的未标记机器人视频对潜在动作条件世界模型 V-JEPA 2-AC 进行后训练，将自监督学习应用于机器人规划任务。我们在两个不同实验室的 Franka 手臂上部署 V-JEPA 2-AC 零射击，并使用具有图像目标的规划来拾取和放置物体。值得注意的是，这是在没有从这些环境中的机器人收集任何数据的情况下实现的，也没有任何特定于任务的培训或奖励。这项工作展示了如何从网络规模的数据和少量的机器人交互数据中进行自我监督学习，从而产生能够在物理世界中进行规划的世界模型。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — V-JEPA 2 achieves strong performance on motion understanding (77.3 top-1 accuracy on Something-Something v2) and state-of-the-art performance on human action anticipation (39.7 recall-at-5 on Epic-Kitchens-100) surpassing previous task-specific models.
>
> **中文** — V-JEPA 2 在运动理解方面取得了优异的性能（在 Something-Something v2 上达到了 77.3 的 top-1 准确率），在人类动作预期方面达到了最先进的性能（在 Epic-Kitchens-100 上达到了 39.7 的召回率 5），超越了之前的特定任务模型。

> **English** — Additionally, after aligning V-JEPA 2 with a large language model, we demonstrate state-of-the-art performance on multiple video question-answering tasks at the 8 billion parameter scale (e.g., 84.0 on PerceptionTest, 76.9 on TempCompass).
>
> **中文** — 此外，在将 V-JEPA 2 与大型语言模型对齐后，我们在 80 亿参数规模的多个视频问答任务上展示了最先进的性能（例如，PerceptionTest 上为 84.0，TempCompass 上为 76.9）。

> **English** — Finally, we show how self-supervised learning can be applied to robotic planning tasks by post-training a latent action-conditioned world model, V-JEPA 2-AC, using less than 62 hours of unlabeled robot videos from the Droid dataset.
>
> **中文** — 最后，我们展示了如何通过使用 Droid 数据集中不到 62 小时的未标记机器人视频对潜在动作条件世界模型 V-JEPA 2-AC 进行后训练，将自监督学习应用于机器人规划任务。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：在大规模视频潜表示预测基础上加入动作条件化世界模型，并展示少量机器人数据下的理解、预测和规划迁移。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

多步生成会放大微小模型误差，视觉逼真也不保证动力学正确；规划收益必须在闭环干预和分布外状态中验证。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`vjepa`、`tdmpc`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/facebookresearch/vjepa2)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：同时报告单步预测、多步 rollout、规划回报与真实环境样本量；用闭环干预检查模型是否学到动作相关动力学。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2506.09985)
- [官方代码仓库](https://github.com/facebookresearch/vjepa2)
