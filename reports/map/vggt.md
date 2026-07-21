# VGGT: Visual Geometry Grounded Transformer

> `vggt` · 2025 · `map` · `milestone`

## 标题对照

- **English** — VGGT: Visual Geometry Grounded Transformer
- **中文** — VGGT：视觉几何接地变压器

## 一句话定位

用一个前馈 Transformer 从一组或一段图像联合预测相机、深度、点图与跟踪，推动通用三维视觉从任务专用优化转向大规模预训练几何模型。

## 研究背景与问题

该工作位于三维重建与地图路线，研究如何从多视图或视频恢复几何、外观、相机轨迹和可供语言或行动使用的空间记忆。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Jianyuan Wang、Minghao Chen、Nikita Karaev、Andrea Vedaldi、Christian Rupprecht、David Novotny。

## 核心方法

从技术脉络看，核心设计可以概括为：用一个前馈 Transformer 从一组或一段图像联合预测相机、深度、点图与跟踪，推动通用三维视觉从任务专用优化转向大规模预训练几何模型。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — We present VGGT, a feed-forward neural network that directly infers all key 3D attributes of a scene, including camera parameters, point maps, depth maps, and 3D point tracks, from one, a few, or hundreds of its views.
>
> **中文** — 我们提出了 VGGT，这是一种前馈神经网络，可以从一个、几个或数百个视图中直接推断场景的所有关键 3D 属性，包括相机参数、点图、深度图和 3D 点轨迹。

### 论文摘要（英文原文）

> We present VGGT, a feed-forward neural network that directly infers all key 3D attributes of a scene, including camera parameters, point maps, depth maps, and 3D point tracks, from one, a few, or hundreds of its views. This approach is a step forward in 3D computer vision, where models have typically been constrained to and specialized for single tasks. It is also simple and efficient, reconstructing images in under one second, and still outperforming alternatives that require post-processing with visual geometry optimization techniques. The network achieves state-of-the-art results in multiple 3D tasks, including camera parameter estimation, multi-view depth estimation, dense point cloud reconstruction, and 3D point tracking. We also show that using pretrained VGGT as a feature backbone significantly enhances downstream tasks, such as non-rigid point tracking and feed-forward novel view synthesis. Code and models are publicly available at https://github.com/facebookresearch/vggt.

### 论文摘要（中文翻译）

> 我们提出了 VGGT，这是一种前馈神经网络，可以从一个、几个或数百个视图中直接推断场景的所有关键 3D 属性，包括相机参数、点图、深度图和 3D 点轨迹。这种方法是 3D 计算机视觉领域向前迈出的一步，其中模型通常仅限于并专门用于单一任务。它也简单而高效，可以在一秒内重建图像，并且仍然优于需要使用视觉几何优化技术进行后处理的替代方案。该网络在多个 3D 任务中取得了最先进的结果，包括相机参数估计、多视图深度估计、密集点云重建和 3D 点跟踪。我们还表明，使用预训练的 VGGT 作为特征主干可以显着增强下游任务，例如非刚性点跟踪和前馈新视图合成。代码和模型可在 https://github.com/facebookresearch/vggt 上公开获取。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — It is also simple and efficient, reconstructing images in under one second, and still outperforming alternatives that require post-processing with visual geometry optimization techniques.
>
> **中文** — 它也简单而高效，可以在一秒内重建图像，并且仍然优于需要使用视觉几何优化技术进行后处理的替代方案。

> **English** — The network achieves state-of-the-art results in multiple 3D tasks, including camera parameter estimation, multi-view depth estimation, dense point cloud reconstruction, and 3D point tracking.
>
> **中文** — 该网络在多个 3D 任务中取得了最先进的结果，包括相机参数估计、多视图深度估计、密集点云重建和 3D 点跟踪。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：用一个前馈 Transformer 从一组或一段图像联合预测相机、深度、点图与跟踪，推动通用三维视觉从任务专用优化转向大规模预训练几何模型。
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

- 代码：[作者/机构官方实现](https://github.com/facebookresearch/vggt)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：固定相机标定、输入分辨率、场景划分和评测轨迹；分别报告位姿、深度/几何、渲染质量、速度、显存与地图增长，不能只展示最佳可视化。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2503.11651)
- [官方代码仓库](https://github.com/facebookresearch/vggt)
