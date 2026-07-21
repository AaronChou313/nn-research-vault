# Continuous 3D Perception Model with Persistent State

> `cut3r` · 2025 · `map` · `milestone`

## 标题对照

- **English** — Continuous 3D Perception Model with Persistent State
- **中文** — 具有持久状态的连续 3D 感知模型

## 一句话定位

以持续更新的隐状态把逐帧观测接入统一三维坐标系，使前馈几何模型能够流式处理任意长度视频，并同时预测点图、相机和轨迹。

## 研究背景与问题

该工作位于三维重建与地图路线，研究如何从多视图或视频恢复几何、外观、相机轨迹和可供语言或行动使用的空间记忆。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Qianqian Wang、Yifei Zhang、Aleksander Holynski、Alexei A. Efros、Angjoo Kanazawa。

## 核心方法

从技术脉络看，核心设计可以概括为：以持续更新的隐状态把逐帧观测接入统一三维坐标系，使前馈几何模型能够流式处理任意长度视频，并同时预测点图、相机和轨迹。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — We present a unified framework capable of solving a broad range of 3D tasks.
>
> **中文** — 我们提出了一个能够解决广泛的 3D 任务的统一框架。

> **English** — Our model, called CUT3R (Continuous Updating Transformer for 3D Reconstruction), captures rich priors of real-world scenes: not only can it predict accurate pointmaps from image observations, but it can also infer unseen regions of the scene by probing at virtual, unobserved views.
>
> **中文** — 我们的模型称为 CUT3R（用于 3D 重建的连续更新变压器），捕获了现实世界场景的丰富先验：它不仅可以根据图像观察预测准确的点图，而且还可以通过探测虚拟的、未观察到的视图来推断场景中未见的区域。

> **English** — Our method is simple yet highly flexible, naturally accepting varying lengths of images that may be either video streams or unordered photo collections, containing both static and dynamic content.
>
> **中文** — 我们的方法简单但高度灵活，自然接受不同长度的图像，这些图像可以是视频流或无序照片集，包含静态和动态内容。

### 论文摘要（英文原文）

> We present a unified framework capable of solving a broad range of 3D tasks. Our approach features a stateful recurrent model that continuously updates its state representation with each new observation. Given a stream of images, this evolving state can be used to generate metric-scale pointmaps (per-pixel 3D points) for each new input in an online fashion. These pointmaps reside within a common coordinate system, and can be accumulated into a coherent, dense scene reconstruction that updates as new images arrive. Our model, called CUT3R (Continuous Updating Transformer for 3D Reconstruction), captures rich priors of real-world scenes: not only can it predict accurate pointmaps from image observations, but it can also infer unseen regions of the scene by probing at virtual, unobserved views. Our method is simple yet highly flexible, naturally accepting varying lengths of images that may be either video streams or unordered photo collections, containing both static and dynamic content. We evaluate our method on various 3D/4D tasks and demonstrate competitive or state-of-the-art performance in each. Project Page: https://cut3r.github.io/

### 论文摘要（中文翻译）

> 我们提出了一个能够解决广泛的 3D 任务的统一框架。我们的方法具有一个有状态的循环模型，该模型会根据每个新的观察不断更新其状态表示。给定图像流，这种不断发展的状态可用于以在线方式为每个新输入生成公制尺度点图（每像素 3D 点）。这些点图驻留在一个公共坐标系中，并且可以累积成连贯的、密集的场景重建，并随着新图像的到达而更新。我们的模型称为 CUT3R（用于 3D 重建的连续更新变压器），捕获了现实世界场景的丰富先验：它不仅可以根据图像观察预测准确的点图，而且还可以通过探测虚拟的、未观察到的视图来推断场景中未见的区域。我们的方法简单但高度灵活，自然接受不同长度的图像，这些图像可以是视频流或无序照片集，包含静态和动态内容。我们在各种 3D/4D 任务上评估我们的方法，并在每个任务中展示有竞争力或最先进的性能。项目页面：https://cut3r.github.io/

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — We evaluate our method on various 3D/4D tasks and demonstrate competitive or state-of-the-art performance in each.
>
> **中文** — 我们在各种 3D/4D 任务上评估我们的方法，并在每个任务中展示有竞争力或最先进的性能。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：以持续更新的隐状态把逐帧观测接入统一三维坐标系，使前馈几何模型能够流式处理任意长度视频，并同时预测点图、相机和轨迹。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `milestone`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

高质量渲染不等于几何、位姿或语义均正确；遮挡、动态物体、长序列漂移、内存增长和跨场景泛化必须分别评估。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`dust3r`、`transformer`。
- 后续工作：`lingbotmap`。
- 分类：`milestone`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/CUT3R/CUT3R)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：固定相机标定、输入分辨率、场景划分和评测轨迹；分别报告位姿、深度/几何、渲染质量、速度、显存与地图增长，不能只展示最佳可视化。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2501.12387)
- [官方代码仓库](https://github.com/CUT3R/CUT3R)
