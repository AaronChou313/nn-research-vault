# Denoising Diffusion Probabilistic Models

> `ddpm` · 2020 · `nn` · `milestone`

## 标题对照

- **English** — Denoising Diffusion Probabilistic Models
- **中文** — 去噪扩散概率模型

## 一句话定位

把逐步加噪的前向过程与学习去噪的反向过程结合，形成稳定、高质量且可扩展的扩散生成模型基础。

## 研究背景与问题

该工作位于通用神经网络主干，关注表示能力、可优化性、生成建模或从高维感知到决策的基本机制。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Jonathan Ho、Ajay Jain、Pieter Abbeel。

## 核心方法

从技术脉络看，核心设计可以概括为：把逐步加噪的前向过程与学习去噪的反向过程结合，形成稳定、高质量且可扩展的扩散生成模型基础。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — We present high quality image synthesis results using diffusion probabilistic models, a class of latent variable models inspired by considerations from nonequilibrium thermodynamics.
>
> **中文** — 我们使用扩散概率模型提供高质量的图像合成结果，这是一类受非平衡热力学考虑启发的潜在变量模型。

> **English** — Our best results are obtained by training on a weighted variational bound designed according to a novel connection between diffusion probabilistic models and denoising score matching with Langevin dynamics, and our models naturally admit a progressive lossy decompression scheme that can be interpreted as a generalization of autoregressive decoding.
>
> **中文** — 我们的最佳结果是通过根据扩散概率模型和朗之万动力学的去噪分数匹配之间的新颖联系设计的加权变分界进行训练来获得的，并且我们的模型自然地承认渐进式有损解压缩方案，可以将其解释为自回归解码的推广。

### 论文摘要（英文原文）

> We present high quality image synthesis results using diffusion probabilistic models, a class of latent variable models inspired by considerations from nonequilibrium thermodynamics. Our best results are obtained by training on a weighted variational bound designed according to a novel connection between diffusion probabilistic models and denoising score matching with Langevin dynamics, and our models naturally admit a progressive lossy decompression scheme that can be interpreted as a generalization of autoregressive decoding. On the unconditional CIFAR10 dataset, we obtain an Inception score of 9.46 and a state-of-the-art FID score of 3.17. On 256x256 LSUN, we obtain sample quality similar to ProgressiveGAN. Our implementation is available at https://github.com/hojonathanho/diffusion

### 论文摘要（中文翻译）

> 我们使用扩散概率模型提供高质量的图像合成结果，这是一类受非平衡热力学考虑启发的潜在变量模型。我们的最佳结果是通过根据扩散概率模型和朗之万动力学的去噪分数匹配之间的新颖联系设计的加权变分界进行训练来获得的，并且我们的模型自然地承认渐进式有损解压缩方案，可以将其解释为自回归解码的推广。在无条件 CIFAR10 数据集上，我们获得了 9.46 的 Inception 分数和 3.17 的最先进的 FID 分数。在 256x256 LSUN 上，我们获得了与 ProgressiveGAN 类似的样本质量。我们的实现可以在 https://github.com/hojonathanho/diffusion 上找到

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — On 256x256 LSUN, we obtain sample quality similar to ProgressiveGAN.
>
> **中文** — 在 256x256 LSUN 上，我们获得了与 ProgressiveGAN 类似的样本质量。

> **English** — Our implementation is available at https://github.com/hojonathanho/diffusion
>
> **中文** — 我们的实现可以在 https://github.com/hojonathanho/diffusion 上找到

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：把逐步加噪的前向过程与学习去噪的反向过程结合，形成稳定、高质量且可扩展的扩散生成模型基础。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `milestone`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

结果通常依赖特定数据分布、网络规模和优化配方；方法是否在不同模态与规模下保持优势，需要由后续工作检验。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`vae`。
- 后续工作：`latentdiffusion`、`diffusionpolicy`、`gamengen`。
- 分类：`milestone`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/hojonathanho/diffusion)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：固定数据划分与增强策略，报告参数量、训练步数、优化器和随机种子；生成模型还要分别评估保真度、覆盖度和采样成本。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2006.11239)
- [官方代码仓库](https://github.com/hojonathanho/diffusion)
