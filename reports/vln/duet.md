# Think Global, Act Local: Dual-scale Graph Transformer for Vision-and-Language Navigation

> `duet` · 2022 · `vln` · `improvement`

## 标题对照

- **English** — Think Global, Act Local: Dual-scale Graph Transformer for Vision-and-Language Navigation
- **中文** — 放眼全球，行动本地：用于视觉和语言导航的双尺度图形转换器

## 一句话定位

联合全局拓扑规划与局部细节决策。

## 研究背景与问题

该工作位于视觉语言导航路线，必须把自然语言指令、第一视角观测、空间记忆和序列动作闭环起来。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Maria Laura Ferster、Giulia Da Poian、Kiran Menachery、Simon J. Schreiner、Caroline Lustenberger、Angelina Maric、Reto Huber、Christian Baumann、Walter Karlen。

## 核心方法

从技术脉络看，核心设计可以概括为：联合全局拓扑规划与局部细节决策。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — We introduce two novel algorithms for real-time EEG phase estimation on autonomous wearable devices.
>
> **中文** — 我们引入了两种新颖的算法，用于自主可穿戴设备上的实时脑电图相位估计。

> **English** — The algorithms were based on a phase-locked loop (PLL) and, for the first time, a phase vocoder (PV).
>
> **中文** — 该算法基于锁相环（PLL），并且首次基于相位声码器（PV）。

### 论文摘要（英文原文）

> Auditory stimulation of EEG slow waves (SW) during non-rapid eye movement (NREM) sleep has shown to improve cognitive function when it is delivered at the up-phase of SW. SW enhancement is particularly desirable in subjects with low-amplitude SW such as older adults or patients suffering from neurodegeneration such as Parkinson disease (PD). However, existing algorithms to estimate the up-phase suffer from a poor phase accuracy at low EEG amplitudes and when SW frequencies are not constant. We introduce two novel algorithms for real-time EEG phase estimation on autonomous wearable devices. The algorithms were based on a phase-locked loop (PLL) and, for the first time, a phase vocoder (PV). We compared these phase tracking algorithms with a simple amplitude threshold approach. The optimized algorithms were benchmarked for phase accuracy, the capacity to estimate phase at SW amplitudes between 20 and 60 microV, and SW frequencies above 1 Hz on 324 recordings from healthy older adults and PD patients. Furthermore, the algorithms were implemented on a wearable device and the computational efficiency and the performance was evaluated on simulated sleep EEG, as well as prospectively during a recording with a PD patient. All three algorithms delivered more than 70% of the stimulation triggers during the SW up-phase. The PV showed the highest capacity on targeting low-amplitude SW and SW with frequencies above 1 Hz. The testing on real-time hardware revealed that both PV and PLL have marginal impact on microcontroller load, while the efficiency of the PV was 4% lower than the PLL. Active auditory stimulation did not influence the phase tracking. This work demonstrated that phase-accurate auditory stimulation can be delivered during home-based sleep interventions with a wearable device also in populations with low-amplitude SW.

### 论文摘要（中文翻译）

> 研究表明，在非快速眼动 (NREM) 睡眠期间，脑电图慢波 (SW) 的听觉刺激在 SW 上相时可以改善认知功能。 SW 增强对于具有低幅度 SW 的受试者（例如老年人或患有帕金森病 (PD) 等神经退行性疾病的患者）尤其理想。然而，现有的估计上相位的算法在低 EEG 幅度和 SW 频率不恒定时相位精度较差。我们引入了两种新颖的算法，用于自主可穿戴设备上的实时脑电图相位估计。该算法基于锁相环（PLL），并且首次基于相位声码器（PV）。我们将这些相位跟踪算法与简单的幅度阈值方法进行了比较。优化的算法针对相位精度、在 20 至 60 微伏之间的 SW 幅度下估计相位的能力以及来自健康老年人和 PD 患者的 324 个记录的 1 Hz 以上的 SW 频率进行了基准测试。此外，这些算法是在可穿戴设备上实现的，并在模拟睡眠脑电图上以及在对帕金森病患者进行记录期间对计算效率和性能进行了评估。所有三种算法在 SW 上升阶段都提供了超过 70% 的刺激触发。 PV 在针对低幅度 SW 和频率高于 1 Hz 的 SW 方面表现出最高的能力。对实时硬件的测试表明，PV和PLL对微控制器负载都有边际影响，而PV的效率比PLL低4%。主动听觉刺激不影响相位跟踪。这项工作表明，在家庭睡眠干预期间，也可以在低振幅 SW 人群中使用可穿戴设备提供相位精确的听觉刺激。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Auditory stimulation of EEG slow waves (SW) during non-rapid eye movement (NREM) sleep has shown to improve cognitive function when it is delivered at the up-phase of SW.
>
> **中文** — 研究表明，在非快速眼动 (NREM) 睡眠期间，脑电图慢波 (SW) 的听觉刺激在 SW 上相时可以改善认知功能。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：联合全局拓扑规划与局部细节决策。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **相对上游的改动**：该工作被标为改进项，直接基线是 `hamt`；阅读消融时应优先判断增益来自新模块、更多数据还是训练预算。


## 局限与争议

模拟器、预定义可导航图和静态扫描会简化真实感知与控制；未见环境得分不能完全代表真实机器人部署能力。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`hamt`。
- 后续工作：`etpnav`、`bevbert`。
- 分类：`improvement`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/cshizhe/VLN-DUET)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：使用官方 simulator、特征文件和评测脚本，分别报告 seen/unseen、SR、SPL 等指标；连续环境还要固定低层控制器。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2203.02354)
- [官方代码仓库](https://github.com/cshizhe/VLN-DUET)
