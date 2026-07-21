# LangSplat: 3D Language Gaussian Splatting

> `langsplat` · 2024 · `map` · `major`

## 标题对照

- **English** — LangSplat: 3D Language Gaussian Splatting
- **中文** — LangSplat：3D 语言高斯分布

## 一句话定位

把语言特征压缩并蒸馏到三维高斯，使显式辐射场同时支持开放词汇查询、语义定位和高质量渲染，建立 Gaussian-language map 的早期代表范式。

## 研究背景与问题

该工作位于三维重建与地图路线，研究如何从多视图或视频恢复几何、外观、相机轨迹和可供语言或行动使用的空间记忆。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Minghan Qin、Wanhua Li、Jiawei Zhou、Haoqian Wang、Hanspeter Pfister。

## 核心方法

从技术脉络看，核心设计可以概括为：把语言特征压缩并蒸馏到三维高斯，使显式辐射场同时支持开放词汇查询、语义定位和高质量渲染，建立 Gaussian-language map 的早期代表范式。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — Modeling a 3D language field to support open-ended language queries in 3D has gained increasing attention recently.
>
> **中文** — 对 3D 语言字段进行建模以支持 3D 开放式语言查询最近受到越来越多的关注。

> **English** — This paper introduces LangSplat, which constructs a 3D language field that enables precise and efficient open-vocabulary querying within 3D spaces.
>
> **中文** — 本文介绍了 LangSplat，它构建了一个 3D 语言场，可以在 3D 空间内进行精确、高效的开放词汇查询。

### 论文摘要（英文原文）

> Humans live in a 3D world and commonly use natural language to interact with a 3D scene. Modeling a 3D language field to support open-ended language queries in 3D has gained increasing attention recently. This paper introduces LangSplat, which constructs a 3D language field that enables precise and efficient open-vocabulary querying within 3D spaces. Unlike existing methods that ground CLIP language embeddings in a NeRF model, LangSplat advances the field by utilizing a collection of 3D Gaussians, each encoding language features distilled from CLIP, to represent the language field. By employing a tile-based splatting technique for rendering language features, we circumvent the costly rendering process inherent in NeRF. Instead of directly learning CLIP embeddings, LangSplat first trains a scene-wise language autoencoder and then learns language features on the scene-specific latent space, thereby alleviating substantial memory demands imposed by explicit modeling. Existing methods struggle with imprecise and vague 3D language fields, which fail to discern clear boundaries between objects. We delve into this issue and propose to learn hierarchical semantics using SAM, thereby eliminating the need for extensively querying the language field across various scales and the regularization of DINO features. Extensive experimental results show that LangSplat significantly outperforms the previous state-of-the-art method LERF by a large margin. Notably, LangSplat is extremely efficient, achieving a 199 $\times$ speedup compared to LERF at the resolution of 1440 $\times$ 1080. We strongly recommend readers to check out our video results at https://langsplat.github.io/

### 论文摘要（中文翻译）

> 人类生活在 3D 世界中，通常使用自然语言与 3D 场景进行交互。对 3D 语言字段进行建模以支持 3D 开放式语言查询最近受到越来越多的关注。本文介绍了 LangSplat，它构建了一个 3D 语言场，可以在 3D 空间内进行精确、高效的开放词汇查询。与将 CLIP 语言嵌入建立在 NeRF 模型中的现有方法不同，LangSplat 通过利用 3D 高斯集合（每种编码语言特征都从 CLIP 中提取）来代表语言领域，从而推进了该领域的发展。通过采用基于图块的splatting技术来渲染语言特征，我们规避了NeRF固有的昂贵的渲染过程。 LangSplat 不是直接学习 CLIP 嵌入，而是首先训练场景语言自动编码器，然后学习场景特定潜在空间上的语言特征，从而减轻显式建模带来的大量内存需求。现有方法难以应对不精确且模糊的 3D 语言领域，无法辨别对象之间的清晰边界。我们深入研究了这个问题，并提出使用 SAM 学习分层语义，从而消除跨不同尺度广泛查询语言领域和 DINO 特征正则化的需要。大量的实验结果表明，LangSplat 的性能明显优于之前最先进的方法 LERF。值得注意的是，LangSplat 非常高效，在分辨率为 1440 $\times$ 1080 时，与 LERF 相比，速度提高了 199 $\times$。我们强烈建议读者在 https://langsplat.github.io/ 上查看我们的视频结果

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Extensive experimental results show that LangSplat significantly outperforms the previous state-of-the-art method LERF by a large margin.
>
> **中文** — 大量的实验结果表明，LangSplat 的性能明显优于之前最先进的方法 LERF。

> **English** — Notably, LangSplat is extremely efficient, achieving a 199 $\times$ speedup compared to LERF at the resolution of 1440 $\times$ 1080.
>
> **中文** — 值得注意的是，LangSplat 非常高效，与 LERF 相比，在 1440 $\times$ 分辨率下实现了 199 $\times$ 的加速，分辨率为 1440 $\times$ 1080。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：把语言特征压缩并蒸馏到三维高斯，使显式辐射场同时支持开放词汇查询、语义定位和高质量渲染，建立 Gaussian-language map 的早期代表范式。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

高质量渲染不等于几何、位姿或语义均正确；遮挡、动态物体、长序列漂移、内存增长和跨场景泛化必须分别评估。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`gaussiansplatting`、`clip`。
- 后续工作：`legs`、`gaussianmapvln`、`glmap`。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/minghanqin/LangSplat)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：固定相机标定、输入分辨率、场景划分和评测轨迹；分别报告位姿、深度/几何、渲染质量、速度、显存与地图增长，不能只展示最佳可视化。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2312.16084)
- [官方代码仓库](https://github.com/minghanqin/LangSplat)
