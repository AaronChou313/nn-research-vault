# Deep Residual Learning for Image Recognition

> `resnet` · 2015 · `nn` · `milestone`

## 标题对照

- **English** — Deep Residual Learning for Image Recognition
- **中文** — 用于图像识别的深度残差学习

## 一句话定位

残差连接使百层网络稳定训练，成为长期视觉骨干。

## 研究背景与问题

该工作位于通用神经网络主干，关注表示能力、可优化性、生成建模或从高维感知到决策的基本机制。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Kaiming He、Xiangyu Zhang、Shaoqing Ren、Jian Sun。

## 核心方法

从技术脉络看，核心设计可以概括为：残差连接使百层网络稳定训练，成为长期视觉骨干。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — We present a residual learning framework to ease the training of networks that are substantially deeper than those used previously.
>
> **中文** — 我们提出了一个残差学习框架，以简化比以前使用的网络更深的网络训练。

### 论文摘要（英文原文）

> Deeper neural networks are more difficult to train. We present a residual learning framework to ease the training of networks that are substantially deeper than those used previously. We explicitly reformulate the layers as learning residual functions with reference to the layer inputs, instead of learning unreferenced functions. We provide comprehensive empirical evidence showing that these residual networks are easier to optimize, and can gain accuracy from considerably increased depth. On the ImageNet dataset we evaluate residual nets with a depth of up to 152 layers---8x deeper than VGG nets but still having lower complexity. An ensemble of these residual nets achieves 3.57% error on the ImageNet test set. This result won the 1st place on the ILSVRC 2015 classification task. We also present analysis on CIFAR-10 with 100 and 1000 layers. The depth of representations is of central importance for many visual recognition tasks. Solely due to our extremely deep representations, we obtain a 28% relative improvement on the COCO object detection dataset. Deep residual nets are foundations of our submissions to ILSVRC & COCO 2015 competitions, where we also won the 1st places on the tasks of ImageNet detection, ImageNet localization, COCO detection, and COCO segmentation.

### 论文摘要（中文翻译）

> 更深层次的神经网络更难训练。我们提出了一个残差学习框架，以简化比以前使用的网络更深的网络训练。我们明确地将层重新表示为参考层输入的学习残差函数，而不是学习未引用的函数。我们提供了全面的经验证据，表明这些残差网络更容易优化，并且可以通过显着增加的深度来获得准确性。在 ImageNet 数据集上，我们评估深度高达 152 层的残差网络——比 VGG 网络深 8 倍，但复杂度仍然较低。这些残差网络的集合在 ImageNet 测试集上实现了 3.57% 的误​​差。该结果在 ILSVRC 2015 分类任务中获得第一名。我们还对 100 层和 1000 层的 CIFAR-10 进行了分析。表示的深度对于许多视觉识别任务至关重要。仅仅由于我们极深的表示，我们在 COCO 目标检测数据集上获得了 28% 的相对改进。深度残差网络是我们提交 ILSVRC 和 COCO 2015 竞赛的基础，我们还在 ImageNet 检测、ImageNet 定位、COCO 检测和 COCO 分割任务上获得了第一名。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — An ensemble of these residual nets achieves 3.57% error on the ImageNet test set.
>
> **中文** — 这些残差网络的集合在 ImageNet 测试集上实现了 3.57% 的误​​差。

> **English** — Solely due to our extremely deep representations, we obtain a 28% relative improvement on the COCO object detection dataset.
>
> **中文** — 仅仅由于我们极深的表示，我们在 COCO 目标检测数据集上获得了 28% 的相对改进。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：残差连接使百层网络稳定训练，成为长期视觉骨干。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `milestone`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

结果通常依赖特定数据分布、网络规模和优化配方；方法是否在不同模态与规模下保持优势，需要由后续工作检验。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`alexnet`。
- 后续工作：`vilbert`、`lxmert`、`vit`、`visualbert`。
- 分类：`milestone`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：固定数据划分与增强策略，报告参数量、训练步数、优化器和随机种子；生成模型还要分别评估保真度、覆盖度和采样成本。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/1512.03385)
- 官方代码：未确认。
