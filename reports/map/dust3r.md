# DUSt3R: Geometric 3D Vision Made Easy

> `dust3r` · 2024 · `map` · `milestone`

## 标题对照

- **English** — DUSt3R: Geometric 3D Vision Made Easy
- **中文** — DUSt3R：几何 3D 视觉变得简单

## 一句话定位

把双目匹配、深度、相机位姿和三维重建统一为点图回归与全局对齐问题，弱化经典多视图几何流水线对精确标定和逐模块求解的依赖。

## 研究背景与问题

该工作位于三维重建与地图路线，研究如何从多视图或视频恢复几何、外观、相机轨迹和可供语言或行动使用的空间记忆。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Shuzhe Wang、Vincent Leroy、Yohann Cabon、Boris Chidlovskii、Jerome Revaud。

## 核心方法

从技术脉络看，核心设计可以概括为：把双目匹配、深度、相机位姿和三维重建统一为点图回归与全局对齐问题，弱化经典多视图几何流水线对精确标定和逐模块求解的依赖。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — intrinsic and extrinsic parameters.
>
> **中文** — 内在和外在参数。

> **English** — These are usually tedious and cumbersome to obtain, yet they are mandatory to triangulate corresponding pixels in 3D space, which is the core of all best performing MVS algorithms.
>
> **中文** — 这些通常获取起来很乏味且麻烦，但它们必须在 3D 空间中对相应像素进行三角测量，这是所有性能最佳的 MVS 算法的核心。

### 论文摘要（英文原文）

> Multi-view stereo reconstruction (MVS) in the wild requires to first estimate the camera parameters e.g. intrinsic and extrinsic parameters. These are usually tedious and cumbersome to obtain, yet they are mandatory to triangulate corresponding pixels in 3D space, which is the core of all best performing MVS algorithms. In this work, we take an opposite stance and introduce DUSt3R, a radically novel paradigm for Dense and Unconstrained Stereo 3D Reconstruction of arbitrary image collections, i.e. operating without prior information about camera calibration nor viewpoint poses. We cast the pairwise reconstruction problem as a regression of pointmaps, relaxing the hard constraints of usual projective camera models. We show that this formulation smoothly unifies the monocular and binocular reconstruction cases. In the case where more than two images are provided, we further propose a simple yet effective global alignment strategy that expresses all pairwise pointmaps in a common reference frame. We base our network architecture on standard Transformer encoders and decoders, allowing us to leverage powerful pretrained models. Our formulation directly provides a 3D model of the scene as well as depth information, but interestingly, we can seamlessly recover from it, pixel matches, relative and absolute camera. Exhaustive experiments on all these tasks showcase that the proposed DUSt3R can unify various 3D vision tasks and set new SoTAs on monocular/multi-view depth estimation as well as relative pose estimation. In summary, DUSt3R makes many geometric 3D vision tasks easy.

### 论文摘要（中文翻译）

> 野外多视图立体重建（MVS）需要首先估计相机参数，例如内在和外在参数。这些通常获取起来很乏味且麻烦，但它们必须在 3D 空间中对相应像素进行三角测量，这是所有性能最佳的 MVS 算法的核心。在这项工作中，我们采取相反的立场并引入 DUSt3R，这是一种用于任意图像集合的密集和无约束立体 3D 重建的全新范例，即在没有有关相机校准或视点姿势的先验信息的情况下进行操作。我们将成对重建问题转化为点图的回归，放松了通常投影相机模型的硬约束。我们证明这个公式顺利地统一了单眼和双眼重建案例。在提供两个以上图像的情况下，我们进一步提出了一种简单而有效的全局对齐策略，该策略在公共参考系中表达所有成对点图。我们的网络架构基于标准 Transformer 编码器和解码器，使我们能够利用强大的预训练模型。我们的公式直接提供了场景的 3D 模型以及深度信息，但有趣的是，我们可以从中无缝恢复、像素匹配、相对和绝对相机。对所有这些任务的详尽实验表明，所提出的 DUSt3R 可以统一各种 3D 视觉任务，并在单目/多视图深度估计以及相对位姿估计上设置新的 SoTA。总之，DUSt3R 使许多几何 3D 视觉任务变得简单。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — We show that this formulation smoothly unifies the monocular and binocular reconstruction cases.
>
> **中文** — 我们证明这个公式顺利地统一了单眼和双眼重建案例。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：把双目匹配、深度、相机位姿和三维重建统一为点图回归与全局对齐问题，弱化经典多视图几何流水线对精确标定和逐模块求解的依赖。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `milestone`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

高质量渲染不等于几何、位姿或语义均正确；遮挡、动态物体、长序列漂移、内存增长和跨场景泛化必须分别评估。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`transformer`、`vit`。
- 后续工作：`cut3r`、`vggt`。
- 分类：`milestone`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/naver/dust3r)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：固定相机标定、输入分辨率、场景划分和评测轨迹；分别报告位姿、深度/几何、渲染质量、速度、显存与地图增长，不能只展示最佳可视化。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2312.14132)
- [官方代码仓库](https://github.com/naver/dust3r)
