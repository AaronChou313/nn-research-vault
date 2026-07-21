# 人工智能研究分支发展历程

> 原页面标题：**Ai Research Browser Tree**  
> 来源：`ai-research-browser-tree.html`  
> 共提取 **84** 个研究节点、**6** 条研究分支和 **5** 个时代区间。以下内容来自页面内嵌数据，保留原始年份、名称、标题、链接、说明、分支关系与跨分支影响。

## 研究分支

| 分支键 | 分支名称 | 页面简称 | 父分支 | 分支起点 |
|---|---|---|---|---|
| `wm` | 世界模型 | 世界模型 | 神经网络 | 1990 · Dyna（`dyna`） |
| `nn` | 神经网络 | 神经网络 | —（主干） | 1943 · McCulloch–Pitts（`mcp`） |
| `llm` | 大语言模型 | LLM | 神经网络 | 2003 · Neural LM（`nplm`） |
| `vlm` | 视觉语言模型 | VLM | 大语言模型 | 2014 · Show and Tell（`showtell`） |
| `vln` | 视觉语言导航 | VLN | 视觉语言模型 | 2017 · Room-to-Room（`r2r`） |
| `vla` | 视觉语言动作 | VLA | 视觉语言模型 | 2022 · Gato（`gato`） |

分支谱系：

- 神经网络 → 世界模型
- 神经网络 → 大语言模型（LLM）→ 视觉语言模型（VLM）→ 视觉语言导航（VLN）
- 神经网络 → 大语言模型（LLM）→ 视觉语言模型（VLM）→ 视觉语言动作（VLA）

页面以“如今”作为时间线终点，六条分支均延伸至今。

## 时代划分

1. **基础研究 · 1943—2011**：始于 1943 年的 McCulloch–Pitts（`mcp`）。
2. **深度学习突破 · 2012—2017**：始于 2012 年的 AlexNet（`alexnet`）。
3. **预训练与对齐 · 2018—2021**：始于 2018 年的 GPT-1（`gpt1`）。
4. **基础模型融合 · 2022—2023**：始于 2022 年的 Chinchilla（`chinchilla`）。
5. **推理与具身智能 · 2024—2025**：始于 2024 年的 OpenVLA（`openvla`）。

## 完整时间线

### 基础研究 · 1943—2011

