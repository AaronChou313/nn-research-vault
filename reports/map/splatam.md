# SplaTAM: Splat, Track & Map 3D Gaussians for Dense RGB-D SLAM

> `splatam` · 2024 · `map` · `major`

## 标题对照

- **English** — SplaTAM: Splat, Track & Map 3D Gaussians for Dense RGB-D SLAM
- **中文** — SplaTAM：用于密集 RGB-D SLAM 的 Splat、跟踪和地图 3D 高斯

## 一句话定位

把三维高斯直接作为在线 RGB-D SLAM 的地图表示，联合相机跟踪、增量建图和照片级渲染，展示 3DGS 从离线新视角合成走向实时定位建图。

## 研究背景与问题

该工作位于三维重建与地图路线，研究如何从多视图或视频恢复几何、外观、相机轨迹和可供语言或行动使用的空间记忆。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Nikhil Keetha、Jay Karhade、Krishna Murthy Jatavallabhula、Gengshan Yang、Sebastian Scherer、Deva Ramanan、Jonathon Luiten。

## 核心方法

从技术脉络看，核心设计可以概括为：把三维高斯直接作为在线 RGB-D SLAM 的地图表示，联合相机跟踪、增量建图和照片级渲染，展示 3DGS 从离线新视角合成走向实时定位建图。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — However, current methods are often hampered by the non-volumetric or implicit way they represent a scene.
>
> **中文** — 然而，当前的方法常常受到它们表示场景的非体积或隐式方式的阻碍。

> **English** — This work introduces SplaTAM, an approach that, for the first time, leverages explicit volumetric representations, i.e., 3D Gaussians, to enable high-fidelity reconstruction from a single unposed RGB-D camera, surpassing the capabilities of existing methods.
>
> **中文** — 这项工作引入了 SplaTAM，这是一种首次利用显式体积表示（即 3D 高斯）的方法，能够从单个未摆设的 RGB-D 相机进行高保真重建，超越了现有方法的功能。

### 论文摘要（英文原文）

> Dense simultaneous localization and mapping (SLAM) is crucial for robotics and augmented reality applications. However, current methods are often hampered by the non-volumetric or implicit way they represent a scene. This work introduces SplaTAM, an approach that, for the first time, leverages explicit volumetric representations, i.e., 3D Gaussians, to enable high-fidelity reconstruction from a single unposed RGB-D camera, surpassing the capabilities of existing methods. SplaTAM employs a simple online tracking and mapping system tailored to the underlying Gaussian representation. It utilizes a silhouette mask to elegantly capture the presence of scene density. This combination enables several benefits over prior representations, including fast rendering and dense optimization, quickly determining if areas have been previously mapped, and structured map expansion by adding more Gaussians. Extensive experiments show that SplaTAM achieves up to 2x superior performance in camera pose estimation, map construction, and novel-view synthesis over existing methods, paving the way for more immersive high-fidelity SLAM applications.

### 论文摘要（中文翻译）

> 密集同步定位和建图 (SLAM) 对于机器人和增强现实应用至关重要。然而，当前的方法常常受到它们表示场景的非体积或隐式方式的阻碍。这项工作引入了 SplaTAM，这是一种首次利用显式体积表示（即 3D 高斯）的方法，能够从单个未摆设的 RGB-D 相机进行高保真重建，超越了现有方法的功能。 SplaTAM 采用针对底层高斯表示量身定制的简单在线跟踪和地图系统。它利用轮廓蒙版来优雅地捕捉场景密度的存在。与先前的表示相比，这种组合具有多种优势，包括快速渲染和密集优化、快速确定先前是否已映射的区域以及通过添加更多高斯函数来结构化地图扩展。大量实验表明，与现有方法相比，SplaTAM 在相机姿态估计、地图构建和新颖视图合成方面的性能提高了 2 倍，为更具沉浸感的高保真 SLAM 应用铺平了道路。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — This work introduces SplaTAM, an approach that, for the first time, leverages explicit volumetric representations, i.e., 3D Gaussians, to enable high-fidelity reconstruction from a single unposed RGB-D camera, surpassing the capabilities of existing methods.
>
> **中文** — 这项工作引入了 SplaTAM，这是一种首次利用显式体积表示（即 3D 高斯）的方法，能够从单个未摆设的 RGB-D 相机进行高保真重建，超越了现有方法的功能。

> **English** — Extensive experiments show that SplaTAM achieves up to 2x superior performance in camera pose estimation, map construction, and novel-view synthesis over existing methods, paving the way for more immersive high-fidelity SLAM applications.
>
> **中文** — 大量实验表明，与现有方法相比，SplaTAM 在相机姿态估计、地图构建和新颖视图合成方面的性能提高了 2 倍，为更具沉浸感的高保真 SLAM 应用铺平了道路。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：把三维高斯直接作为在线 RGB-D SLAM 的地图表示，联合相机跟踪、增量建图和照片级渲染，展示 3DGS 从离线新视角合成走向实时定位建图。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

高质量渲染不等于几何、位姿或语义均正确；遮挡、动态物体、长序列漂移、内存增长和跨场景泛化必须分别评估。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`gaussiansplatting`。
- 后续工作：`legs`。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/spla-tam/SplaTAM)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：固定相机标定、输入分辨率、场景划分和评测轨迹；分别报告位姿、深度/几何、渲染质量、速度、显存与地图增长，不能只展示最佳可视化。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2312.02126)
- [官方代码仓库](https://github.com/spla-tam/SplaTAM)
