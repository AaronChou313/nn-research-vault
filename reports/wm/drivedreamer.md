# DriveDreamer: Towards Real-world-driven World Models for Autonomous Driving

> `drivedreamer` · 2023 · `wm` · `major`

## 标题对照

- **English** — DriveDreamer: Towards Real-world-driven World Models for Autonomous Driving
- **中文** — DriveDreamer：迈向现实世界驱动的自动驾驶世界模型

## 一句话定位

把地图、3D 框和驾驶动作纳入可控视频生成。

## 研究背景与问题

该工作位于世界模型路线，通过学习环境动力学支持预测、规划、策略学习或交互式生成；模型误差累积是共同风险。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Xiaofeng Wang、Zheng Zhu、Guan Huang、Xinze Chen、Jiagang Zhu、Jiwen Lu。

## 核心方法

从技术脉络看，核心设计可以概括为：把地图、3D 框和驾驶动作纳入可控视频生成。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — Therefore, we introduce DriveDreamer, a pioneering world model entirely derived from real-world driving scenarios.
>
> **中文** — 因此，我们推出了 DriveDreamer，这是一个完全源自现实世界驾驶场景的开创性世界模型。

> **English** — Regarding that modeling the world in intricate driving scenes entails an overwhelming search space, we propose harnessing the powerful diffusion model to construct a comprehensive representation of the complex environment.
>
> **中文** — 鉴于在复杂的驾驶场景中对世界进行建模需要巨大的搜索空间，我们建议利用强大的扩散模型来构建复杂环境的全面表示。

> **English** — Furthermore, we introduce a two-stage training pipeline.
>
> **中文** — 此外，我们引入了两阶段训练管道。

### 论文摘要（英文原文）

> World models, especially in autonomous driving, are trending and drawing extensive attention due to their capacity for comprehending driving environments. The established world model holds immense potential for the generation of high-quality driving videos, and driving policies for safe maneuvering. However, a critical limitation in relevant research lies in its predominant focus on gaming environments or simulated settings, thereby lacking the representation of real-world driving scenarios. Therefore, we introduce DriveDreamer, a pioneering world model entirely derived from real-world driving scenarios. Regarding that modeling the world in intricate driving scenes entails an overwhelming search space, we propose harnessing the powerful diffusion model to construct a comprehensive representation of the complex environment. Furthermore, we introduce a two-stage training pipeline. In the initial phase, DriveDreamer acquires a deep understanding of structured traffic constraints, while the subsequent stage equips it with the ability to anticipate future states. The proposed DriveDreamer is the first world model established from real-world driving scenarios. We instantiate DriveDreamer on the challenging nuScenes benchmark, and extensive experiments verify that DriveDreamer empowers precise, controllable video generation that faithfully captures the structural constraints of real-world traffic scenarios. Additionally, DriveDreamer enables the generation of realistic and reasonable driving policies, opening avenues for interaction and practical applications.

### 论文摘要（中文翻译）

> 世界模型，尤其是自动驾驶领域的模型，由于其理解驾驶环境的能力而成为趋势并受到广泛关注。已建立的世界模型在生成高质量驾驶视频和安全操纵的驾驶政策方面具有巨大的潜力。然而，相关研究的一个关键局限性在于其主要关注游戏环境或模拟设置，从而缺乏对现实世界驾驶场景的表征。因此，我们推出了 DriveDreamer，这是一个完全源自现实世界驾驶场景的开创性世界模型。鉴于在复杂的驾驶场景中对世界进行建模需要巨大的搜索空间，我们建议利用强大的扩散模型来构建复杂环境的全面表示。此外，我们引入了两阶段训练管道。在初始阶段，DriveDreamer 深入了解结构化交通约束，而后续阶段则使其具备预测未来状态的能力。拟议的 DriveDreamer 是第一个根据真实驾驶场景建立的世界模型。我们在具有挑战性的 nuScenes 基准上实例化 DriveDreamer，并进行大量实验验证 DriveDreamer 能够生成精确、可控的视频，忠实地捕捉现实世界交通场景的结构约束。此外，DriveDreamer 还能够生成现实合理的驾驶策略，为交互和实际应用开辟了途径。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — We instantiate DriveDreamer on the challenging nuScenes benchmark, and extensive experiments verify that DriveDreamer empowers precise, controllable video generation that faithfully captures the structural constraints of real-world traffic scenarios.
>
> **中文** — 我们在具有挑战性的 nuScenes 基准上实例化 DriveDreamer，并进行大量实验验证 DriveDreamer 能够生成精确、可控的视频，忠实地捕捉现实世界交通场景的结构约束。

> **English** — Additionally, DriveDreamer enables the generation of realistic and reasonable driving policies, opening avenues for interaction and practical applications.
>
> **中文** — 此外，DriveDreamer 还能够生成现实合理的驾驶策略，为交互和实际应用开辟了途径。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：把地图、3D 框和驾驶动作纳入可控视频生成。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

多步生成会放大微小模型误差，视觉逼真也不保证动力学正确；规划收益必须在闭环干预和分布外状态中验证。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`videopred`。
- 后续工作：`unisim`。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/JeffWang987/DriveDreamer)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：同时报告单步预测、多步 rollout、规划回报与真实环境样本量；用闭环干预检查模型是否学到动作相关动力学。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2309.09777)
- [官方代码仓库](https://github.com/JeffWang987/DriveDreamer)
