# A Generalist Agent

> `gato` · 2022 · `vla` · `milestone`

## 标题对照

- **English** — A Generalist Agent
- **中文** — 多面手代理

## 一句话定位

把文本、图像、游戏与机器人动作统一为 token 序列，具身动作路线由 VLM 分枝。

## 研究背景与问题

该工作位于视觉语言动作路线，难点是把互联网语义知识落到具身状态和连续、实时、可执行的控制信号。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Scott Reed、Konrad Zolna、Emilio Parisotto、Sergio Gomez Colmenarejo、Alexander Novikov、Gabriel Barth-Maron、Mai Gimenez、Yury Sulsky、Jackie Kay、Jost Tobias Springenberg、Tom Eccles、Jake Bruce 等。

## 核心方法

从技术脉络看，核心设计可以概括为：把文本、图像、游戏与机器人动作统一为 token 序列，具身动作路线由 VLM 分枝。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — The same network with the same weights can play Atari, caption images, chat, stack blocks with a real robot arm and much more, deciding based on its context whether to output text, joint torques, button presses, or other tokens.
>
> **中文** — 具有相同权重的同一网络可以玩 Atari、字幕图像、聊天、用真正的机器人手臂堆叠块等等，并根据其上下文决定是否输出文本、关节扭矩、按钮按下或其他标记。

### 论文摘要（英文原文）

> Inspired by progress in large-scale language modeling, we apply a similar approach towards building a single generalist agent beyond the realm of text outputs. The agent, which we refer to as Gato, works as a multi-modal, multi-task, multi-embodiment generalist policy. The same network with the same weights can play Atari, caption images, chat, stack blocks with a real robot arm and much more, deciding based on its context whether to output text, joint torques, button presses, or other tokens. In this report we describe the model and the data, and document the current capabilities of Gato.

### 论文摘要（中文翻译）

> 受到大规模语言建模进展的启发，我们应用类似的方法来构建超出文本输出领域的单一通用代理。该代理，我们称为 Gato，作为多模式、多任务、多实施例的通才策略。具有相同权重的同一网络可以玩 Atari、字幕图像、聊天、用真正的机器人手臂堆叠块等等，并根据其上下文决定是否输出文本、关节扭矩、按钮按下或其他标记。在本报告中，我们描述了模型和数据，并记录了 Gato 当前的功能。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — The same network with the same weights can play Atari, caption images, chat, stack blocks with a real robot arm and much more, deciding based on its context whether to output text, joint torques, button presses, or other tokens.
>
> **中文** — 具有相同权重的同一网络可以玩 Atari、字幕图像、聊天、用真正的机器人手臂堆叠块等等，并根据其上下文决定是否输出文本、关节扭矩、按钮按下或其他标记。

> **English** — In this report we describe the model and the data, and document the current capabilities of Gato.
>
> **中文** — 在本报告中，我们描述了模型和数据，并记录了 Gato 当前的功能。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：把文本、图像、游戏与机器人动作统一为 token 序列，具身动作路线由 VLM 分枝。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `milestone`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

机器人数据规模远小于网络数据，动作空间又依赖硬件；跨形态迁移、闭环安全、时延与失败恢复仍是主要边界。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`transformer`。
- 后续工作：`robocat`。
- 分类：`milestone`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：记录机器人本体、相机标定、控制频率、动作表示、动作块长度和数据混合比例；离线指标不能替代真实闭环成功率。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2205.06175)
- 官方代码：未确认。
