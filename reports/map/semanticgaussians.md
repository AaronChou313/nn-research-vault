# Semantic Gaussians: Open-Vocabulary Scene Understanding with 3D Gaussian Splatting

> `semanticgaussians` · 2024 · `map` · `major`

## 标题对照

- **English** — Semantic Gaussians: Open-Vocabulary Scene Understanding with 3D Gaussian Splatting
- **中文** — 语义高斯：使用 3D 高斯泼溅进行开放词汇场景理解

## 一句话定位

将二维开放词汇视觉特征迁移到三维高斯并进行语义训练，使渲染表示兼具开放集合分割、三维语义理解和实时查询能力。

## 研究背景与问题

该工作位于三维重建与地图路线，研究如何从多视图或视频恢复几何、外观、相机轨迹和可供语言或行动使用的空间记忆。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Jun Guo、Xiaojian Ma、Yue Fan、Huaping Liu、Qing Li。

## 核心方法

从技术脉络看，核心设计可以概括为：将二维开放词汇视觉特征迁移到三维高斯并进行语义训练，使渲染表示兼具开放集合分割、三维语义理解和实时查询能力。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — In this paper, we introduce Semantic Gaussians, a novel open-vocabulary scene understanding approach based on 3D Gaussian Splatting.
>
> **中文** — 在本文中，我们介绍了 Semantic Gaussians，一种基于 3D Gaussian Splatting 的新型开放词汇场景理解方法。

> **English** — Unlike existing methods, we design a versatile projection approach that maps various 2D semantic features from pre-trained image encoders into a novel semantic component of 3D Gaussians, which is based on spatial relationship and need no additional training.
>
> **中文** — 与现有方法不同，我们设计了一种多功能投影方法，将预先训练的图像编码器中的各种 2D 语义特征映射到 3D 高斯的新颖语义组件中，该组件基于空间关系，不需要额外的训练。

> **English** — The quantitative results on ScanNet segmentation and LERF object localization demonstates the superior performance of our method.
>
> **中文** — ScanNet 分割和 LERF 对象定位的定量结果证明了我们方法的优越性能。

### 论文摘要（英文原文）

> Open-vocabulary 3D scene understanding presents a significant challenge in computer vision, with wide-ranging applications in embodied agents and augmented reality systems. Existing methods adopt neurel rendering methods as 3D representations and jointly optimize color and semantic features to achieve rendering and scene understanding simultaneously. In this paper, we introduce Semantic Gaussians, a novel open-vocabulary scene understanding approach based on 3D Gaussian Splatting. Our key idea is to distill knowledge from 2D pre-trained models to 3D Gaussians. Unlike existing methods, we design a versatile projection approach that maps various 2D semantic features from pre-trained image encoders into a novel semantic component of 3D Gaussians, which is based on spatial relationship and need no additional training. We further build a 3D semantic network that directly predicts the semantic component from raw 3D Gaussians for fast inference. The quantitative results on ScanNet segmentation and LERF object localization demonstates the superior performance of our method. Additionally, we explore several applications of Semantic Gaussians including object part segmentation, instance segmentation, scene editing, and spatiotemporal segmentation with better qualitative results over 2D and 3D baselines, highlighting its versatility and effectiveness on supporting diverse downstream tasks.

### 论文摘要（中文翻译）

> 开放词汇 3D 场景理解对计算机视觉提出了重大挑战，在实体代理和增强现实系统中具有广泛的应用。现有方法采用神经元渲染方法作为3D表示，并联合优化颜色和语义特征，以同时实现渲染和场景理解。在本文中，我们介绍了 Semantic Gaussians，一种基于 3D Gaussian Splatting 的新型开放词汇场景理解方法。我们的关键思想是将知识从 2D 预训练模型中提取到 3D 高斯模型。与现有方法不同，我们设计了一种多功能投影方法，将预先训练的图像编码器中的各种 2D 语义特征映射到 3D 高斯的新颖语义组件中，该组件基于空间关系，不需要额外的训练。我们进一步构建了一个 3D 语义网络，可以直接从原始 3D 高斯函数中预测语义成分，以进行快速推理。 ScanNet 分割和 LERF 对象定位的定量结果证明了我们方法的优越性能。此外，我们还探索了语义高斯的多种应用，包括对象部分分割、实例分割、场景编辑和时空分割，在 2D 和 3D 基线上获得了更好的定性结果，突出了其在支持各种下游任务方面的多功能性和有效性。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Existing methods adopt neurel rendering methods as 3D representations and jointly optimize color and semantic features to achieve rendering and scene understanding simultaneously.
>
> **中文** — 现有方法采用神经元渲染方法作为3D表示，并联合优化颜色和语义特征，以同时实现渲染和场景理解。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：将二维开放词汇视觉特征迁移到三维高斯并进行语义训练，使渲染表示兼具开放集合分割、三维语义理解和实时查询能力。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

高质量渲染不等于几何、位姿或语义均正确；遮挡、动态物体、长序列漂移、内存增长和跨场景泛化必须分别评估。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`gaussiansplatting`、`clip`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/ShijieZhou-UCLA/feature-3dgs)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：固定相机标定、输入分辨率、场景划分和评测轨迹；分别报告位姿、深度/几何、渲染质量、速度、显存与地图增长，不能只展示最佳可视化。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2403.15624)
- [官方代码仓库](https://github.com/ShijieZhou-UCLA/feature-3dgs)
