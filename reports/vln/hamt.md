# History Aware Multimodal Transformer for Vision-and-Language Navigation

> `hamt` · 2022 · `vln` · `major`

## 标题对照

- **English** — History Aware Multimodal Transformer for Vision-and-Language Navigation
- **中文** — 用于视觉和语言导航的历史感知多模态变压器

## 一句话定位

层次化建模单步、全景与轨迹历史。

## 研究背景与问题

该工作位于视觉语言导航路线，必须把自然语言指令、第一视角观测、空间记忆和序列动作闭环起来。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Shizhe Chen、Pierre-Louis Guhur、Cordelia Schmid、Ivan Laptev。

## 核心方法

从技术脉络看，核心设计可以概括为：层次化建模单步、全景与轨迹历史。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — Instead, we introduce a History Aware Multimodal Transformer (HAMT) to incorporate a long-horizon history into multimodal decision making.
>
> **中文** — 相反，我们引入了历史感知多模态变压器（HAMT），将长期历史纳入多模态决策中。

### 论文摘要（英文原文）

> Vision-and-language navigation (VLN) aims to build autonomous visual agents that follow instructions and navigate in real scenes. To remember previously visited locations and actions taken, most approaches to VLN implement memory using recurrent states. Instead, we introduce a History Aware Multimodal Transformer (HAMT) to incorporate a long-horizon history into multimodal decision making. HAMT efficiently encodes all the past panoramic observations via a hierarchical vision transformer (ViT), which first encodes individual images with ViT, then models spatial relation between images in a panoramic observation and finally takes into account temporal relation between panoramas in the history. It, then, jointly combines text, history and current observation to predict the next action. We first train HAMT end-to-end using several proxy tasks including single step action prediction and spatial relation prediction, and then use reinforcement learning to further improve the navigation policy. HAMT achieves new state of the art on a broad range of VLN tasks, including VLN with fine-grained instructions (R2R, RxR), high-level instructions (R2R-Last, REVERIE), dialogs (CVDN) as well as long-horizon VLN (R4R, R2R-Back). We demonstrate HAMT to be particularly effective for navigation tasks with longer trajectories.

### 论文摘要（中文翻译）

> 视觉和语言导航（VLN）旨在构建能够遵循指令并在真实场景中导航的自主视觉代理。为了记住以前访问过的位置和采取的操作，大多数 VLN 方法都使用循环状态来实现内存。相反，我们引入了历史感知多模态变压器（HAMT），将长期历史纳入多模态决策中。 HAMT 通过分层视觉变换器 (ViT) 对所有过去的全景观测进行有效编码，该变换器首先使用 ViT 对单个图像进行编码，然后对全景观测中图像之间的空间关系进行建模，最后考虑历史中全景图之间的时间关系。然后，它联合结合文本、历史和当前观察来预测下一步行动。我们首先使用包括单步动作预测和空间关系预测在内的多个代理任务来端到端地训练 HAMT，然后使用强化学习来进一步改进导航策略。 HAMT 在广泛的 VLN 任务上实现了新的技术水平，包括具有细粒度指令（R2R、RxR）、高级指令（R2R-Last、REVERIE）、对话框（CVDN）以及长范围 VLN（R4R、R2R-Back）的 VLN。我们证明 HAMT 对于较长轨迹的导航任务特别有效。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — We first train HAMT end-to-end using several proxy tasks including single step action prediction and spatial relation prediction, and then use reinforcement learning to further improve the navigation policy.
>
> **中文** — 我们首先使用包括单步动作预测和空间关系预测在内的多个代理任务来端到端地训练 HAMT，然后使用强化学习来进一步改进导航策略。

> **English** — HAMT achieves new state of the art on a broad range of VLN tasks, including VLN with fine-grained instructions (R2R, RxR), high-level instructions (R2R-Last, REVERIE), dialogs (CVDN) as well as long-horizon VLN (R4R, R2R-Back).
>
> **中文** — HAMT 在广泛的 VLN 任务上实现了新的技术水平，包括具有细粒度指令（R2R、RxR）、高级指令（R2R-Last、REVERIE）、对话框（CVDN）以及长范围 VLN（R4R、R2R-Back）的 VLN。

> **English** — We demonstrate HAMT to be particularly effective for navigation tasks with longer trajectories.
>
> **中文** — 我们证明 HAMT 对于较长轨迹的导航任务特别有效。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：层次化建模单步、全景与轨迹历史。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

模拟器、预定义可导航图和静态扫描会简化真实感知与控制；未见环境得分不能完全代表真实机器人部署能力。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`r2r`。
- 后续工作：`duet`、`bevbert`。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/cshizhe/VLN-HAMT)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：使用官方 simulator、特征文件和评测脚本，分别报告 seen/unseen、SR、SPL 等指标；连续环境还要固定低层控制器。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2110.13309)
- [官方代码仓库](https://github.com/cshizhe/VLN-HAMT)
