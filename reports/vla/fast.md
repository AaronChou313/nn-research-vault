# FAST: Efficient Action Tokenization for Vision-Language-Action Models

> `fast` · 2025 · `vla` · `major`

## 标题对照

- **English** — FAST: Efficient Action Tokenization for Vision-Language-Action Models
- **中文** — FAST：视觉-语言-动作模型的高效动作标记化

## 一句话定位

通过频域压缩与自回归 token 化减少连续动作序列长度，缓解 VLA 动作离散化的训练和推理负担。

## 研究背景与问题

该工作位于视觉语言动作路线，难点是把互联网语义知识落到具身状态和连续、实时、可执行的控制信号。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Karl Pertsch、Kyle Stachowicz、Brian Ichter、Danny Driess、Suraj Nair、Quan Vuong、Oier Mees、Chelsea Finn、Sergey Levine。

## 核心方法

从技术脉络看，核心设计可以概括为：通过频域压缩与自回归 token 化减少连续动作序列长度，缓解 VLA 动作离散化的训练和推理负担。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — We find that current approaches for robot action tokenization, based on simple per-dimension, per-timestep binning schemes, typically perform poorly when learning dexterous skills from high-frequency robot data.
>
> **中文** — 我们发现，当前基于简单的每维度、每时间步分箱方案的机器人动作标记化方法在从高频机器人数据中学习灵巧技能时通常表现不佳。

> **English** — To address this challenge, we propose a new compression-based tokenization scheme for robot actions, based on the discrete cosine transform.
>
> **中文** — 为了应对这一挑战，我们提出了一种基于离散余弦变换的新的基于压缩的机器人动作标记化方案。

> **English** — Based on FAST, we release FAST+, a universal robot action tokenizer, trained on 1M real robot action trajectories.
>
> **中文** — 基于 FAST，我们发布了 FAST+，一个通用机器人动作分词器，在 100 万条真实机器人动作轨迹上进行训练。

### 论文摘要（英文原文）

> Autoregressive sequence models, such as Transformer-based vision-language action (VLA) policies, can be tremendously effective for capturing complex and generalizable robotic behaviors. However, such models require us to choose a tokenization of our continuous action signals, which determines how the discrete symbols predicted by the model map to continuous robot actions. We find that current approaches for robot action tokenization, based on simple per-dimension, per-timestep binning schemes, typically perform poorly when learning dexterous skills from high-frequency robot data. To address this challenge, we propose a new compression-based tokenization scheme for robot actions, based on the discrete cosine transform. Our tokenization approach, Frequency-space Action Sequence Tokenization (FAST), enables us to train autoregressive VLAs for highly dexterous and high-frequency tasks where standard discretization methods fail completely. Based on FAST, we release FAST+, a universal robot action tokenizer, trained on 1M real robot action trajectories. It can be used as a black-box tokenizer for a wide range of robot action sequences, with diverse action spaces and control frequencies. Finally, we show that, when combined with the pi0 VLA, our method can scale to training on 10k hours of robot data and match the performance of diffusion VLAs, while reducing training time by up to 5x.

### 论文摘要（中文翻译）

> 自回归序列模型，例如基于 Transformer 的视觉语言动作 (VLA) 策略，对于捕获复杂且可概括的机器人行为非常有效。然而，此类模型要求我们选择连续动作信号的标记化，这决定了模型预测的离散符号如何映射到连续的机器人动作。我们发现，当前基于简单的每维度、每时间步分箱方案的机器人动作标记化方法在从高频机器人数据中学习灵巧技能时通常表现不佳。为了应对这一挑战，我们提出了一种基于离散余弦变换的新的基于压缩的机器人动作标记化方案。我们的标记化方法，即频率空间动作序列标记化 (FAST)，使我们能够针对标准离散化方法完全失败的高度灵巧和高频任务训练自回归 VLA。基于FAST，我们发布了FAST+，一个通用机器人动作分词器，在100万条真实机器人动作轨迹上进行训练。它可以用作各种机器人动作序列的黑盒分词器，具有不同的动作空间和控制频率。最后，我们表明，当与 pi0 VLA 结合时，我们的方法可以扩展到对 10k 小时的机器人数据进行训练，并与扩散 VLA 的性能相匹配，同时将训练时间缩短多达 5 倍。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Finally, we show that, when combined with the pi0 VLA, our method can scale to training on 10k hours of robot data and match the performance of diffusion VLAs, while reducing training time by up to 5x.
>
> **中文** — 最后，我们表明，当与 pi0 VLA 结合时，我们的方法可以扩展到对 10k 小时的机器人数据进行训练，并与扩散 VLA 的性能相匹配，同时将训练时间缩短多达 5 倍。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：通过频域压缩与自回归 token 化减少连续动作序列长度，缓解 VLA 动作离散化的训练和推理负担。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

机器人数据规模远小于网络数据，动作空间又依赖硬件；跨形态迁移、闭环安全、时延与失败恢复仍是主要边界。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`rt2`、`pi0`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/Physical-Intelligence/openpi)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：记录机器人本体、相机标定、控制频率、动作表示、动作块长度和数据混合比例；离线指标不能替代真实闭环成功率。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2501.09747)
- [官方代码仓库](https://github.com/Physical-Intelligence/openpi)
