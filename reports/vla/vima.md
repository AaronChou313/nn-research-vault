# VIMA: General Robot Manipulation with Multimodal Prompts

> `vima` · 2022 · `vla` · `major`

## 标题对照

- **English** — VIMA: General Robot Manipulation with Multimodal Prompts
- **中文** — VIMA：具有多模式提示的通用机器人操作

## 一句话定位

把文本、图像和对象提示交织成多模态 prompt，并以统一策略处理多类桌面操作任务。

## 研究背景与问题

该工作位于视觉语言动作路线，难点是把互联网语义知识落到具身状态和连续、实时、可执行的控制信号。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Yunfan Jiang、Agrim Gupta、Zichen Zhang、Guanzhi Wang、Yongqiang Dou、Yanjun Chen、Li Fei-Fei、Anima Anandkumar、Yuke Zhu、Linxi Fan。

## 核心方法

从技术脉络看，核心设计可以概括为：把文本、图像和对象提示交织成多模态 prompt，并以统一策略处理多类桌面操作任务。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — Accordingly, we develop a new simulation benchmark that consists of thousands of procedurally-generated tabletop tasks with multimodal prompts, 600K+ expert trajectories for imitation learning, and a four-level evaluation protocol for systematic generalization.
>
> **中文** — 因此，我们开发了一个新的模拟基准，其中包含数千个程序生成的带有多模式提示的桌面任务、用于模仿学习的 60 万多个专家轨迹以及用于系统泛化的四级评估协议。

### 论文摘要（英文原文）

> Prompt-based learning has emerged as a successful paradigm in natural language processing, where a single general-purpose language model can be instructed to perform any task specified by input prompts. Yet task specification in robotics comes in various forms, such as imitating one-shot demonstrations, following language instructions, and reaching visual goals. They are often considered different tasks and tackled by specialized models. We show that a wide spectrum of robot manipulation tasks can be expressed with multimodal prompts, interleaving textual and visual tokens. Accordingly, we develop a new simulation benchmark that consists of thousands of procedurally-generated tabletop tasks with multimodal prompts, 600K+ expert trajectories for imitation learning, and a four-level evaluation protocol for systematic generalization. We design a transformer-based robot agent, VIMA, that processes these prompts and outputs motor actions autoregressively. VIMA features a recipe that achieves strong model scalability and data efficiency. It outperforms alternative designs in the hardest zero-shot generalization setting by up to $2.9\times$ task success rate given the same training data. With $10\times$ less training data, VIMA still performs $2.7\times$ better than the best competing variant. Code and video demos are available at https://vimalabs.github.io/

### 论文摘要（中文翻译）

> 基于提示的学习已成为自然语言处理中的成功范例，其中可以指示单个通用语言模型执行输入提示指定的任何任务。然而，机器人技术中的任务规范有多种形式，例如模仿一次性演示、遵循语言指令以及达到视觉目标。它们通常被认为是不同的任务并由专门的模型来处理。我们证明，可以通过多模式提示、交错的文本和视觉标记来表达广泛的机器人操作任务。因此，我们开发了一个新的模拟基准，其中包含数千个程序生成的带有多模式提示的桌面任务、用于模仿学习的 60 万多个专家轨迹以及用于系统泛化的四级评估协议。我们设计了一个基于变压器的机器人代理 VIMA，它可以处理这些提示并以自回归方式输出运动动作。 VIMA 具有实现强大模型可扩展性和数据效率的秘诀。在给定相同训练数据的情况下，它在最难的零样本泛化设置中优于替代设计，任务成功率高达 $2.9\times$。训练数据减少了 10 倍，VIMA 的性能仍然比最佳竞争变体好 2.7 倍。代码和视频演示可在 https://vimalabs.github.io/ 获取

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — We show that a wide spectrum of robot manipulation tasks can be expressed with multimodal prompts, interleaving textual and visual tokens.
>
> **中文** — 我们证明，可以通过多模式提示、交错的文本和视觉标记来表达广泛的机器人操作任务。

> **English** — VIMA features a recipe that achieves strong model scalability and data efficiency.
>
> **中文** — VIMA 具有实现强大模型可扩展性和数据效率的秘诀。

> **English** — It outperforms alternative designs in the hardest zero-shot generalization setting by up to $2.9\times$ task success rate given the same training data.
>
> **中文** — 在给定相同训练数据的情况下，它在最难的零样本泛化设置中优于替代设计，任务成功率高达 $2.9\times$。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：把文本、图像和对象提示交织成多模态 prompt，并以统一策略处理多类桌面操作任务。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

机器人数据规模远小于网络数据，动作空间又依赖硬件；跨形态迁移、闭环安全、时延与失败恢复仍是主要边界。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`transformer`、`clip`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/vimalabs/VIMA)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：记录机器人本体、相机标定、控制频率、动作表示、动作块长度和数据混合比例；离线指标不能替代真实闭环成功率。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2210.03094)
- [官方代码仓库](https://github.com/vimalabs/VIMA)
