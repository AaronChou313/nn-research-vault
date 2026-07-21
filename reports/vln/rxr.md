# Room-Across-Room: Multilingual Vision-and-Language Navigation with Dense Spatiotemporal Grounding

> `rxr` · 2020 · `vln` · `benchmark` · 原始脉络节点

## 一句话定位

把 VLN 扩展到多语言、长路径和细粒度时空对齐。

## 研究背景与问题

该工作位于视觉语言导航路线，必须把自然语言指令、第一视角观测、空间记忆和序列动作闭环起来。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Alexander Ku、Peter Anderson、Roma Patel、Eugene Ie、Jason Baldridge。

## 核心方法

从技术脉络看，核心设计可以概括为：把 VLN 扩展到多语言、长路径和细粒度时空对齐。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> We introduce Room-Across-Room (RxR), a new Vision-and-Language Navigation (VLN) dataset.

### 论文摘要（英文原文）

> We introduce Room-Across-Room (RxR), a new Vision-and-Language Navigation (VLN) dataset. RxR is multilingual (English, Hindi, and Telugu) and larger (more paths and instructions) than other VLN datasets. It emphasizes the role of language in VLN by addressing known biases in paths and eliciting more references to visible entities. Furthermore, each word in an instruction is time-aligned to the virtual poses of instruction creators and validators. We establish baseline scores for monolingual and multilingual settings and multitask learning when including Room-to-Room annotations. We also provide results for a model that learns from synchronized pose traces by focusing only on portions of the panorama attended to in human demonstrations. The size, scope and detail of RxR dramatically expands the frontier for research on embodied language agents in simulated, photo-realistic environments.

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> We also provide results for a model that learns from synchronized pose traces by focusing only on portions of the panorama attended to in human demonstrations.

> The size, scope and detail of RxR dramatically expands the frontier for research on embodied language agents in simulated, photo-realistic environments.

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：把 VLN 扩展到多语言、长路径和细粒度时空对齐。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `benchmark`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

模拟器、预定义可导航图和静态扫描会简化真实感知与控制；未见环境得分不能完全代表真实机器人部署能力。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`r2r`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`benchmark`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：使用官方 simulator、特征文件和评测脚本，分别报告 seen/unseen、SR、SPL 等指标；连续环境还要固定低层控制器。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2010.07954)
- 官方代码：未确认。
