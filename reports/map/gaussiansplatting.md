# 3D Gaussian Splatting for Real-Time Radiance Field Rendering

> `gaussiansplatting` · 2023 · `map` · `milestone`

## 标题对照

- **English** — 3D Gaussian Splatting for Real-Time Radiance Field Rendering
- **中文** — 用于实时辐射场渲染的 3D 高斯喷射

## 一句话定位

以可优化的各向异性三维高斯显式表示场景，并结合可见性排序的快速 splatting，在高质量新视角合成与实时渲染之间取得关键突破。

## 研究背景与问题

该工作位于三维重建与地图路线，研究如何从多视图或视频恢复几何、外观、相机轨迹和可供语言或行动使用的空间记忆。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Bernhard Kerbl、Georgios Kopanas、Thomas Leimkühler、George Drettakis。

## 核心方法

从技术脉络看，核心设计可以概括为：以可优化的各向异性三维高斯显式表示场景，并结合可见性排序的快速 splatting，在高质量新视角合成与实时渲染之间取得关键突破。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — We introduce three key elements that allow us to achieve state-of-the-art visual quality while maintaining competitive training times and importantly allow high-quality real-time (>= 30 fps) novel-view synthesis at 1080p resolution.
>
> **中文** — 我们引入了三个关键要素，使我们能够在保持有竞争力的训练时间的同时实现最先进的视觉质量，并且重要的是允许在 1080p 分辨率下进行高质量实时（>= 30 fps）新颖的视图合成。

### 论文摘要（英文原文）

> Radiance Field methods have recently revolutionized novel-view synthesis of scenes captured with multiple photos or videos. However, achieving high visual quality still requires neural networks that are costly to train and render, while recent faster methods inevitably trade off speed for quality. For unbounded and complete scenes (rather than isolated objects) and 1080p resolution rendering, no current method can achieve real-time display rates. We introduce three key elements that allow us to achieve state-of-the-art visual quality while maintaining competitive training times and importantly allow high-quality real-time (>= 30 fps) novel-view synthesis at 1080p resolution. First, starting from sparse points produced during camera calibration, we represent the scene with 3D Gaussians that preserve desirable properties of continuous volumetric radiance fields for scene optimization while avoiding unnecessary computation in empty space; Second, we perform interleaved optimization/density control of the 3D Gaussians, notably optimizing anisotropic covariance to achieve an accurate representation of the scene; Third, we develop a fast visibility-aware rendering algorithm that supports anisotropic splatting and both accelerates training and allows realtime rendering. We demonstrate state-of-the-art visual quality and real-time rendering on several established datasets.

### 论文摘要（中文翻译）

> 辐射场方法最近彻底改变了用多张照片或视频捕获的场景的新颖视图合成。然而，实现高视觉质量仍然需要训练和渲染成本高昂的神经网络，而最近更快的方法不可避免地会牺牲速度来换取质量。对于无界且完整的场景（而不是孤立的物体）和1080p分辨率渲染，当前没有方法可以达到实时显示速率。我们引入了三个关键要素，使我们能够在保持有竞争力的训练时间的同时实现最先进的视觉质量，并且重要的是允许在 1080p 分辨率下进行高质量实时（>= 30 fps）新颖的视图合成。首先，从相机校准期间产生的稀疏点开始，我们用 3D 高斯表示场景，保留连续体积辐射场的所需属性以进行场景优化，同时避免在空白空间中进行不必要的计算；其次，我们对 3D 高斯进行交错优化/密度控制，特别是优化各向异性协方差以实现场景的准确表示；第三，我们开发了一种快速可见性感知渲染算法，该算法支持各向异性泼溅，既加速训练又允许实时渲染。我们在几个已建立的数据集上展示了最先进的视觉质量和实时渲染。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — However, achieving high visual quality still requires neural networks that are costly to train and render, while recent faster methods inevitably trade off speed for quality.
>
> **中文** — 然而，实现高视觉质量仍然需要训练和渲染成本高昂的神经网络，而最近更快的方法不可避免地会牺牲速度来换取质量。

> **English** — For unbounded and complete scenes (rather than isolated objects) and 1080p resolution rendering, no current method can achieve real-time display rates.
>
> **中文** — 对于无界且完整的场景（而不是孤立的物体）和1080p分辨率渲染，当前没有方法可以达到实时显示速率。

> **English** — We introduce three key elements that allow us to achieve state-of-the-art visual quality while maintaining competitive training times and importantly allow high-quality real-time (>= 30 fps) novel-view synthesis at 1080p resolution.
>
> **中文** — 我们引入了三个关键要素，使我们能够在保持有竞争力的训练时间的同时实现最先进的视觉质量，并且重要的是允许在 1080p 分辨率下进行高质量实时（>= 30 fps）新颖的视图合成。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：以可优化的各向异性三维高斯显式表示场景，并结合可见性排序的快速 splatting，在高质量新视角合成与实时渲染之间取得关键突破。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `milestone`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

高质量渲染不等于几何、位姿或语义均正确；遮挡、动态物体、长序列漂移、内存增长和跨场景泛化必须分别评估。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`nerf`、`instantngp`。
- 后续工作：`splatam`、`gaussianslam`、`langsplat`、`semanticgaussians`、`gaussianmapvln`。
- 分类：`milestone`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/graphdeco-inria/gaussian-splatting)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：固定相机标定、输入分辨率、场景划分和评测轨迹；分别报告位姿、深度/几何、渲染质量、速度、显存与地图增长，不能只展示最佳可视化。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2308.04079)
- [官方代码仓库](https://github.com/graphdeco-inria/gaussian-splatting)
