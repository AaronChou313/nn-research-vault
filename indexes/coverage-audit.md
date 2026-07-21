# 覆盖审计

本页列出相对原始 84 节点新增的工作及纳入理由。它用于年度复核：新增项可被升级、降级或移除，但必须留下理由。

| 年份 | 分支 | 补充工作 | 类型 | 纳入理由 |
|---:|---|---|---|---|
| 2013 | `nn` | [Playing Atari with Deep Reinforcement Learning](../reports/nn/dqn.md) | `milestone` | 以卷积网络近似动作价值函数，并通过经验回放和目标网络稳定训练，开启深度强化学习的通用感知控制路线。 |
| 2013 | `nn` | [Auto-Encoding Variational Bayes](../reports/nn/vae.md) | `milestone` | 把变分推断改写为可反向传播的重参数化估计器，使神经网络能够端到端学习连续潜变量生成模型。 |
| 2014 | `nn` | [Improving Neural Networks by Preventing Co-adaptation of Feature Detectors](../reports/nn/dropout.md) | `major` | 训练时随机屏蔽神经元，近似集成大量子网络并抑制特征共适应，成为深网早期最重要的正则化方法之一。 |
| 2014 | `nn` | [Generative Adversarial Networks](../reports/nn/gan.md) | `milestone` | 用生成器与判别器的极小极大博弈学习隐式数据分布，建立不依赖显式似然的生成建模范式。 |
| 2015 | `nn` | [Adam](../reports/nn/adam.md) | `milestone` | 为每个参数维护梯度一阶与二阶矩的指数移动平均，并进行偏差校正，成为大规模神经网络最常用的自适应优化器之一。 |
| 2015 | `nn` | [Batch Normalization](../reports/nn/batchnorm.md) | `major` | 在小批量统计量上标准化中间激活，显著放宽学习率和初始化约束，并改变深层网络的标准训练配方。 |
| 2015 | `nn` | [U-Net](../reports/nn/unet.md) | `major` | 用对称编码器—解码器和跨层跳跃连接融合语义与定位细节，建立后来广泛迁移到分割和扩散模型的 U 形骨干。 |
| 2016 | `nn` | [Mastering the Game of Go with Deep Neural Networks and Tree Search](../reports/nn/alphago.md) | `milestone` | 把策略网络、价值网络、强化学习与蒙特卡洛树搜索组合成完整决策系统，证明深网可进入超大离散规划空间。 |
| 2016 | `nn` | [Layer Normalization](../reports/nn/layernorm.md) | `milestone` | 在单个样本的特征维度上归一化激活，摆脱批量统计依赖，成为循环网络和 Transformer 的关键稳定训练组件。 |
| 2017 | `llm` | [Deep Reinforcement Learning from Human Preferences](../reports/llm/humanprefs.md) | `milestone` | 从人类对轨迹片段的偏好比较学习奖励模型，再优化策略，使难以手写的目标可以由人类反馈间接指定，是现代 RLHF 的直接上游。 |
| 2018 | `llm` | [Deep Contextualized Word Representations](../reports/llm/elmo.md) | `major` | 从双向语言模型的多层隐状态构造上下文化词表示，弥合静态词向量与整模型预训练之间的关键阶段。 |
| 2018 | `wm` | [Deep Reinforcement Learning in a Handful of Trials using Probabilistic Dynamics Models](../reports/wm/pets.md) | `major` | 以概率集成动力学显式表示认知与随机不确定性，并用模型预测控制在少量真实交互下完成连续控制。 |
| 2019 | `llm` | [Language Models are Unsupervised Multitask Learners](../reports/llm/gpt2.md) | `major` | 扩大自回归 Transformer 后发现多任务能力可由纯语言建模诱导，为 GPT-3 的上下文学习结论提供直接前驱。 |
| 2019 | `llm` | [RoBERTa](../reports/llm/roberta.md) | `improvement` | 系统重审 BERT 的训练时长、批量、数据量和掩码策略，说明许多增益来自训练配方而非新架构。 |
| 2019 | `vlm` | [VisualBERT](../reports/vlm/visualbert.md) | `major` | 把区域视觉特征与文本 token 放入单流 Transformer，验证 BERT 式联合编码可迁移到多类视觉语言任务。 |
| 2019 | `vln` | [Learning to Navigate Unseen Environments](../reports/vln/envdrop.md) | `major` | 用环境一致的特征丢弃模拟未见环境，并结合回译构造新路径—指令数据，直接针对 VLN 泛化鸿沟。 |
| 2019 | `wm` | [When to Trust Your Model](../reports/wm/mbpo.md) | `milestone` | 只使用短模型 rollout 扩充真实经验，以理论和实验平衡模型偏差与数据效率，形成实用的 model-based/model-free 混合范式。 |
| 2019 | `wm` | [Model-Based Reinforcement Learning for Atari](../reports/wm/simple.md) | `major` | 学习像素级视频模型并在生成经验上训练策略，系统检验模型式方法在 Atari 上的样本效率与模型偏差。 |
| 2020 | `llm` | [Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer](../reports/llm/t5.md) | `milestone` | 把分类、翻译、摘要等任务统一为文本到文本接口，并通过大规模对照研究梳理预训练目标、数据和规模。 |
| 2020 | `nn` | [Denoising Diffusion Probabilistic Models](../reports/nn/ddpm.md) | `milestone` | 把逐步加噪的前向过程与学习去噪的反向过程结合，形成稳定、高质量且可扩展的扩散生成模型基础。 |
| 2020 | `vlm` | [Oscar](../reports/vlm/oscar.md) | `improvement` | 把对象标签作为视觉与文本之间的语义锚点，降低跨模态对齐难度并改进多项理解和生成任务。 |
| 2020 | `vlm` | [UNITER](../reports/vlm/uniter.md) | `milestone` | 在单流跨模态 Transformer 中联合图文匹配、掩码建模和词区对齐，形成早期 VLP 的强标准配方。 |
| 2020 | `vln` | [Beyond the Nav-Graph](../reports/vln/vlnce.md) | `benchmark` | 把离散全景图上的 VLN 推进到连续 3D 环境和低层动作空间，暴露导航图假设与真实机器人控制之间的差距。 |
| 2021 | `llm` | [LoRA](../reports/llm/lora.md) | `milestone` | 冻结预训练权重，仅学习低秩增量矩阵，以很小的可训练参数和存储成本适配大模型。 |
| 2021 | `llm` | [Switch Transformers](../reports/llm/switch.md) | `major` | 以每个 token 路由到单个专家的稀疏 MoE 提高参数容量，同时控制单次前向的计算量。 |
| 2021 | `vlm` | [Align before Fuse](../reports/vlm/albef.md) | `milestone` | 先用对比目标对齐单模态表示，再进行跨模态融合，并用动量教师缓解网络图文对噪声。 |
| 2021 | `vln` | [Airbert](../reports/vln/airbert.md) | `major` | 从房源图文构造室内环境代理数据，并设计轨迹级预训练任务以缩小通用图文预训练与 VLN 的领域差距。 |
| 2022 | `llm` | [PaLM](../reports/llm/palm.md) | `major` | 用 Pathways 扩展稠密 Transformer 训练，系统展示规模对多语言、代码与推理能力的影响。 |
| 2022 | `llm` | [Self-Consistency Improves Chain of Thought Reasoning in Language Models](../reports/llm/selfconsistency.md) | `improvement` | 对同一问题采样多条推理链并对最终答案投票，以测试时计算换取更稳健的复杂推理。 |
| 2022 | `nn` | [High-Resolution Image Synthesis with Latent Diffusion Models](../reports/nn/latentdiffusion.md) | `major` | 在感知压缩后的潜空间执行扩散，并以交叉注意力接入文本等条件，使高分辨率生成的成本显著下降。 |
| 2022 | `nn` | [Masked Autoencoders Are Scalable Vision Learners](../reports/nn/mae.md) | `major` | 随机遮挡大比例图像 patch，只编码可见部分并以轻量解码器重建像素，形成简单、可扩展的视觉自监督预训练方案。 |
| 2022 | `vla` | [BC-Z](../reports/vla/bcz.md) | `major` | 用语言和视频目标条件化大规模行为克隆策略，研究机器人对未见任务描述的零样本组合泛化。 |
| 2022 | `vla` | [VIMA](../reports/vla/vima.md) | `major` | 把文本、图像和对象提示交织成多模态 prompt，并以统一策略处理多类桌面操作任务。 |
| 2022 | `vlm` | [CoCa](../reports/vlm/coca.md) | `major` | 在同一模型中联合图文对比与自回归描述目标，兼顾零样本识别、跨模态理解和生成。 |
| 2022 | `vlm` | [PaLI](../reports/vlm/pali.md) | `major` | 联合扩展视觉与语言组件，并以统一生成接口覆盖多语言视觉问答、描述、OCR 和定位任务。 |
| 2022 | `wm` | [Transformers are Sample-Efficient World Models](../reports/wm/iris.md) | `major` | 用离散自编码器和自回归 Transformer 构建像素世界模型，并在想象轨迹中训练 Atari 策略。 |
| 2022 | `wm` | [Temporal Difference Learning for Model Predictive Control](../reports/wm/tdmpc.md) | `milestone` | 联合学习潜在动力学、奖励与价值，并在潜空间执行短视野规划，把时序差分学习与 MPC 紧密结合。 |
| 2023 | `llm` | [Constitutional AI](../reports/llm/constitutionalai.md) | `major` | 用显式原则指导模型自我批评、修订和 AI 偏好反馈，减少无害性训练对逐条人工标签的依赖。 |
| 2023 | `llm` | [Llama 2](../reports/llm/llama2.md) | `major` | 公开基础与对话模型及较完整的训练和安全评估说明，推动开放权重 LLM 的研究与部署生态。 |
| 2023 | `llm` | [Mistral 7B](../reports/llm/mistral7b.md) | `major` | 以分组查询注意力和滑动窗口注意力实现强性能与较低推理成本，代表高效开放小模型路线。 |
| 2023 | `llm` | [ReAct](../reports/llm/react.md) | `milestone` | 交错生成推理轨迹与环境动作，使语言模型能查询外部信息、更新状态并形成可检查的智能体循环。 |
| 2023 | `llm` | [Toolformer](../reports/llm/toolformer.md) | `major` | 让模型自行生成并筛选 API 调用示例，把工具使用转化为自监督语言建模数据。 |
| 2023 | `vla` | [Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware](../reports/vla/act.md) | `major` | 通过动作分块 Transformer 和条件 VAE 学习双臂长时程精细操作，同时展示低成本遥操作数据采集方案。 |
| 2023 | `vla` | [Diffusion Policy](../reports/vla/diffusionpolicy.md) | `milestone` | 将机器人策略表示为条件动作扩散过程，能建模多峰动作分布并以动作块实现平滑闭环控制。 |
| 2023 | `vla` | [RoboCat](../reports/vla/robocat.md) | `major` | 在多机器人、多任务数据上训练统一策略，并把新任务微调产生的数据回灌到通用模型形成自我改进循环。 |
| 2023 | `vlm` | [Language Is Not All You Need](../reports/vlm/kosmos1.md) | `major` | 把连续感知信号嵌入语言模型输入，展示多模态上下文学习、OCR、视觉问答与具身任务的统一趋势。 |
| 2023 | `vlm` | [MiniGPT-4](../reports/vlm/minigpt4.md) | `improvement` | 用轻量投影层连接冻结视觉编码器与冻结对话 LLM，证明少量高质量对齐数据可显著改善多模态对话。 |
| 2023 | `vlm` | [Qwen-VL](../reports/vlm/qwenvl.md) | `major` | 在通用图文理解之外显式支持框坐标定位、细粒度文字读取和多语言交互，扩展开源 VLM 的任务表面。 |
| 2023 | `vln` | [BEVBert](../reports/vln/bevbert.md) | `major` | 把历史观测聚合为鸟瞰多模态地图并进行地图级预训练，使语言、局部语义和全局空间结构直接交互。 |
| 2023 | `vln` | [ETPNav](../reports/vln/etpnav.md) | `major` | 在线构建并更新拓扑图，在连续环境中分离全局规划与局部控制，增强长程决策和避障。 |
| 2023 | `wm` | [UniSim](../reports/wm/unisim.md) | `major` | 从真实驾驶日志生成可控多传感器观测，并支持闭环改变自车与场景，用于自动驾驶策略训练和测试。 |
| 2024 | `llm` | [DeepSeek-V3 Technical Report](../reports/llm/deepseekv3.md) | `major` | 以 MoE、无辅助损失负载均衡和多 token 预测提高训练效率，是 DeepSeek-R1 的基础模型前驱。 |
| 2024 | `llm` | [The Llama 3 Herd of Models](../reports/llm/llama3.md) | `major` | 通过更大且严格治理的数据、长上下文和后训练配方系统升级开放模型族，并公开较完整的模型卡。 |
| 2024 | `vla` | [CogACT](../reports/vla/cogact.md) | `major` | 用 VLM 负责认知表征、扩散动作头负责连续控制，显式分离语义推理与高频动作生成。 |
| 2024 | `vla` | [RT-H](../reports/vla/rth.md) | `improvement` | 在 RT-2 类策略中引入语言动作层级，让模型先预测中间语言动作再生成控制，从而提升可干预性和组合泛化。 |
| 2024 | `vlm` | [InternVL](../reports/vlm/internvl.md) | `major` | 先把视觉编码器扩展到大规模，再以对比和生成目标对齐语言模型，探索视觉侧与语言侧共同扩展。 |
| 2024 | `vln` | [Towards Learning a Generalist Model for Embodied Navigation](../reports/vln/navillm.md) | `major` | 以统一语言接口和多任务指令微调覆盖对象目标、图像目标与语言指令导航，代表导航基础模型路线。 |
| 2024 | `wm` | [Diffusion Models Are Real-Time Game Engines](../reports/wm/gamengen.md) | `major` | 以扩散模型根据动作实时生成 DOOM 画面，展示神经生成模型可近似完整交互式游戏引擎。 |
| 2024 | `wm` | [Oasis](../reports/wm/oasis.md) | `system` | 以键鼠动作条件化的自回归潜扩散模型实时生成可玩的开放世界画面，是公开权重的系统演示但没有同行评审论文。 |
| 2024 | `wm` | [Revisiting Feature Prediction for Learning Visual Representations from Video](../reports/wm/vjepa.md) | `major` | 不重建像素，而在潜表示空间预测被遮挡的视频区域，探索以抽象预测替代生成细节的世界表征路线。 |
| 2025 | `vla` | [FAST](../reports/vla/fast.md) | `major` | 通过频域压缩与自回归 token 化减少连续动作序列长度，缓解 VLA 动作离散化的训练和推理负担。 |
| 2025 | `vlm` | [Qwen2.5-VL Technical Report](../reports/vlm/qwen25vl.md) | `improvement` | 在 Qwen2-VL 动态分辨率基础上强化文档、长视频、视觉定位与结构化输出，并改进视觉位置建模。 |
| 2025 | `wm` | [V-JEPA 2](../reports/wm/vjepa2.md) | `major` | 在大规模视频潜表示预测基础上加入动作条件化世界模型，并展示少量机器人数据下的理解、预测和规划迁移。 |
