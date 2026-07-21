# CogACT: A Foundational Vision-Language-Action Model for Synergizing Cognition and Action in Robotic Manipulation

> `cogact` · 2024 · `vla` · `major`

## 标题对照

- **English** — CogACT: A Foundational Vision-Language-Action Model for Synergizing Cognition and Action in Robotic Manipulation
- **中文** — CogACT：用于协同机器人操作中的认知和行动的基础视觉-语言-动作模型

## 一句话定位

用 VLM 负责认知表征、扩散动作头负责连续控制，显式分离语义推理与高频动作生成。

## 研究背景与问题

该工作位于视觉语言动作路线，难点是把互联网语义知识落到具身状态和连续、实时、可执行的控制信号。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Qixiu Li、Yaobo Liang、Zeyu Wang、Lin Luo、Xi Chen、Mozheng Liao、Fangyun Wei、Yu Deng、Sicheng Xu、Yizhong Zhang、Xiaofan Wang、Bei Liu 等。

## 核心方法

从技术脉络看，核心设计可以概括为：用 VLM 负责认知表征、扩散动作头负责连续控制，显式分离语义推理与高频动作生成。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — In this paper, we present a new advanced VLA architecture derived from VLM.
>
> **中文** — 在本文中，我们提出了一种源自 VLM 的新的高级 VLA 架构。

> **English** — Unlike previous works that directly repurpose VLM for action prediction by simple action quantization, we propose a omponentized VLA architecture that has a specialized action module conditioned on VLM output.
>
> **中文** — 与之前通过简单动作量化直接将 VLM 重新用于动作预测的工作不同，我们提出了一种组件化的 VLA 架构，该架构具有以 VLM 输出为条件的专门动作模块。

> **English** — We also conduct comprehensive experiments and ablation studies to evaluate the efficacy of our models with varied designs.
>
> **中文** — 我们还进行全面的实验和消融研究，以评估我们具有不同设计的模型的功效。

### 论文摘要（英文原文）

> The advancement of large Vision-Language-Action (VLA) models has significantly improved robotic manipulation in terms of language-guided task execution and generalization to unseen scenarios. While existing VLAs adapted from pretrained large Vision-Language-Models (VLM) have demonstrated promising generalizability, their task performance is still unsatisfactory as indicated by the low tasks success rates in different environments. In this paper, we present a new advanced VLA architecture derived from VLM. Unlike previous works that directly repurpose VLM for action prediction by simple action quantization, we propose a omponentized VLA architecture that has a specialized action module conditioned on VLM output. We systematically study the design of the action module and demonstrates the strong performance enhancement with diffusion action transformers for action sequence modeling, as well as their favorable scaling behaviors. We also conduct comprehensive experiments and ablation studies to evaluate the efficacy of our models with varied designs. The evaluation on 5 robot embodiments in simulation and real work shows that our model not only significantly surpasses existing VLAs in task performance and but also exhibits remarkable adaptation to new robots and generalization to unseen objects and backgrounds. It exceeds the average success rates of OpenVLA which has similar model size (7B) with ours by over 35% in simulated evaluation and 55% in real robot experiments. It also outperforms the large RT-2-X model (55B) by 18% absolute success rates in simulation. Code and models can be found on our project page (https://cogact.github.io/).

### 论文摘要（中文翻译）

> 大型视觉-语言-动作（VLA）模型的进步在语言引导的任务执行和对未见过的场景的泛化方面显着改善了机器人操作。虽然现有的改编自预训练大型视觉语言模型（VLM）的 VLA 已表现出良好的通用性，但它们的任务性能仍然不能令人满意，不同环境中的任务成功率较低。在本文中，我们提出了一种源自 VLM 的新的高级 VLA 架构。与之前通过简单动作量化直接将 VLM 重新用于动作预测的工作不同，我们提出了一种组件化的 VLA 架构，该架构具有以 VLM 输出为条件的专门动作模块。我们系统地研究了动作模块的设计，并展示了用于动作序列建模的扩散动作变压器的强大性能增强，以及它们有利的缩放行为。我们还进行全面的实验和消融研究，以评估我们具有不同设计的模型的功效。对 5 个机器人实例在仿真和实际工作中的评估表明，我们的模型不仅在任务性能上显着超越了现有的 VLA，而且还表现出对新机器人的显着适应以及对看不见的物体和背景的泛化能力。它在模拟评估中比与我们的模型大小（7B）相似的 OpenVLA 的平均成功率高出 35% 以上，在真实机器人实验中高出 55% 以上。它还比大型 RT-2-X 模型 (55B) 的模拟绝对成功率高出 18%。代码和模型可以在我们的项目页面（https://cogact.github.io/）上找到。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — The advancement of large Vision-Language-Action (VLA) models has significantly improved robotic manipulation in terms of language-guided task execution and generalization to unseen scenarios.
>
> **中文** — 大型视觉-语言-动作（VLA）模型的进步在语言引导的任务执行和对未见过的场景的泛化方面显着改善了机器人操作。

> **English** — The evaluation on 5 robot embodiments in simulation and real work shows that our model not only significantly surpasses existing VLAs in task performance and but also exhibits remarkable adaptation to new robots and generalization to unseen objects and backgrounds.
>
> **中文** — 对 5 个机器人实例在仿真和实际工作中的评估表明，我们的模型不仅在任务性能上显着超越了现有的 VLA，而且还表现出对新机器人的显着适应以及对看不见的物体和背景的泛化能力。

> **English** — It also outperforms the large RT-2-X model (55B) by 18% absolute success rates in simulation.
>
> **中文** — 它还比大型 RT-2-X 模型 (55B) 的模拟绝对成功率高出 18%。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：用 VLM 负责认知表征、扩散动作头负责连续控制，显式分离语义推理与高频动作生成。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

机器人数据规模远小于网络数据，动作空间又依赖硬件；跨形态迁移、闭环安全、时延与失败恢复仍是主要边界。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`rt2`、`diffusionpolicy`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/microsoft/CogACT)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：记录机器人本体、相机标定、控制频率、动作表示、动作块长度和数据混合比例；离线指标不能替代真实闭环成功率。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2411.19650)
- [官方代码仓库](https://github.com/microsoft/CogACT)
