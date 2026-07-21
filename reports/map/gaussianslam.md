# Gaussian-SLAM: Photo-realistic Dense SLAM with Gaussian Splatting

> `gaussianslam` · 2024 · `map` · `improvement`

## 标题对照

- **English** — Gaussian-SLAM: Photo-realistic Dense SLAM with Gaussian Splatting
- **中文** — Gaussian-SLAM：具有高斯泼溅的照片级真实感密集 SLAM

## 一句话定位

围绕高斯地图设计跟踪、关键帧选择、几何校验和自适应扩图流程，在单目与 RGB-D 条件下追求照片级稠密 SLAM。

## 研究背景与问题

该工作位于三维重建与地图路线，研究如何从多视图或视频恢复几何、外观、相机轨迹和可供语言或行动使用的空间记忆。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Vladimir Yugay、Yue Li、Theo Gevers、Martin R. Oswald。

## 核心方法

从技术脉络看，核心设计可以概括为：围绕高斯地图设计跟踪、关键帧选择、几何校验和自适应扩图流程，在单目与 RGB-D 条件下追求照片级稠密 SLAM。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — We present a dense simultaneous localization and mapping (SLAM) method that uses 3D Gaussians as a scene representation.
>
> **中文** — 我们提出了一种密集同步定位和建图 (SLAM) 方法，该方法使用 3D 高斯作为场景表示。

> **English** — To this end, we propose a novel effective strategy for seeding new Gaussians for newly explored areas and their effective online optimization that is independent of the scene size and thus scalable to larger scenes.
>
> **中文** — 为此，我们提出了一种新颖的有效策略，用于为新探索的区域播种新的高斯，及其有效的在线优化，该优化与场景大小无关，因此可扩展到更大的场景。

### 论文摘要（英文原文）

> We present a dense simultaneous localization and mapping (SLAM) method that uses 3D Gaussians as a scene representation. Our approach enables interactive-time reconstruction and photo-realistic rendering from real-world single-camera RGBD videos. To this end, we propose a novel effective strategy for seeding new Gaussians for newly explored areas and their effective online optimization that is independent of the scene size and thus scalable to larger scenes. This is achieved by organizing the scene into sub-maps which are independently optimized and do not need to be kept in memory. We further accomplish frame-to-model camera tracking by minimizing photometric and geometric losses between the input and rendered frames. The Gaussian representation allows for high-quality photo-realistic real-time rendering of real-world scenes. Evaluation on synthetic and real-world datasets demonstrates competitive or superior performance in mapping, tracking, and rendering compared to existing neural dense SLAM methods.

### 论文摘要（中文翻译）

> 我们提出了一种密集同步定位和建图 (SLAM) 方法，该方法使用 3D 高斯作为场景表示。我们的方法可以从现实世界的单摄像头 RGBD 视频中实现交互式时间重建和照片级真实感渲染。为此，我们提出了一种新颖的有效策略，用于为新探索的区域播种新的高斯，及其有效的在线优化，该优化与场景大小无关，因此可扩展到更大的场景。这是通过将场景组织成独立优化且不需要保存在内存中的子地图来实现的。我们通过最小化输入帧和渲染帧之间的光度和几何损失来进一步完成帧到模型的相机跟踪。高斯表示允许对真实世界场景进行高质量的照片级真实感实时渲染。对合成数据集和真实数据集的评估表明，与现有的神经密集 SLAM 方法相比，在地图绘制、跟踪和渲染方面具有竞争性或优越的性能。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — This is achieved by organizing the scene into sub-maps which are independently optimized and do not need to be kept in memory.
>
> **中文** — 这是通过将场景组织成独立优化且不需要保存在内存中的子地图来实现的。

> **English** — Evaluation on synthetic and real-world datasets demonstrates competitive or superior performance in mapping, tracking, and rendering compared to existing neural dense SLAM methods.
>
> **中文** — 对合成数据集和真实数据集的评估表明，与现有的神经密集 SLAM 方法相比，在地图绘制、跟踪和渲染方面具有竞争性或优越的性能。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：围绕高斯地图设计跟踪、关键帧选择、几何校验和自适应扩图流程，在单目与 RGB-D 条件下追求照片级稠密 SLAM。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **相对上游的改动**：该工作被标为改进项，直接基线是 `gaussiansplatting`；阅读消融时应优先判断增益来自新模块、更多数据还是训练预算。


## 局限与争议

高质量渲染不等于几何、位姿或语义均正确；遮挡、动态物体、长序列漂移、内存增长和跨场景泛化必须分别评估。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`gaussiansplatting`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`improvement`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/VladimirYugay/Gaussian-SLAM)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：固定相机标定、输入分辨率、场景划分和评测轨迹；分别报告位姿、深度/几何、渲染质量、速度、显存与地图增长，不能只展示最佳可视化。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2312.10070)
- [官方代码仓库](https://github.com/VladimirYugay/Gaussian-SLAM)
