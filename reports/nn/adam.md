# Adam: A Method for Stochastic Optimization

> `adam` · 2015 · `nn` · `milestone`

## 标题对照

- **English** — Adam: A Method for Stochastic Optimization
- **中文** — Adam：随机优化的方法

## 一句话定位

为每个参数维护梯度一阶与二阶矩的指数移动平均，并进行偏差校正，成为大规模神经网络最常用的自适应优化器之一。

## 研究背景与问题

该工作位于通用神经网络主干，关注表示能力、可优化性、生成建模或从高维感知到决策的基本机制。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：Diederik P. Kingma、Jimmy Ba。

## 核心方法

从技术脉络看，核心设计可以概括为：为每个参数维护梯度一阶与二阶矩的指数移动平均，并进行偏差校正，成为大规模神经网络最常用的自适应优化器之一。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — We introduce Adam, an algorithm for first-order gradient-based optimization of stochastic objective functions, based on adaptive estimates of lower-order moments.
>
> **中文** — 我们引入 Adam，一种基于低阶矩自适应估计的随机目标函数一阶梯度优化算法。

> **English** — Finally, we discuss AdaMax, a variant of Adam based on the infinity norm.
>
> **中文** — 最后，我们讨论 AdaMax，它是 Adam 基于无穷范数的变体。

### 论文摘要（英文原文）

> We introduce Adam, an algorithm for first-order gradient-based optimization of stochastic objective functions, based on adaptive estimates of lower-order moments. The method is straightforward to implement, is computationally efficient, has little memory requirements, is invariant to diagonal rescaling of the gradients, and is well suited for problems that are large in terms of data and/or parameters. The method is also appropriate for non-stationary objectives and problems with very noisy and/or sparse gradients. The hyper-parameters have intuitive interpretations and typically require little tuning. Some connections to related algorithms, on which Adam was inspired, are discussed. We also analyze the theoretical convergence properties of the algorithm and provide a regret bound on the convergence rate that is comparable to the best known results under the online convex optimization framework. Empirical results demonstrate that Adam works well in practice and compares favorably to other stochastic optimization methods. Finally, we discuss AdaMax, a variant of Adam based on the infinity norm.

### 论文摘要（中文翻译）

> 我们引入 Adam，一种基于低阶矩自适应估计的随机目标函数一阶梯度优化算法。该方法实现简单，计算效率高，内存需求小，对梯度的对角线重新缩放具有不变性，并且非常适合数据和/或参数较大的问题。该方法还适用于非平稳目标以及具有非常嘈杂和/或稀疏梯度的问题。超参数具有直观的解释，通常需要很少的调整。讨论了 Adam 受到启发的与相关算法的一些联系。我们还分析了该算法的理论收敛特性，并提供了收敛速度的遗憾界限，该收敛速度与在线凸优化框架下的最佳已知结果相当。实证结果表明 Adam 在实践中效果良好，并且与其他随机优化方法相比具有优势。最后，我们讨论 AdaMax，它是 Adam 基于无穷范数的变体。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — Empirical results demonstrate that Adam works well in practice and compares favorably to other stochastic optimization methods.
>
> **中文** — 实证结果表明 Adam 在实践中效果良好，并且与其他随机优化方法相比具有优势。

> **English** — Finally, we discuss AdaMax, a variant of Adam based on the infinity norm.
>
> **中文** — 最后，我们讨论 AdaMax，它是 Adam 基于无穷范数的变体。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：为每个参数维护梯度一阶与二阶矩的指数移动平均，并进行偏差校正，成为大规模神经网络最常用的自适应优化器之一。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `milestone`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

结果通常依赖特定数据分布、网络规模和优化配方；方法是否在不同模态与规模下保持优势，需要由后续工作检验。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`backprop`。
- 后续工作：见后续增量更新与引用网络。
- 分类：`milestone`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：未确认作者官方开源实现。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：固定数据划分与增强策略，报告参数量、训练步数、优化器和随机种子；生成模型还要分别评估保真度、覆盖度和采样成本。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/1412.6980)
- 官方代码：未确认。