| 时间 | 分支 | 节点（ID） | 研究 / 论文 / 页面 | 说明 | 跨分支影响 | 分枝标记 |
|---|---|---|---|---|---|---|
| 1943 | 神经网络（`nn`） | **McCulloch–Pitts**<br>`mcp` | [A Logical Calculus of Ideas Immanent in Nervous Activity](https://doi.org/10.1007/BF02478259) | 把神经活动抽象成可计算逻辑单元，成为整棵技术树的根。 | — | — |
| 1949 | 神经网络（`nn`） | **Hebbian Learning**<br>`hebb` | [The Organization of Behavior](https://archive.org/details/organizationofbe00hebb) | 提出共同激活导致连接增强的局部学习思想。 | — | — |
| 1958 | 神经网络（`nn`） | **Perceptron**<br>`perceptron` | [The Perceptron](https://doi.org/10.1037/h0042519) | 确立从样本中学习权重的线性分类范式。 | — | — |
| 1969 | 神经网络（`nn`） | **Perceptrons**<br>`perceptrons` | [Perceptrons](https://mitpress.mit.edu/9780262631112/perceptrons/) | 系统揭示单层感知机局限，促使研究寻找多层表示。 | — | — |
| 1980 | 神经网络（`nn`） | **Neocognitron**<br>`neo` | [Neocognitron](https://doi.org/10.1007/BF00344251) | 局部感受野、共享结构与层次特征预示现代 CNN。 | — | — |
| 1982 | 神经网络（`nn`） | **Hopfield Network**<br>`hopfield` | [Neural Networks and Physical Systems with Emergent Collective Computational Abilities](https://doi.org/10.1073/pnas.79.8.2554) | 用能量函数描述联想记忆与网络动力学。 | 世界模型 | — |
| 1986 | 神经网络（`nn`） | **Backpropagation**<br>`backprop` | [Learning Representations by Back-Propagating Errors](https://doi.org/10.1038/323533a0) | 使多层神经网络的端到端训练成为实用方法。 | — | — |
| 1990 | 世界模型（`wm`） | **Dyna**<br>`dyna` | [Dyna: An Integrated Architecture for Learning, Planning, and Reacting](https://www.cs.ualberta.ca/~sutton/papers/sutton-90.pdf) | 把学到的环境模型用于虚拟经验与规划，世界模型路线由此分枝。 | 神经网络 | 分枝：世界模型 |
| 1997 | 神经网络（`nn`） | **LSTM**<br>`lstm` | [Long Short-Term Memory](https://doi.org/10.1162/neco.1997.9.8.1735) | 门控记忆缓解长期依赖问题，长期主导序列建模。 | 大语言模型 | — |
| 1998 | 神经网络（`nn`） | **LeNet-5**<br>`lenet` | [Gradient-Based Learning Applied to Document Recognition](https://doi.org/10.1109/5.726791) | 展示端到端 CNN 在手写识别中的完整工程成功。 | — | — |
| 2003 | 大语言模型（`llm`） | **Neural LM**<br>`nplm` | [A Neural Probabilistic Language Model](https://www.jmlr.org/papers/v3/bengio03a.html) | 用分布式词表示预测下一个词，大语言模型路线由此从通用神经网络主干分枝。 | 神经网络 | 分枝：LLM |
| 2006 | 神经网络（`nn`） | **Deep Belief Nets**<br>`dbn` | [A Fast Learning Algorithm for Deep Belief Nets](https://doi.org/10.1162/neco.2006.18.7.1527) | 逐层预训练重新证明深网络能够有效优化。 | — | — |
| 2009 | 神经网络（`nn`） | **ImageNet**<br>`imagenet` | [ImageNet: A Large-Scale Hierarchical Image Database](https://doi.org/10.1109/CVPR.2009.5206848) | 把大规模数据、模型与统一评测放上同一轨道。 | 视觉语言模型 | — |

### 深度学习突破 · 2012—2017

| 时间 | 分支 | 节点（ID） | 研究 / 论文 / 页面 | 说明 | 跨分支影响 | 分枝标记 |
|---|---|---|---|---|---|---|
| 2012 | 神经网络（`nn`） | **AlexNet**<br>`alexnet` | [ImageNet Classification with Deep Convolutional Neural Networks](https://papers.nips.cc/paper/4824-imagenet-classification-with-deep-convolutional-neural-networks) | GPU、ReLU 与 Dropout 带来 ImageNet 压倒性胜利。 | — | — |
| 2013 | 大语言模型（`llm`） | **word2vec**<br>`w2v` | [Efficient Estimation of Word Representations in Vector Space](https://arxiv.org/abs/1301.3781) | 高效学习具有可计算语义结构的词向量。 | — | — |
| 2014 | 大语言模型（`llm`） | **Seq2Seq**<br>`seq2seq` | [Sequence to Sequence Learning with Neural Networks](https://arxiv.org/abs/1409.3215) | 编码器—解码器建立通用的可变长序列生成框架。 | — | — |
| 2014 | 视觉语言模型（`vlm`） | **Show and Tell**<br>`showtell` | [Show and Tell: A Neural Image Caption Generator](https://arxiv.org/abs/1411.4555) | CNN 编码图像、LSTM 生成描述，视觉语言模型路线从语言模型分枝。 | 神经网络、大语言模型 | 分枝：VLM |
| 2015 | 大语言模型（`llm`） | **Neural Attention**<br>`attention` | [Neural Machine Translation by Jointly Learning to Align and Translate](https://arxiv.org/abs/1409.0473) | 可微注意力让模型按需读取输入，影响 Transformer 与跨模态对齐。 | 视觉语言模型 | — |
| 2015 | 神经网络（`nn`） | **ResNet**<br>`resnet` | [Deep Residual Learning for Image Recognition](https://arxiv.org/abs/1512.03385) | 残差连接使百层网络稳定训练，成为长期视觉骨干。 | 视觉语言模型 | — |
| 2015 | 视觉语言模型（`vlm`） | **VQA**<br>`vqa` | [VQA: Visual Question Answering](https://arxiv.org/abs/1505.00468) | 把图像理解、自然语言问题与开放式回答统一为标准基准。 | — | — |
| 2016 | 世界模型（`wm`） | **Video Prediction**<br>`videopred` | [Unsupervised Learning for Physical Interaction through Video Prediction](https://arxiv.org/abs/1605.07157) | 动作条件视频预测开始直接服务机器人规划。 | 视觉语言动作 | — |
| 2017 | 神经网络（`nn`） | **Transformer**<br>`transformer` | [Attention Is All You Need](https://arxiv.org/abs/1706.03762) | 自注意力取代循环计算，成为六条路线共享的架构底座。 | 大语言模型、视觉语言模型、视觉语言导航、视觉语言动作、世界模型 | — |
| 2017 | 视觉语言导航（`vln`） | **Room-to-Room**<br>`r2r` | [Vision-and-Language Navigation: Interpreting Visually-Grounded Navigation Instructions in Real Environments](https://arxiv.org/abs/1711.07280) | 在 Matterport3D 中建立自然语言指令到第一视角导航的标准任务，VLN 由此分枝。 | 视觉语言模型 | 分枝：VLN |
| 2017 | 世界模型（`wm`） | **I2A**<br>`i2a` | [Imagination-Augmented Agents for Deep Reinforcement Learning](https://arxiv.org/abs/1707.06203) | 智能体学会解读环境模型产生的想象轨迹。 | — | — |

### 预训练与对齐 · 2018—2021

| 时间 | 分支 | 节点（ID） | 研究 / 论文 / 页面 | 说明 | 跨分支影响 | 分枝标记 |
|---|---|---|---|---|---|---|
| 2018 | 大语言模型（`llm`） | **GPT-1**<br>`gpt1` | [Improving Language Understanding by Generative Pre-Training](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf) | 验证生成式预训练后再监督微调的通用迁移能力。 | — | — |
| 2018 | 大语言模型（`llm`） | **BERT**<br>`bert` | [BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding](https://arxiv.org/abs/1810.04805) | 双向掩码预训练把预训练加微调推为 NLP 主流。 | 视觉语言模型、视觉语言导航 | — |
| 2018 | 世界模型（`wm`） | **World Models**<br>`worldmodels` | [World Models](https://arxiv.org/abs/1803.10122) | 以 VAE 压缩视觉、RNN 预测潜在动力学，并在想象环境中训练控制器。 | — | — |
| 2018 | 视觉语言导航（`vln`） | **Speaker–Follower**<br>`speaker` | [Speaker-Follower Models for Vision-and-Language Navigation](https://arxiv.org/abs/1806.02724) | 用指令生成器增强训练数据并改善未见环境泛化。 | — | — |
| 2019 | 视觉语言模型（`vlm`） | **ViLBERT**<br>`vilbert` | [ViLBERT: Pretraining Task-Agnostic Visiolinguistic Representations](https://arxiv.org/abs/1908.02265) | 双流 Transformer 以共同注意力联合建模区域视觉特征与文本。 | — | — |
| 2019 | 视觉语言模型（`vlm`） | **LXMERT**<br>`lxmert` | [LXMERT: Learning Cross-Modality Encoder Representations from Transformers](https://arxiv.org/abs/1908.07490) | 以语言、对象关系和跨模态编码器学习视觉语言连接。 | — | — |
| 2019 | 视觉语言导航（`vln`） | **VLN-BERT**<br>`vlnbert` | [VLN-BERT: A Recurrent Vision-and-Language BERT for Navigation](https://arxiv.org/abs/1909.05029) | 把预训练跨模态 Transformer 引入逐步导航决策。 | — | — |
| 2019 | 世界模型（`wm`） | **PlaNet**<br>`planet` | [Learning Latent Dynamics for Planning from Pixels](https://arxiv.org/abs/1811.04551) | 在紧凑潜在空间学习动力学并在线规划，奠定 Dreamer 路线。 | — | — |
| 2020 | 大语言模型（`llm`） | **GPT-3**<br>`gpt3` | [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165) | 1750 亿参数展示上下文少样本学习，模型转向通用接口。 | — | — |
| 2020 | 大语言模型（`llm`） | **Scaling Laws**<br>`scaling` | [Scaling Laws for Neural Language Models](https://arxiv.org/abs/2001.08361) | 量化损失随参数、数据和算力变化的幂律关系。 | — | — |
| 2020 | 大语言模型（`llm`） | **RAG**<br>`rag` | [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401) | 把外部知识检索与生成结合，形成可更新知识路线。 | — | — |
| 2020 | 神经网络（`nn`） | **ViT**<br>`vit` | [An Image is Worth 16x16 Words](https://arxiv.org/abs/2010.11929) | 把图像切成 patch token，进一步统一视觉与语言架构。 | 视觉语言模型 | — |
| 2020 | 视觉语言导航（`vln`） | **PREVALENT**<br>`prevalent` | [PREVALENT: Learning Transferable Visual Representations for Vision-and-Language Navigation](https://arxiv.org/abs/2004.14973) | 用图像—文本—动作三元组预训练提升未见环境泛化。 | — | — |
| 2020 | 视觉语言导航（`vln`） | **RxR**<br>`rxr` | [Room-Across-Room: Multilingual Vision-and-Language Navigation with Dense Spatiotemporal Grounding](https://arxiv.org/abs/2010.07954) | 把 VLN 扩展到多语言、长路径和细粒度时空对齐。 | — | — |
| 2020 | 世界模型（`wm`） | **Dreamer**<br>`dreamer` | [Dream to Control: Learning Behaviors by Latent Imagination](https://arxiv.org/abs/1912.01603) | 直接在潜在动力学中学习策略，实现纯想象训练。 | — | — |
| 2020 | 世界模型（`wm`） | **MuZero**<br>`muzero` | [Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model](https://arxiv.org/abs/1911.08265) | 不重建观测，只学习适合奖励、价值和树搜索规划的动力学。 | — | — |
| 2021 | 视觉语言模型（`vlm`） | **CLIP**<br>`clip` | [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/abs/2103.00020) | 4 亿图文对比学习形成开放词汇视觉表示。 | 视觉语言导航、视觉语言动作 | — |
| 2021 | 视觉语言模型（`vlm`） | **ALIGN**<br>`align` | [Scaling Up Visual and Vision-Language Representation Learning With Noisy Text Supervision](https://arxiv.org/abs/2102.05918) | 证明十亿级噪声图文对能够通过规模化学习强表示。 | — | — |
| 2021 | 视觉语言导航（`vln`） | **Recurrent VLN-BERT**<br>`recurrentvln` | [A Recurrent Vision-and-Language BERT for Navigation](https://arxiv.org/abs/2011.13922) | 用循环状态把预训练 Transformer 改造成逐步导航策略。 | — | — |
| 2021 | 大语言模型（`llm`） | **FLAN**<br>`flan` | [Finetuned Language Models Are Zero-Shot Learners](https://arxiv.org/abs/2109.01652) | 多任务指令微调显著改善零样本指令遵循。 | — | — |

### 基础模型融合 · 2022—2023

| 时间 | 分支 | 节点（ID） | 研究 / 论文 / 页面 | 说明 | 跨分支影响 | 分枝标记 |
|---|---|---|---|---|---|---|
| 2022 | 大语言模型（`llm`） | **Chinchilla**<br>`chinchilla` | [Training Compute-Optimal Large Language Models](https://arxiv.org/abs/2203.15556) | 指出参数量与训练 token 应近似同比扩展，改变训练配方。 | — | — |
| 2022 | 大语言模型（`llm`） | **Chain-of-Thought**<br>`cot` | [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903) | 用中间步骤提升复杂推理，开启测试时推理研究。 | — | — |
| 2022 | 大语言模型（`llm`） | **InstructGPT**<br>`instructgpt` | [Training Language Models to Follow Instructions with Human Feedback](https://arxiv.org/abs/2203.02155) | 系统化 SFT、奖励模型与 PPO 的 RLHF 流程。 | — | — |
| 2022 | 视觉语言模型（`vlm`） | **Flamingo**<br>`flamingo` | [Flamingo: a Visual Language Model for Few-Shot Learning](https://arxiv.org/abs/2204.14198) | 以门控交叉注意力连接冻结视觉编码器与 LLM。 | 大语言模型 | — |
| 2022 | 视觉语言模型（`vlm`） | **BLIP**<br>`blip` | [BLIP: Bootstrapping Language-Image Pre-training for Unified Vision-Language Understanding and Generation](https://arxiv.org/abs/2201.12086) | 统一理解与生成，并用 caption bootstrapping 清洗图文数据。 | — | — |
| 2022 | 视觉语言动作（`vla`） | **Gato**<br>`gato` | [A Generalist Agent](https://arxiv.org/abs/2205.06175) | 把文本、图像、游戏与机器人动作统一为 token 序列，具身动作路线由 VLM 分枝。 | 大语言模型、视觉语言模型 | 分枝：VLA |
| 2022 | 视觉语言动作（`vla`） | **SayCan**<br>`saycan` | [Do As I Can, Not As I Say: Grounding Language in Robotic Affordances](https://arxiv.org/abs/2204.01691) | 用 LLM 提供任务可用性、机器人价值函数提供动作可行性。 | 大语言模型 | — |
| 2022 | 视觉语言动作（`vla`） | **RT-1**<br>`rt1` | [RT-1: Robotics Transformer for Real-World Control at Scale](https://arxiv.org/abs/2212.06817) | 在真实机器人与 700 多项任务上验证机器人策略规模化。 | — | — |
| 2022 | 视觉语言导航（`vln`） | **HAMT**<br>`hamt` | [History Aware Multimodal Transformer for Vision-and-Language Navigation](https://arxiv.org/abs/2110.13309) | 层次化建模单步、全景与轨迹历史。 | — | — |
| 2022 | 视觉语言导航（`vln`） | **DUET**<br>`duet` | [Think Global, Act Local: Dual-scale Graph Transformer for Vision-and-Language Navigation](https://arxiv.org/abs/2203.02354) | 联合全局拓扑规划与局部细节决策。 | — | — |
| 2022 | 世界模型（`wm`） | **DreamerV2**<br>`dreamerv2` | [Mastering Atari with Discrete World Models](https://arxiv.org/abs/2010.02193) | 离散潜变量世界模型以单一配置取得人类级 Atari 表现。 | — | — |
| 2022.11 | 大语言模型（`llm`） | **ChatGPT**<br>`chatgpt` | [Introducing ChatGPT](https://openai.com/index/chatgpt/) | 把指令对齐、对话交互与规模化部署结合成大众产品。 | — | — |
| 2023 | 大语言模型（`llm`） | **GPT-4**<br>`gpt4` | [GPT-4 Technical Report](https://arxiv.org/abs/2303.08774) | 展示更强推理、可靠性与图像输入能力。 | 视觉语言模型 | — |
| 2023 | 大语言模型（`llm`） | **LLaMA**<br>`llama` | [LLaMA: Open and Efficient Foundation Language Models](https://arxiv.org/abs/2302.13971) | 推动开放权重模型的微调、量化和评测生态。 | — | — |
| 2023 | 大语言模型（`llm`） | **DPO**<br>`dpo` | [Direct Preference Optimization](https://arxiv.org/abs/2305.18290) | 无需显式奖励模型和在线 RL 即可进行偏好对齐。 | — | — |
| 2023 | 视觉语言模型（`vlm`） | **BLIP-2**<br>`blip2` | [BLIP-2: Bootstrapping Language-Image Pre-training with Frozen Image Encoders and Large Language Models](https://arxiv.org/abs/2301.12597) | 用轻量 Q-Former 连接冻结视觉编码器与冻结 LLM。 | — | — |
| 2023 | 视觉语言模型（`vlm`） | **LLaVA**<br>`llava` | [Visual Instruction Tuning](https://arxiv.org/abs/2304.08485) | 用合成视觉指令数据对齐 CLIP 与 Vicuna，确立开源多模态助手配方。 | — | — |
| 2023 | 视觉语言模型（`vlm`） | **InstructBLIP**<br>`instructblip` | [InstructBLIP: Towards General-purpose Vision-Language Models with Instruction Tuning](https://arxiv.org/abs/2305.06500) | 把指令感知引入 Q-Former 的统一多任务调优。 | — | — |
| 2023 | 视觉语言动作（`vla`） | **PaLM-E**<br>`palme` | [PaLM-E: An Embodied Multimodal Language Model](https://arxiv.org/abs/2303.03378) | 把连续传感器嵌入注入 LLM，连接具身规划与多模态理解。 | 大语言模型、视觉语言模型 | — |
| 2023.07 | 视觉语言动作（`vla`） | **RT-2**<br>`rt2` | [RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control](https://arxiv.org/abs/2307.15818) | 首次明确提出 VLA 类别，把机器人动作表示成文本 token。 | 大语言模型、视觉语言模型 | — |
| 2023.10 | 视觉语言动作（`vla`） | **Open X / RT-X**<br>`openx` | [Open X-Embodiment: Robotic Learning Datasets and RT-X Models](https://arxiv.org/abs/2310.08864) | 汇聚 22 种机器人和 60 个数据集，证明跨形态数据正迁移。 | — | — |
| 2023 | 视觉语言导航（`vln`） | **NavGPT**<br>`navgpt` | [NavGPT: Explicit Reasoning in Vision-and-Language Navigation with Large Language Models](https://arxiv.org/abs/2305.16986) | 用 LLM 显式描述、分解并推理导航决策。 | 大语言模型 | — |
| 2023 | 世界模型（`wm`） | **DreamerV3**<br>`dreamerv3` | [Mastering Diverse Domains through World Models](https://arxiv.org/abs/2301.04104) | 固定超参数跨越 150 多项任务，展示世界模型的通用性。 | — | — |
| 2023 | 世界模型（`wm`） | **GAIA-1**<br>`gaia` | [GAIA-1: A Generative World Model for Autonomous Driving](https://arxiv.org/abs/2309.17080) | 联合视频、动作与文本学习现实道路动力学。 | 视觉语言动作 | — |
| 2023 | 世界模型（`wm`） | **DriveDreamer**<br>`drivedreamer` | [DriveDreamer: Towards Real-world-driven World Models for Autonomous Driving](https://arxiv.org/abs/2309.09777) | 把地图、3D 框和驾驶动作纳入可控视频生成。 | 视觉语言动作 | — |

### 推理与具身智能 · 2024—2025

| 时间 | 分支 | 节点（ID） | 研究 / 论文 / 页面 | 说明 | 跨分支影响 | 分枝标记 |
|---|---|---|---|---|---|---|
| 2024 | 视觉语言动作（`vla`） | **OpenVLA**<br>`openvla` | [OpenVLA: An Open-Source Vision-Language-Action Model](https://arxiv.org/abs/2406.09246) | 建立重要的开源 7B VLA 与可复现微调基线。 | — | — |
| 2024 | 视觉语言动作（`vla`） | **Octo**<br>`octo` | [Octo: An Open-Source Generalist Robot Policy](https://arxiv.org/abs/2405.12213) | 支持多种机器人观测与动作空间，并能高效适配新形态。 | — | — |
| 2024 | 视觉语言动作（`vla`） | **π₀**<br>`pi0` | [π₀: A Vision-Language-Action Flow Model for General Robot Control](https://arxiv.org/abs/2410.24164) | 用流匹配生成连续高频动作块，连接语义知识与灵巧控制。 | — | — |
| 2024 | 视觉语言模型（`vlm`） | **Qwen2-VL**<br>`qwen2vl` | [Qwen2-VL: Enhancing Vision-Language Model’s Perception of the World at Any Resolution](https://arxiv.org/abs/2409.12191) | 动态分辨率与多模态位置编码强化图像、视频和文档理解。 | — | — |
| 2024 | 大语言模型（`llm`） | **OpenAI o1**<br>`o1` | [Learning to Reason with LLMs](https://openai.com/index/learning-to-reason-with-llms/) | 用强化学习训练长程推理并扩大测试时计算。 | — | — |
| 2024 | 世界模型（`wm`） | **Genie**<br>`genie` | [Genie: Generative Interactive Environments](https://arxiv.org/abs/2402.15391) | 从无标签视频发现潜在动作并生成可控交互环境。 | — | — |
| 2024 | 世界模型（`wm`） | **Genie 2**<br>`genie2` | [Genie 2: A Large-scale Foundation World Model](https://deepmind.google/discover/blog/genie-2-a-large-scale-foundation-world-model/) | 从提示图像生成可游玩的 3D 动态环境。 | — | — |
| 2024 | 世界模型（`wm`） | **Sora**<br>`sora` | [Video Generation Models as World Simulators](https://openai.com/index/video-generation-models-as-world-simulators/) | 大规模视频生成展示对象持续性、镜头运动与简单物理模拟。 | — | — |
| 2025 | 大语言模型（`llm`） | **DeepSeek-R1**<br>`r1` | [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://arxiv.org/abs/2501.12948) | 展示强化学习可诱发自反思、验证与长链推理。 | — | — |
| 2025 | 视觉语言动作（`vla`） | **Gemini Robotics**<br>`geminirobotics` | [Gemini Robotics Brings AI into the Physical World](https://deepmind.google/discover/blog/gemini-robotics-brings-ai-into-the-physical-world/) | 把 Gemini 多模态推理迁移到机器人动作与多形态控制。 | — | — |
| 2025 | 视觉语言动作（`vla`） | **GR00T N1**<br>`groot` | [GR00T N1: An Open Foundation Model for Generalist Humanoid Robots](https://arxiv.org/abs/2503.14734) | 以双系统架构连接多模态推理与连续人形机器人动作。 | — | — |
| 2025 | 视觉语言动作（`vla`） | **Helix**<br>`helix` | [Helix: A Vision-Language-Action Model for Generalist Humanoid Control](https://www.figure.ai/news/helix) | 以自然语言端到端控制人形机器人上半身协同操作。 | — | — |
| 2025 | 视觉语言动作（`vla`） | **π₀.₅**<br>`pi05` | [π₀.₅: A Vision-Language-Action Model with Open-World Generalization](https://arxiv.org/abs/2504.16054) | 通过异构协同训练聚焦跨家庭环境的开放世界泛化。 | 世界模型 | — |
| 2025 | 世界模型（`wm`） | **Cosmos**<br>`cosmos` | [Cosmos World Foundation Model Platform for Physical AI](https://arxiv.org/abs/2501.03575) | 开放视频世界基础模型与物理数据管线，服务机器人和自动驾驶。 | 视觉语言动作 | — |
| 2025 | 世界模型（`wm`） | **Genie 3**<br>`genie3` | [Genie 3: A New Frontier for World Models](https://deepmind.google/discover/blog/genie-3-a-new-frontier-for-world-models/) | 从文本生成可实时交互、分钟级一致的动态世界。 | — | — |

## 字段说明

- **分支**：节点在页面技术树中的主归属。
- **跨分支影响**：页面 `influence` 字段记录的其他关联或受影响分支；“—”表示未额外标注。
- **分枝标记**：页面在该节点上显示的显式分支标签；“—”表示不是显式分支起点。
- **节点 ID**：页面脚本中用于定位、导航和关联节点的内部标识。
