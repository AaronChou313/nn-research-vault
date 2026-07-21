# Genie: Generative Interactive Environments

> `genie` · 2024 · `wm` · `major`

## 标题对照

- **English** — Genie: Generative Interactive Environments
- **中文** — Genie：生成交互环境

## 一句话定位

从无标签视频发现潜在动作并生成可控交互环境。

## 研究背景与问题

该工作位于世界模型路线，通过学习环境动力学支持预测、规划、策略学习或交互式生成；模型误差累积是共同风险。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Jake Bruce、Michael Dennis、Ashley Edwards、Jack Parker-Holder、Yuge Shi、Edward Hughes、Matthew Lai、Aditi Mavalankar、Richie Steigerwald、Chris Apps、Yusuf Aytar、Sarah Bechtle 等。

## 核心方法

从技术脉络看，核心设计可以概括为：从无标签视频发现潜在动作并生成可控交互环境。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — We introduce Genie, the first generative interactive environment trained in an unsupervised manner from unlabelled Internet videos.
>
> **中文** — 我们介绍 Genie，这是第一个通过无标签的互联网视频以无监督方式训练的生成交互环境。

### 论文摘要（英文原文）

> We introduce Genie, the first generative interactive environment trained in an unsupervised manner from unlabelled Internet videos. The model can be prompted to generate an endless variety of action-controllable virtual worlds described through text, synthetic images, photographs, and even sketches. At 11B parameters, Genie can be considered a foundation world model. It is comprised of a spatiotemporal video tokenizer, an autoregressive dynamics model, and a simple and scalable latent action model. Genie enables users to act in the generated environments on a frame-by-frame basis despite training without any ground-truth action labels or other domain-specific requirements typically found in the world model literature. Further the resulting learned latent action space facilitates training agents to imitate behaviors from unseen videos, opening the path for training generalist agents of the future.

### 论文摘要（中文翻译）

> 我们介绍 Genie，这是第一个通过无标签的互联网视频以无监督方式训练的生成交互环境。该模型可以被提示生成无数种通过文本、合成图像、照片甚至草图描述的动作可控的虚拟世界。在 11B 参数下，Genie 可以被视为基础世界模型。它由时空视频分词器、自回归动力学模型和简单且可扩展的潜在动作模型组成。尽管在没有任何真实动作标签或世界模型文献中常见的其他特定领域要求的情况下进行训练，Genie 仍使用户能够在生成的环境中逐帧进行操作。此外，由此产生的学习潜在动作空间有助于训练智能体模仿未见过的视频中的行为，为未来训练多面手智能体开辟道路。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Genie enables users to act in the generated environments on a frame-by-frame basis despite training without any ground-truth action labels or other domain-specific requirements typically found in the world model literature.
>
> **中文** — 尽管在没有任何真实动作标签或世界模型文献中常见的其他特定领域要求的情况下进行训练，Genie 仍使用户能够在生成的环境中逐帧进行操作。

> **English** — Further the resulting learned latent action space facilitates training agents to imitate behaviors from unseen videos, opening the path for training generalist agents of the future.
>
> **中文** — 此外，由此产生的学习潜在动作空间有助于训练智能体模仿未见过的视频中的行为，为未来训练多面手智能体开辟道路。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：从无标签视频发现潜在动作并生成可控交互环境。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

多步生成会放大微小模型误差，视觉逼真也不保证动力学正确；规划收益必须在闭环干预和分布外状态中验证。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`videopred`。
- 后续工作：`genie2`。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：同时报告单步预测、多步 rollout、规划回报与真实环境样本量；用闭环干预检查模型是否学到动作相关动力学。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2402.15391)
- 官方代码：未确认。
