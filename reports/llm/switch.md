# Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity

> `switch` · 2021 · `llm` · `major`

## 标题对照

- **English** — Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity
- **中文** — 开关变压器：通过简单高效的稀疏性扩展到万亿参数模型

## 一句话定位

以每个 token 路由到单个专家的稀疏 MoE 提高参数容量，同时控制单次前向的计算量。

## 研究背景与问题

该工作位于语言模型路线，核心变量通常是预训练目标、模型/数据规模、适配方式、对齐或测试时推理。 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：William Fedus、Barret Zoph、Noam Shazeer。

## 核心方法

从技术脉络看，核心设计可以概括为：以每个 token 路由到单个专家的稀疏 MoE 提高参数容量，同时控制单次前向的计算量。 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

> **English** — Mixture of Experts (MoE) defies this and instead selects different parameters for each incoming example.
>
> **中文** — 专家混合 (MoE) 违背了这一点，而是为每个传入的示例选择不同的参数。

> **English** — The result is a sparsely-activated model -- with outrageous numbers of parameters -- but a constant computational cost.
>
> **中文** — 结果是一个稀疏激活的模型——参数数量惊人——但计算成本恒定。

### 论文摘要（英文原文）

> In deep learning, models typically reuse the same parameters for all inputs. Mixture of Experts (MoE) defies this and instead selects different parameters for each incoming example. The result is a sparsely-activated model -- with outrageous numbers of parameters -- but a constant computational cost. However, despite several notable successes of MoE, widespread adoption has been hindered by complexity, communication costs and training instability -- we address these with the Switch Transformer. We simplify the MoE routing algorithm and design intuitive improved models with reduced communication and computational costs. Our proposed training techniques help wrangle the instabilities and we show large sparse models may be trained, for the first time, with lower precision (bfloat16) formats. We design models based off T5-Base and T5-Large to obtain up to 7x increases in pre-training speed with the same computational resources. These improvements extend into multilingual settings where we measure gains over the mT5-Base version across all 101 languages. Finally, we advance the current scale of language models by pre-training up to trillion parameter models on the "Colossal Clean Crawled Corpus" and achieve a 4x speedup over the T5-XXL model.

### 论文摘要（中文翻译）

> 在深度学习中，模型通常对所有输入重用相同的参数。专家混合 (MoE) 违背了这一点，而是为每个传入的示例选择不同的参数。结果是一个稀疏激活的模型——参数数量惊人——但计算成本恒定。然而，尽管 MoE 取得了一些显着的成功，但复杂性、通信成本和培训不稳定阻碍了广泛采用 - 我们通过 Switch Transformer 解决这些问题。我们简化了 MoE 路由算法，并设计了直观的改进模型，降低了通信和计算成本。我们提出的训练技术有助于解决不稳定性问题，并且我们首次展示了大型稀疏模型可以使用较低精度（bfloat16）格式进行训练。我们基于 T5-Base 和 T5-Large 设计模型，以在相同的计算资源下获得高达 7 倍的预训练速度提升。这些改进扩展到多语言设置，我们在所有 101 种语言中衡量 mT5-Base 版本的增益。最后，我们通过在“Colossal Clean Crawled Corpus”上预训练多达万亿参数的模型来推进当前语言模型的规模，并实现比 T5-XXL 模型 4 倍的加速。

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

> **English** — We simplify the MoE routing algorithm and design intuitive improved models with reduced communication and computational costs.
>
> **中文** — 我们简化了 MoE 路由算法，并设计了直观的改进模型，降低了通信和计算成本。

> **English** — Our proposed training techniques help wrangle the instabilities and we show large sparse models may be trained, for the first time, with lower precision (bfloat16) formats.
>
> **中文** — 我们提出的训练技术有助于解决不稳定性问题，并且我们首次展示了大型稀疏模型可以使用较低精度（bfloat16）格式进行训练。

> **English** — These improvements extend into multilingual settings where we measure gains over the mT5-Base version across all 101 languages.
>
> **中文** — 这些改进扩展到多语言设置，我们在所有 101 种语言中衡量 mT5-Base 版本的增益。

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：以每个 token 路由到单个专家的稀疏 MoE 提高参数容量，同时控制单次前向的计算量。
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
- **分级依据**：该工作被标为 `major`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。


## 局限与争议

预训练数据、算力和后训练细节往往难以完全复现；基准增益也不能自动推出事实可靠性、安全性或真实任务泛化。 此外，本条目的结论强度受 `paper_status=verified` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：`transformer`、`scaling`。
- 后续工作：`deepseekv3`。
- 分类：`major`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：[作者/机构官方实现](https://github.com/tensorflow/mesh)。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：记录 tokenizer、语料版本、有效 token 数、上下文长度和后训练阶段；基础模型、指令模型与解码策略必须分开比较。

## 一手来源

- [论文原文或官方技术材料](https://arxiv.org/abs/2101.03961)
- [官方代码仓库](https://github.com/tensorflow/mesh)
