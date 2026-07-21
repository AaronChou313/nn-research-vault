# LingBot-Map 与 3D Gaussian 调研综述

## 核心结论

这批工作形成两条相交而不等同的路线：

1. `NeRF -> Instant-NGP -> 3D Gaussian Splatting` 解决连续/显式辐射场的质量、优化速度和实时渲染问题，随后扩展到 Gaussian SLAM、开放词汇语义和具身地图。
2. `DUSt3R -> CUT3R / VGGT -> LingBot-Map` 把相机、深度、点图和轨迹预测统一到前馈 Transformer，并进一步处理持久状态、流式输入和超长序列一致性。

两条路线在“为智能体提供可更新的三维空间记忆”处汇合。Gaussian map 强在显式、可渲染和可附着语义；前馈三维基础模型强在快速从未标定图像恢复几何与相机。未来的重要组合方向是用前馈模型提供几何初始化或在线先验，再用高斯地图承担长期外观、语义与规划记忆。

## 纳入工作

| 层次 | 工作 | 纳入理由 |
|---|---|---|
| 辐射场基础 | NeRF、Instant-NGP、3DGS | 连续神经场、快速编码、显式实时渲染三个关键转折 |
| 前馈三维基础 | DUSt3R、CUT3R、VGGT、LingBot-Map | 从成对点图到持久状态、通用几何预测和长序列流式重建 |
| 高斯 SLAM | SplaTAM、Gaussian-SLAM | 把离线渲染表示转化为在线相机跟踪和稠密地图 |
| 语言与开放词汇 | LangSplat、Semantic Gaussians、LEGS | 语言嵌入、开放集合理解和移动机器人增量地图 |
| 具身应用 | 3D Gaussian Map for VLN、GLMap | 将 Gaussian-language map 接入导航、空间推理和零样本具身任务 |

## LingBot-Map 的准确定位

LingBot-Map 对应论文 *Geometric Context Transformer for Streaming 3D Reconstruction*。其 Geometric Context Transformer 通过锚点上下文、位姿参考窗口和轨迹记忆，在固定计算预算下维护长视频的几何上下文。论文报告约 20 FPS（518 x 378）和超过一万帧的序列处理能力；这些数字应按论文给定硬件、分辨率与协议理解，不能直接外推到所有设备。

它不是 3DGS 方法：输出目标和上下文更新围绕前馈几何、相机与轨迹，而不是通过可微 splatting 优化一组三维高斯。因此知识库以同一“三维重建与地图”分支展示两条子脉络，但不建立错误的直接继承关系。

## 研究空白

- 动态场景中同时保持几何、外观、语义和对象身份的长期一致性仍困难。
- Gaussian map 的地图规模通常随观测增长，压缩、遗忘和回环后全局修正仍未形成统一方案。
- 漂亮的新视角渲染可能掩盖深度、位姿或语义错误；具身任务需要以闭环成功率验证地图价值。
- 前馈三维模型与显式高斯地图的联合训练、在线不确定性和失败检测值得重点跟进。
