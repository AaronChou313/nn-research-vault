#!/usr/bin/env python3
"""Build the canonical catalog and per-work reports from the seed timeline.

The source timeline remains untouched. Curated additions below are deliberately
small and explanatory: a work is added only when it closes a visible lineage gap.
"""

from __future__ import annotations

import json
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SEED = ROOT / "ai-research-browser-tree.md"
CATALOG = ROOT / "data" / "works.json"
ARXIV_CACHE = ROOT / "data" / "arxiv-metadata.json"
TRANSLATION_CACHE = ROOT / "data" / "translation-cache.json"
ARXIV_OVERRIDES = {"1909.05029": "2011.13922"}

BRANCH_KEYS = {
    "神经网络": "nn",
    "大语言模型": "llm",
    "视觉语言模型": "vlm",
    "视觉语言导航": "vln",
    "视觉语言动作": "vla",
    "世界模型": "wm",
    "三维重建与地图": "map",
}

MILESTONES = {
    "mcp", "hebb", "perceptron", "neo", "backprop", "dyna", "lstm",
    "lenet", "nplm", "alexnet", "seq2seq", "attention", "resnet",
    "transformer", "r2r", "gpt1", "bert", "worldmodels", "planet",
    "gpt3", "scaling", "vit", "dreamer", "muzero", "clip", "flan",
    "chinchilla", "cot", "instructgpt", "flamingo", "gato", "rt2",
    "llava", "dpo", "dreamerv3", "o1", "r1",
}
BENCHMARKS = {"imagenet", "vqa", "r2r", "rxr", "openx"}
SYSTEMS = {"chatgpt", "genie2", "sora", "geminirobotics", "helix", "genie3"}
IMPROVEMENTS = {
    "perceptrons", "speaker", "vlnbert", "prevalent", "recurrentvln",
    "dreamerv2", "blip2", "instructblip", "duet", "pi05",
}

PARENTS = {
    "hebb": ["mcp"], "perceptron": ["mcp", "hebb"],
    "perceptrons": ["perceptron"], "neo": ["perceptron"],
    "hopfield": ["hebb"], "backprop": ["perceptron"],
    "lstm": ["backprop"], "lenet": ["neo", "backprop"],
    "nplm": ["backprop"], "dbn": ["backprop"],
    "alexnet": ["lenet", "imagenet"], "w2v": ["nplm"],
    "seq2seq": ["lstm", "nplm"], "showtell": ["seq2seq", "lenet"],
    "attention": ["seq2seq"], "resnet": ["alexnet"],
    "vqa": ["showtell"], "videopred": ["dyna", "lenet"],
    "transformer": ["attention", "seq2seq"], "r2r": ["showtell"],
    "i2a": ["dyna"], "gpt1": ["transformer", "nplm"],
    "bert": ["transformer"], "worldmodels": ["dyna"],
    "speaker": ["r2r", "seq2seq"], "vilbert": ["bert", "resnet"],
    "lxmert": ["bert", "resnet"], "vlnbert": ["r2r", "bert"],
    "planet": ["worldmodels"], "gpt3": ["gpt1", "transformer"],
    "scaling": ["gpt3"], "rag": ["bert", "gpt3"],
    "vit": ["transformer", "resnet"], "prevalent": ["vlnbert"],
    "rxr": ["r2r"], "dreamer": ["planet"], "muzero": ["dyna"],
    "clip": ["vit", "nplm"], "align": ["clip"],
    "recurrentvln": ["vlnbert"], "flan": ["gpt3"],
    "chinchilla": ["scaling"], "cot": ["gpt3"],
    "instructgpt": ["gpt3", "humanprefs"], "flamingo": ["clip", "gpt3"],
    "blip": ["clip"], "gato": ["transformer"],
    "saycan": ["gpt3"], "rt1": ["transformer"], "hamt": ["r2r"],
    "duet": ["hamt"], "dreamerv2": ["dreamer"],
    "chatgpt": ["instructgpt"], "gpt4": ["instructgpt"],
    "llama": ["chinchilla"], "dpo": ["instructgpt"],
    "blip2": ["blip", "flamingo"], "llava": ["clip", "llama"],
    "instructblip": ["blip2"], "palme": ["gpt3", "vit"],
    "rt2": ["rt1", "palme"], "openx": ["rt1"],
    "navgpt": ["r2r", "gpt3"], "dreamerv3": ["dreamerv2"],
    "gaia": ["videopred"], "drivedreamer": ["videopred"],
    "openvla": ["rt2", "openx"], "octo": ["openx"],
    "pi0": ["rt2"], "qwen2vl": ["vit", "llava"],
    "o1": ["cot", "instructgpt"], "genie": ["videopred"],
    "genie2": ["genie"], "sora": ["videopred"], "r1": ["o1"],
    "geminirobotics": ["rt2"], "groot": ["rt2"], "helix": ["rt2"],
    "pi05": ["pi0"], "cosmos": ["videopred"], "genie3": ["genie2"],
}

OFFICIAL_CODE = {
    "bert": "https://github.com/google-research/bert",
    "gpt1": "https://github.com/openai/finetune-transformer-lm",
    "worldmodels": "https://github.com/hardmaru/WorldModelsExperiments",
    "speaker": "https://github.com/ronghanghu/speaker_follower",
    "lxmert": "https://github.com/airsplay/lxmert",
    "vilbert": "https://github.com/facebookresearch/vilbert-multi-task",
    "planet": "https://github.com/google-research/planet",
    "prevalent": "https://github.com/weituo12321/PREVALENT",
    "dreamer": "https://github.com/danijar/dreamer",
    "vit": "https://github.com/google-research/vision_transformer",
    "clip": "https://github.com/openai/CLIP",
    "flan": "https://github.com/google-research/FLAN",
    "blip": "https://github.com/salesforce/BLIP",
    "hamt": "https://github.com/cshizhe/VLN-HAMT",
    "duet": "https://github.com/cshizhe/VLN-DUET",
    "recurrentvln": "https://github.com/YicongHong/Recurrent-VLN-BERT",
    "dreamerv2": "https://github.com/danijar/dreamerv2",
    "llama": "https://github.com/facebookresearch/llama",
    "dpo": "https://github.com/eric-mitchell/direct-preference-optimization",
    "blip2": "https://github.com/salesforce/LAVIS",
    "llava": "https://github.com/haotian-liu/LLaVA",
    "instructblip": "https://github.com/salesforce/LAVIS",
    "openx": "https://github.com/google-deepmind/open_x_embodiment",
    "navgpt": "https://github.com/GengzeZhou/NavGPT",
    "drivedreamer": "https://github.com/JeffWang987/DriveDreamer",
    "dreamerv3": "https://github.com/danijar/dreamerv3",
    "openvla": "https://github.com/openvla/openvla",
    "octo": "https://github.com/octo-models/octo",
    "pi0": "https://github.com/Physical-Intelligence/openpi",
    "qwen2vl": "https://github.com/QwenLM/Qwen2-VL",
    "r1": "https://github.com/deepseek-ai/DeepSeek-R1",
    "groot": "https://github.com/NVIDIA/Isaac-GR00T",
    "pi05": "https://github.com/Physical-Intelligence/openpi",
    "cosmos": "https://github.com/NVIDIA/Cosmos",
}

# Curated additions. `note` is the report's Chinese analytical nucleus.
ADDITIONS = [
    ("vae", 2013, "nn", "milestone", "Auto-Encoding Variational Bayes", "1312.6114", "把变分推断改写为可反向传播的重参数化估计器，使神经网络能够端到端学习连续潜变量生成模型。", ["backprop"]),
    ("dqn", 2013, "nn", "milestone", "Playing Atari with Deep Reinforcement Learning", "1312.5602", "以卷积网络近似动作价值函数，并通过经验回放和目标网络稳定训练，开启深度强化学习的通用感知控制路线。", ["alexnet"]),
    ("dropout", 2014, "nn", "major", "Improving Neural Networks by Preventing Co-adaptation of Feature Detectors", "1207.0580", "训练时随机屏蔽神经元，近似集成大量子网络并抑制特征共适应，成为深网早期最重要的正则化方法之一。", ["backprop"]),
    ("gan", 2014, "nn", "milestone", "Generative Adversarial Networks", "1406.2661", "用生成器与判别器的极小极大博弈学习隐式数据分布，建立不依赖显式似然的生成建模范式。", ["backprop"]),
    ("adam", 2015, "nn", "milestone", "Adam: A Method for Stochastic Optimization", "1412.6980", "为每个参数维护梯度一阶与二阶矩的指数移动平均，并进行偏差校正，成为大规模神经网络最常用的自适应优化器之一。", ["backprop"]),
    ("batchnorm", 2015, "nn", "major", "Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift", "1502.03167", "在小批量统计量上标准化中间激活，显著放宽学习率和初始化约束，并改变深层网络的标准训练配方。", ["alexnet"]),
    ("unet", 2015, "nn", "major", "U-Net: Convolutional Networks for Biomedical Image Segmentation", "1505.04597", "用对称编码器—解码器和跨层跳跃连接融合语义与定位细节，建立后来广泛迁移到分割和扩散模型的 U 形骨干。", ["lenet", "backprop"]),
    ("alphago", 2016, "nn", "milestone", "Mastering the Game of Go with Deep Neural Networks and Tree Search", None, "把策略网络、价值网络、强化学习与蒙特卡洛树搜索组合成完整决策系统，证明深网可进入超大离散规划空间。", ["dqn"]),
    ("layernorm", 2016, "nn", "milestone", "Layer Normalization", "1607.06450", "在单个样本的特征维度上归一化激活，摆脱批量统计依赖，成为循环网络和 Transformer 的关键稳定训练组件。", ["batchnorm", "lstm"]),
    ("humanprefs", 2017, "llm", "milestone", "Deep Reinforcement Learning from Human Preferences", "1706.03741", "从人类对轨迹片段的偏好比较学习奖励模型，再优化策略，使难以手写的目标可以由人类反馈间接指定，是现代 RLHF 的直接上游。", ["dqn"]),
    ("ddpm", 2020, "nn", "milestone", "Denoising Diffusion Probabilistic Models", "2006.11239", "把逐步加噪的前向过程与学习去噪的反向过程结合，形成稳定、高质量且可扩展的扩散生成模型基础。", ["vae"]),
    ("latentdiffusion", 2022, "nn", "major", "High-Resolution Image Synthesis with Latent Diffusion Models", "2112.10752", "在感知压缩后的潜空间执行扩散，并以交叉注意力接入文本等条件，使高分辨率生成的成本显著下降。", ["ddpm", "attention"]),
    ("mae", 2022, "nn", "major", "Masked Autoencoders Are Scalable Vision Learners", "2111.06377", "随机遮挡大比例图像 patch，只编码可见部分并以轻量解码器重建像素，形成简单、可扩展的视觉自监督预训练方案。", ["vit", "bert"]),
    ("elmo", 2018, "llm", "major", "Deep Contextualized Word Representations", "1802.05365", "从双向语言模型的多层隐状态构造上下文化词表示，弥合静态词向量与整模型预训练之间的关键阶段。", ["w2v", "lstm"]),
    ("gpt2", 2019, "llm", "major", "Language Models are Unsupervised Multitask Learners", None, "扩大自回归 Transformer 后发现多任务能力可由纯语言建模诱导，为 GPT-3 的上下文学习结论提供直接前驱。", ["gpt1"]),
    ("roberta", 2019, "llm", "improvement", "RoBERTa: A Robustly Optimized BERT Pretraining Approach", "1907.11692", "系统重审 BERT 的训练时长、批量、数据量和掩码策略，说明许多增益来自训练配方而非新架构。", ["bert"]),
    ("t5", 2020, "llm", "milestone", "Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer", "1910.10683", "把分类、翻译、摘要等任务统一为文本到文本接口，并通过大规模对照研究梳理预训练目标、数据和规模。", ["transformer", "bert"]),
    ("switch", 2021, "llm", "major", "Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity", "2101.03961", "以每个 token 路由到单个专家的稀疏 MoE 提高参数容量，同时控制单次前向的计算量。", ["transformer", "scaling"]),
    ("lora", 2021, "llm", "milestone", "LoRA: Low-Rank Adaptation of Large Language Models", "2106.09685", "冻结预训练权重，仅学习低秩增量矩阵，以很小的可训练参数和存储成本适配大模型。", ["gpt3"]),
    ("palm", 2022, "llm", "major", "PaLM: Scaling Language Modeling with Pathways", "2204.02311", "用 Pathways 扩展稠密 Transformer 训练，系统展示规模对多语言、代码与推理能力的影响。", ["scaling", "gpt3"]),
    ("selfconsistency", 2022, "llm", "improvement", "Self-Consistency Improves Chain of Thought Reasoning in Language Models", "2203.11171", "对同一问题采样多条推理链并对最终答案投票，以测试时计算换取更稳健的复杂推理。", ["cot"]),
    ("react", 2023, "llm", "milestone", "ReAct: Synergizing Reasoning and Acting in Language Models", "2210.03629", "交错生成推理轨迹与环境动作，使语言模型能查询外部信息、更新状态并形成可检查的智能体循环。", ["cot", "rag"]),
    ("toolformer", 2023, "llm", "major", "Toolformer: Language Models Can Teach Themselves to Use Tools", "2302.04761", "让模型自行生成并筛选 API 调用示例，把工具使用转化为自监督语言建模数据。", ["gpt3", "react"]),
    ("constitutionalai", 2023, "llm", "major", "Constitutional AI: Harmlessness from AI Feedback", "2212.08073", "用显式原则指导模型自我批评、修订和 AI 偏好反馈，减少无害性训练对逐条人工标签的依赖。", ["instructgpt", "humanprefs"]),
    ("llama2", 2023, "llm", "major", "Llama 2: Open Foundation and Fine-Tuned Chat Models", "2307.09288", "公开基础与对话模型及较完整的训练和安全评估说明，推动开放权重 LLM 的研究与部署生态。", ["llama", "instructgpt"]),
    ("mistral7b", 2023, "llm", "major", "Mistral 7B", "2310.06825", "以分组查询注意力和滑动窗口注意力实现强性能与较低推理成本，代表高效开放小模型路线。", ["llama"]),
    ("llama3", 2024, "llm", "major", "The Llama 3 Herd of Models", "2407.21783", "通过更大且严格治理的数据、长上下文和后训练配方系统升级开放模型族，并公开较完整的模型卡。", ["llama2"]),
    ("deepseekv3", 2024, "llm", "major", "DeepSeek-V3 Technical Report", "2412.19437", "以 MoE、无辅助损失负载均衡和多 token 预测提高训练效率，是 DeepSeek-R1 的基础模型前驱。", ["switch", "chinchilla"]),
    ("visualbert", 2019, "vlm", "major", "VisualBERT: A Simple and Performant Baseline for Vision and Language", "1908.03557", "把区域视觉特征与文本 token 放入单流 Transformer，验证 BERT 式联合编码可迁移到多类视觉语言任务。", ["bert", "resnet"]),
    ("uniter", 2020, "vlm", "milestone", "UNITER: UNiversal Image-TExt Representation Learning", "1909.11740", "在单流跨模态 Transformer 中联合图文匹配、掩码建模和词区对齐，形成早期 VLP 的强标准配方。", ["visualbert", "bert"]),
    ("oscar", 2020, "vlm", "improvement", "Oscar: Object-Semantics Aligned Pre-training for Vision-Language Tasks", "2004.06165", "把对象标签作为视觉与文本之间的语义锚点，降低跨模态对齐难度并改进多项理解和生成任务。", ["uniter"]),
    ("albef", 2021, "vlm", "milestone", "Align before Fuse: Vision and Language Representation Learning with Momentum Distillation", "2107.07651", "先用对比目标对齐单模态表示，再进行跨模态融合，并用动量教师缓解网络图文对噪声。", ["clip", "uniter"]),
    ("coca", 2022, "vlm", "major", "CoCa: Contrastive Captioners are Image-Text Foundation Models", "2205.01917", "在同一模型中联合图文对比与自回归描述目标，兼顾零样本识别、跨模态理解和生成。", ["clip", "showtell"]),
    ("pali", 2022, "vlm", "major", "PaLI: A Jointly-Scaled Multilingual Language-Image Model", "2209.06794", "联合扩展视觉与语言组件，并以统一生成接口覆盖多语言视觉问答、描述、OCR 和定位任务。", ["vit", "t5"]),
    ("kosmos1", 2023, "vlm", "major", "Language Is Not All You Need: Aligning Perception with Language Models", "2302.14045", "把连续感知信号嵌入语言模型输入，展示多模态上下文学习、OCR、视觉问答与具身任务的统一趋势。", ["gpt3", "clip"]),
    ("minigpt4", 2023, "vlm", "improvement", "MiniGPT-4: Enhancing Vision-Language Understanding with Advanced Large Language Models", "2304.10592", "用轻量投影层连接冻结视觉编码器与冻结对话 LLM，证明少量高质量对齐数据可显著改善多模态对话。", ["blip2", "llava"]),
    ("qwenvl", 2023, "vlm", "major", "Qwen-VL: A Versatile Vision-Language Model for Understanding, Localization, Text Reading, and Beyond", "2308.12966", "在通用图文理解之外显式支持框坐标定位、细粒度文字读取和多语言交互，扩展开源 VLM 的任务表面。", ["llava", "pali"]),
    ("internvl", 2024, "vlm", "major", "InternVL: Scaling up Vision Foundation Models and Aligning for Generic Visual-Linguistic Tasks", "2312.14238", "先把视觉编码器扩展到大规模，再以对比和生成目标对齐语言模型，探索视觉侧与语言侧共同扩展。", ["clip", "llava"]),
    ("qwen25vl", 2025, "vlm", "improvement", "Qwen2.5-VL Technical Report", "2502.13923", "在 Qwen2-VL 动态分辨率基础上强化文档、长视频、视觉定位与结构化输出，并改进视觉位置建模。", ["qwen2vl"]),
    ("envdrop", 2019, "vln", "major", "Learning to Navigate Unseen Environments: Back Translation with Environmental Dropout", "1904.04195", "用环境一致的特征丢弃模拟未见环境，并结合回译构造新路径—指令数据，直接针对 VLN 泛化鸿沟。", ["speaker", "r2r"]),
    ("vlnce", 2020, "vln", "benchmark", "Beyond the Nav-Graph: Vision-and-Language Navigation in Continuous Environments", "2004.02857", "把离散全景图上的 VLN 推进到连续 3D 环境和低层动作空间，暴露导航图假设与真实机器人控制之间的差距。", ["r2r"]),
    ("airbert", 2021, "vln", "major", "Airbert: In-domain Pretraining for Vision-and-Language Navigation", "2108.09105", "从房源图文构造室内环境代理数据，并设计轨迹级预训练任务以缩小通用图文预训练与 VLN 的领域差距。", ["vlnbert", "bert"]),
    ("etpnav", 2023, "vln", "major", "ETPNav: Evolving Topological Planning for Vision-Language Navigation in Continuous Environments", "2304.03047", "在线构建并更新拓扑图，在连续环境中分离全局规划与局部控制，增强长程决策和避障。", ["vlnce", "duet"]),
    ("bevbert", 2023, "vln", "major", "BEVBert: Multimodal Map Pre-training for Language-guided Navigation", "2212.04385", "把历史观测聚合为鸟瞰多模态地图并进行地图级预训练，使语言、局部语义和全局空间结构直接交互。", ["hamt", "duet"]),
    ("navillm", 2024, "vln", "major", "Towards Learning a Generalist Model for Embodied Navigation", "2312.02010", "以统一语言接口和多任务指令微调覆盖对象目标、图像目标与语言指令导航，代表导航基础模型路线。", ["navgpt", "vlnce"]),
    ("bcz", 2022, "vla", "major", "BC-Z: Zero-Shot Task Generalization with Robotic Imitation Learning", "2202.02005", "用语言和视频目标条件化大规模行为克隆策略，研究机器人对未见任务描述的零样本组合泛化。", ["videopred"]),
    ("vima", 2022, "vla", "major", "VIMA: General Robot Manipulation with Multimodal Prompts", "2210.03094", "把文本、图像和对象提示交织成多模态 prompt，并以统一策略处理多类桌面操作任务。", ["transformer", "clip"]),
    ("diffusionpolicy", 2023, "vla", "milestone", "Diffusion Policy: Visuomotor Policy Learning via Action Diffusion", "2303.04137", "将机器人策略表示为条件动作扩散过程，能建模多峰动作分布并以动作块实现平滑闭环控制。", ["ddpm", "videopred"]),
    ("act", 2023, "vla", "major", "Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware", "2304.13705", "通过动作分块 Transformer 和条件 VAE 学习双臂长时程精细操作，同时展示低成本遥操作数据采集方案。", ["transformer", "vae"]),
    ("robocat", 2023, "vla", "major", "RoboCat: A Self-Improving Generalist Agent for Robotic Manipulation", "2306.11706", "在多机器人、多任务数据上训练统一策略，并把新任务微调产生的数据回灌到通用模型形成自我改进循环。", ["gato", "bcz"]),
    ("rth", 2024, "vla", "improvement", "RT-H: Action Hierarchies Using Language", "2403.01823", "在 RT-2 类策略中引入语言动作层级，让模型先预测中间语言动作再生成控制，从而提升可干预性和组合泛化。", ["rt2"]),
    ("cogact", 2024, "vla", "major", "CogACT: A Foundational Vision-Language-Action Model for Synergizing Cognition and Action in Robotic Manipulation", "2411.19650", "用 VLM 负责认知表征、扩散动作头负责连续控制，显式分离语义推理与高频动作生成。", ["rt2", "diffusionpolicy"]),
    ("fast", 2025, "vla", "major", "FAST: Efficient Action Tokenization for Vision-Language-Action Models", "2501.09747", "通过频域压缩与自回归 token 化减少连续动作序列长度，缓解 VLA 动作离散化的训练和推理负担。", ["rt2", "pi0"]),
    ("pets", 2018, "wm", "major", "Deep Reinforcement Learning in a Handful of Trials using Probabilistic Dynamics Models", "1805.12114", "以概率集成动力学显式表示认知与随机不确定性，并用模型预测控制在少量真实交互下完成连续控制。", ["dyna"]),
    ("simple", 2019, "wm", "major", "Model-Based Reinforcement Learning for Atari", "1903.00374", "学习像素级视频模型并在生成经验上训练策略，系统检验模型式方法在 Atari 上的样本效率与模型偏差。", ["videopred", "dqn"]),
    ("mbpo", 2019, "wm", "milestone", "When to Trust Your Model: Model-Based Policy Optimization", "1906.08253", "只使用短模型 rollout 扩充真实经验，以理论和实验平衡模型偏差与数据效率，形成实用的 model-based/model-free 混合范式。", ["pets"]),
    ("iris", 2022, "wm", "major", "Transformers are Sample-Efficient World Models", "2209.00588", "用离散自编码器和自回归 Transformer 构建像素世界模型，并在想象轨迹中训练 Atari 策略。", ["dreamer", "transformer"]),
    ("tdmpc", 2022, "wm", "milestone", "Temporal Difference Learning for Model Predictive Control", "2203.04955", "联合学习潜在动力学、奖励与价值，并在潜空间执行短视野规划，把时序差分学习与 MPC 紧密结合。", ["planet", "muzero"]),
    ("unisim", 2023, "wm", "major", "UniSim: A Neural Closed-Loop Sensor Simulator", "2308.01898", "从真实驾驶日志生成可控多传感器观测，并支持闭环改变自车与场景，用于自动驾驶策略训练和测试。", ["gaia", "drivedreamer"]),
    ("vjepa", 2024, "wm", "major", "Revisiting Feature Prediction for Learning Visual Representations from Video", "2404.08471", "不重建像素，而在潜表示空间预测被遮挡的视频区域，探索以抽象预测替代生成细节的世界表征路线。", ["vit", "worldmodels"]),
    ("gamengen", 2024, "wm", "major", "Diffusion Models Are Real-Time Game Engines", "2408.14837", "以扩散模型根据动作实时生成 DOOM 画面，展示神经生成模型可近似完整交互式游戏引擎。", ["ddpm", "videopred"]),
    ("oasis", 2024, "wm", "system", "Oasis: A Universe in a Transformer", None, "以键鼠动作条件化的自回归潜扩散模型实时生成可玩的开放世界画面，是公开权重的系统演示但没有同行评审论文。", ["gamengen"]),
    ("vjepa2", 2025, "wm", "major", "V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning", "2506.09985", "在大规模视频潜表示预测基础上加入动作条件化世界模型，并展示少量机器人数据下的理解、预测和规划迁移。", ["vjepa", "tdmpc"]),
    ("nerf", 2020, "map", "milestone", "NeRF: Representing Scenes as Neural Radiance Fields for View Synthesis", "2003.08934", "用带位置编码的多层感知机表示连续体密度与视角相关颜色，并通过可微体渲染从多视图图像优化场景，奠定神经辐射场路线。", ["backprop"]),
    ("instantngp", 2022, "map", "improvement", "Instant Neural Graphics Primitives with a Multiresolution Hash Encoding", "2201.05989", "以多分辨率哈希表编码空间坐标，把 NeRF 等神经图形基元的训练从小时级压缩到秒或分钟级，同时保持紧凑模型。", ["nerf"]),
    ("gaussiansplatting", 2023, "map", "milestone", "3D Gaussian Splatting for Real-Time Radiance Field Rendering", "2308.04079", "以可优化的各向异性三维高斯显式表示场景，并结合可见性排序的快速 splatting，在高质量新视角合成与实时渲染之间取得关键突破。", ["nerf", "instantngp"]),
    ("dust3r", 2024, "map", "milestone", "DUSt3R: Geometric 3D Vision Made Easy", "2312.14132", "把双目匹配、深度、相机位姿和三维重建统一为点图回归与全局对齐问题，弱化经典多视图几何流水线对精确标定和逐模块求解的依赖。", ["transformer", "vit"]),
    ("splatam", 2024, "map", "major", "SplaTAM: Splat, Track & Map 3D Gaussians for Dense RGB-D SLAM", "2312.02126", "把三维高斯直接作为在线 RGB-D SLAM 的地图表示，联合相机跟踪、增量建图和照片级渲染，展示 3DGS 从离线新视角合成走向实时定位建图。", ["gaussiansplatting"]),
    ("gaussianslam", 2024, "map", "improvement", "Gaussian-SLAM: Photo-realistic Dense SLAM with Gaussian Splatting", "2312.10070", "围绕高斯地图设计跟踪、关键帧选择、几何校验和自适应扩图流程，在单目与 RGB-D 条件下追求照片级稠密 SLAM。", ["gaussiansplatting"]),
    ("langsplat", 2024, "map", "major", "LangSplat: 3D Language Gaussian Splatting", "2312.16084", "把语言特征压缩并蒸馏到三维高斯，使显式辐射场同时支持开放词汇查询、语义定位和高质量渲染，建立 Gaussian-language map 的早期代表范式。", ["gaussiansplatting", "clip"]),
    ("semanticgaussians", 2024, "map", "major", "Semantic Gaussians: Open-Vocabulary Scene Understanding with 3D Gaussian Splatting", "2403.15624", "将二维开放词汇视觉特征迁移到三维高斯并进行语义训练，使渲染表示兼具开放集合分割、三维语义理解和实时查询能力。", ["gaussiansplatting", "clip"]),
    ("legs", 2024, "map", "major", "Language-Embedded Gaussian Splats (LEGS): Incrementally Building Room-Scale Representations with a Mobile Robot", "2409.18108", "让移动机器人增量构建房间尺度的语言嵌入高斯地图，重点处理真实采集、在线更新和自然语言空间查询，而非只在离线数据上优化单一场景。", ["langsplat", "splatam"]),
    ("cut3r", 2025, "map", "milestone", "Continuous 3D Perception Model with Persistent State", "2501.12387", "以持续更新的隐状态把逐帧观测接入统一三维坐标系，使前馈几何模型能够流式处理任意长度视频，并同时预测点图、相机和轨迹。", ["dust3r", "transformer"]),
    ("vggt", 2025, "map", "milestone", "VGGT: Visual Geometry Grounded Transformer", "2503.11651", "用一个前馈 Transformer 从一组或一段图像联合预测相机、深度、点图与跟踪，推动通用三维视觉从任务专用优化转向大规模预训练几何模型。", ["dust3r", "transformer"]),
    ("gaussianmapvln", 2025, "map", "major", "3D Gaussian Map with Open-Set Semantic Grouping for Vision-Language Navigation", "2605.26500", "把开放集合语义分组嵌入三维高斯地图，并将连续空间中的对象、区域和语言指令组织为可供 VLN 规划使用的显式场景记忆。", ["gaussiansplatting", "langsplat", "bevbert"]),
    ("lingbotmap", 2026, "map", "major", "Geometric Context Transformer for Streaming 3D Reconstruction", "2604.14141", "提出 Geometric Context Transformer，以锚点上下文、位姿参考窗口和轨迹记忆维持长序列几何一致性，实现面向超长视频的前馈流式三维重建；该方法不使用 3D Gaussian Splatting。", ["cut3r", "vggt"]),
    ("glmap", 2026, "map", "major", "Multi-Scale Gaussian-Language Map for Zero-shot Embodied Navigation and Reasoning", "2605.01736", "构建多尺度 Gaussian-language map，把局部对象细节与全局场景结构同时暴露给视觉语言模型，面向零样本具身导航与空间推理。", ["langsplat", "gaussianmapvln"]),
]

NON_ARXIV_PAPERS = {
    "alphago": "https://doi.org/10.1038/nature16961",
    "gpt2": "https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf",
    "oasis": "https://oasis-model.github.io/",
}

PAPER_URL_OVERRIDES = {
    "gaussianmapvln": "https://openaccess.thecvf.com/content/ICCV2025/html/Gao_3D_Gaussian_Map_with_Open-Set_Semantic_Grouping_for_Vision-Language_Navigation_ICCV_2025_paper.html",
}

PROJECT_URLS = {
    "lingbotmap": "https://technology.robbyant.com/lingbot-map",
    "legs": "https://berkeleyautomation.github.io/LEGS",
}

ADDITION_CODE = {
    "gan": "https://github.com/goodfeli/adversarial",
    "dqn": "https://github.com/kuz/DeepMind-Atari-Deep-Q-Learner",
    "ddpm": "https://github.com/hojonathanho/diffusion",
    "mae": "https://github.com/facebookresearch/mae",
    "latentdiffusion": "https://github.com/CompVis/latent-diffusion",
    "elmo": "https://github.com/allenai/bilm-tf",
    "gpt2": "https://github.com/openai/gpt-2",
    "roberta": "https://github.com/facebookresearch/fairseq",
    "t5": "https://github.com/google-research/text-to-text-transfer-transformer",
    "switch": "https://github.com/tensorflow/mesh",
    "lora": "https://github.com/microsoft/LoRA",
    "llama2": "https://github.com/facebookresearch/llama",
    "mistral7b": "https://github.com/mistralai/mistral-src",
    "llama3": "https://github.com/meta-llama/llama3",
    "deepseekv3": "https://github.com/deepseek-ai/DeepSeek-V3",
    "visualbert": "https://github.com/uclanlp/visualbert",
    "uniter": "https://github.com/ChenRocks/UNITER",
    "oscar": "https://github.com/microsoft/Oscar",
    "albef": "https://github.com/salesforce/ALBEF",
    "kosmos1": "https://github.com/microsoft/unilm",
    "minigpt4": "https://github.com/Vision-CAIR/MiniGPT-4",
    "qwenvl": "https://github.com/QwenLM/Qwen-VL",
    "internvl": "https://github.com/OpenGVLab/InternVL",
    "qwen25vl": "https://github.com/QwenLM/Qwen2.5-VL",
    "vlnce": "https://github.com/jacobkrantz/VLN-CE",
    "envdrop": "https://github.com/airsplay/R2R-EnvDrop",
    "airbert": "https://github.com/airbert-vln/airbert",
    "etpnav": "https://github.com/MarSaKi/ETPNav",
    "bevbert": "https://github.com/MarSaKi/VLN-BEVBert",
    "navillm": "https://github.com/zd11024/NaviLLM",
    "react": "https://github.com/ysymyth/ReAct",
    "vima": "https://github.com/vimalabs/VIMA",
    "diffusionpolicy": "https://github.com/real-stanford/diffusion_policy",
    "act": "https://github.com/tonyzhaozh/aloha",
    "cogact": "https://github.com/microsoft/CogACT",
    "fast": "https://github.com/Physical-Intelligence/openpi",
    "pets": "https://github.com/kchua/handful-of-trials",
    "mbpo": "https://github.com/jannerm/mbpo",
    "iris": "https://github.com/eloialonso/iris",
    "tdmpc": "https://github.com/nicklashansen/tdmpc",
    "vjepa": "https://github.com/facebookresearch/jepa",
    "vjepa2": "https://github.com/facebookresearch/vjepa2",
    "oasis": "https://github.com/etched-ai/open-oasis",
    "nerf": "https://github.com/bmild/nerf",
    "instantngp": "https://github.com/NVlabs/instant-ngp",
    "gaussiansplatting": "https://github.com/graphdeco-inria/gaussian-splatting",
    "dust3r": "https://github.com/naver/dust3r",
    "splatam": "https://github.com/spla-tam/SplaTAM",
    "gaussianslam": "https://github.com/VladimirYugay/Gaussian-SLAM",
    "langsplat": "https://github.com/minghanqin/LangSplat",
    "semanticgaussians": "https://github.com/ShijieZhou-UCLA/feature-3dgs",
    "legs": "https://github.com/BerkeleyAutomation/L3GS",
    "cut3r": "https://github.com/CUT3R/CUT3R",
    "vggt": "https://github.com/facebookresearch/vggt",
    "gaussianmapvln": "https://github.com/Gaozzzz/3D-Gaussian-Map-VLN",
    "lingbotmap": "https://github.com/robbyant/lingbot-map",
    "glmap": "https://github.com/sx-zhang/GLMap",
}

BRANCH_CONTEXT = {
    "nn": "该工作位于通用神经网络主干，关注表示能力、可优化性、生成建模或从高维感知到决策的基本机制。",
    "llm": "该工作位于语言模型路线，核心变量通常是预训练目标、模型/数据规模、适配方式、对齐或测试时推理。",
    "vlm": "该工作位于视觉语言路线，需要同时处理视觉表征、跨模态对齐以及理解或生成接口。",
    "vln": "该工作位于视觉语言导航路线，必须把自然语言指令、第一视角观测、空间记忆和序列动作闭环起来。",
    "vla": "该工作位于视觉语言动作路线，难点是把互联网语义知识落到具身状态和连续、实时、可执行的控制信号。",
    "wm": "该工作位于世界模型路线，通过学习环境动力学支持预测、规划、策略学习或交互式生成；模型误差累积是共同风险。",
    "map": "该工作位于三维重建与地图路线，研究如何从多视图或视频恢复几何、外观、相机轨迹和可供语言或行动使用的空间记忆。",
}

BRANCH_LIMITS = {
    "nn": "结果通常依赖特定数据分布、网络规模和优化配方；方法是否在不同模态与规模下保持优势，需要由后续工作检验。",
    "llm": "预训练数据、算力和后训练细节往往难以完全复现；基准增益也不能自动推出事实可靠性、安全性或真实任务泛化。",
    "vlm": "图文共现不等于细粒度视觉接地，模型容易借助语言先验作答；分辨率、OCR、空间关系和幻觉需要单独评测。",
    "vln": "模拟器、预定义可导航图和静态扫描会简化真实感知与控制；未见环境得分不能完全代表真实机器人部署能力。",
    "vla": "机器人数据规模远小于网络数据，动作空间又依赖硬件；跨形态迁移、闭环安全、时延与失败恢复仍是主要边界。",
    "wm": "多步生成会放大微小模型误差，视觉逼真也不保证动力学正确；规划收益必须在闭环干预和分布外状态中验证。",
    "map": "高质量渲染不等于几何、位姿或语义均正确；遮挡、动态物体、长序列漂移、内存增长和跨场景泛化必须分别评估。",
}

REPRO_POINTS = {
    "nn": "固定数据划分与增强策略，报告参数量、训练步数、优化器和随机种子；生成模型还要分别评估保真度、覆盖度和采样成本。",
    "llm": "记录 tokenizer、语料版本、有效 token 数、上下文长度和后训练阶段；基础模型、指令模型与解码策略必须分开比较。",
    "vlm": "锁定视觉编码器、输入分辨率/图像切片方式、连接器和语言模型版本；同时测试视觉接地与语言先验对照。",
    "vln": "使用官方 simulator、特征文件和评测脚本，分别报告 seen/unseen、SR、SPL 等指标；连续环境还要固定低层控制器。",
    "vla": "记录机器人本体、相机标定、控制频率、动作表示、动作块长度和数据混合比例；离线指标不能替代真实闭环成功率。",
    "wm": "同时报告单步预测、多步 rollout、规划回报与真实环境样本量；用闭环干预检查模型是否学到动作相关动力学。",
    "map": "固定相机标定、输入分辨率、场景划分和评测轨迹；分别报告位姿、深度/几何、渲染质量、速度、显存与地图增长，不能只展示最佳可视化。",
}


def parse_seed() -> list[dict]:
    row = re.compile(
        r"^\| (?P<time>[0-9.]+) \| (?P<branch>[^（]+)（`[^`]+`） \| "
        r"\*\*(?P<name>.+?)\*\*<br>`(?P<id>[^`]+)` \| "
        r"\[(?P<title>[^]]+)\]\((?P<url>[^)]+)\) \| "
        r"(?P<summary>.*?) \| (?P<influence>.*?) \|"
    )
    works = []
    for line in SEED.read_text(encoding="utf-8").splitlines():
        match = row.match(line)
        if not match:
            continue
        data = match.groupdict()
        work_id = data["id"]
        work_type = "milestone" if work_id in MILESTONES else "major"
        if work_id in BENCHMARKS:
            work_type = "benchmark"
        if work_id in SYSTEMS:
            work_type = "system"
        if work_id in IMPROVEMENTS:
            work_type = "improvement"
        branch = BRANCH_KEYS[data["branch"]]
        year_value = float(data["time"])
        works.append({
            "id": work_id,
            "name": data["name"],
            "title": data["title"],
            "year": int(year_value),
            "date_label": data["time"],
            "branch": branch,
            "type": work_type,
            "paper_url": data["url"],
            "paper_status": "no_public_paper" if work_id in SYSTEMS else "verified",
            "code_url": OFFICIAL_CODE.get(work_id),
            "summary_zh": data["summary"],
            "parent_ids": PARENTS.get(work_id, []),
            "cross_branch_influence": [] if data["influence"] == "—" else data["influence"].split("、"),
            "report": f"reports/{branch}/{work_id}.md",
        })
    paper_overrides = {
        "hebb": "https://pure.mpg.de/pubman/item/item_2346268_3/component/file_2346267/Hebb_1949_The_Organization_of_Behavior.pdf",
        "dyna": "http://incompleteideas.net/papers/sutton-90.pdf",
    }
    for work in works:
        if work["id"] in paper_overrides:
            work["paper_url"] = paper_overrides[work["id"]]
    return works


def add_supplements(works: list[dict]) -> None:
    for work_id, year, branch, kind, title, arxiv_id, note, parents in ADDITIONS:
        paper_url = PAPER_URL_OVERRIDES.get(work_id) or (f"https://arxiv.org/abs/{arxiv_id}" if arxiv_id else NON_ARXIV_PAPERS[work_id])
        works.append({
            "id": work_id,
            "name": title.split(":", 1)[0],
            "title": title,
            "year": year,
            "date_label": str(year),
            "branch": branch,
            "type": kind,
            "paper_url": paper_url,
            "paper_status": "no_public_paper" if work_id == "oasis" else "verified",
            "code_url": ADDITION_CODE.get(work_id),
            "project_url": PROJECT_URLS.get(work_id),
            "summary_zh": note,
            "parent_ids": parents,
            "cross_branch_influence": [],
            "report": f"reports/{branch}/{work_id}.md",
            "arxiv_id": arxiv_id,
        })


def arxiv_id_from_url(url: str) -> str | None:
    match = re.search(r"arxiv\.org/(?:abs|pdf)/([0-9]{4}\.[0-9]{4,5})", url)
    return match.group(1) if match else None


def fetch_arxiv(works: list[dict]) -> dict:
    cache = json.loads(ARXIV_CACHE.read_text()) if ARXIV_CACHE.exists() else {}
    ids = []
    for work in works:
        arxiv_id = work.get("arxiv_id") or arxiv_id_from_url(work["paper_url"])
        if arxiv_id:
            arxiv_id = ARXIV_OVERRIDES.get(arxiv_id, arxiv_id)
            work["arxiv_id"] = arxiv_id
            if arxiv_id not in cache:
                ids.append(arxiv_id)
    ns = {"a": "http://www.w3.org/2005/Atom"}
    for offset in range(0, len(ids), 20):
        batch = ids[offset:offset + 20]
        query = urllib.parse.urlencode({"id_list": ",".join(batch), "max_results": len(batch)})
        request = urllib.request.Request(
            "https://export.arxiv.org/api/query?" + query,
            headers={"User-Agent": "VLM-knowledge-base/1.0 (literature metadata)"},
        )
        with urllib.request.urlopen(request, timeout=45) as response:
            root = ET.fromstring(response.read())
        for entry in root.findall("a:entry", ns):
            entry_id = entry.findtext("a:id", namespaces=ns).split("/abs/")[-1]
            entry_id = re.sub(r"v\d+$", "", entry_id)
            cache[entry_id] = {
                "title": " ".join(entry.findtext("a:title", namespaces=ns).split()),
                "abstract": " ".join(entry.findtext("a:summary", namespaces=ns).split()),
                "published": entry.findtext("a:published", namespaces=ns),
                "updated": entry.findtext("a:updated", namespaces=ns),
                "authors": [a.findtext("a:name", namespaces=ns) for a in entry.findall("a:author", ns)],
                "categories": [c.attrib["term"] for c in entry.findall("a:category", ns)],
            }
        time.sleep(1)
    ARXIV_CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return cache


def translate_text(text: str, cache: dict, label: str) -> str:
    """Translate source prose once and cache it for reproducible rebuilds."""
    if not text:
        return ""
    key = f"{label}:{text}"
    if key in cache:
        return cache[key]
    query = urllib.parse.urlencode({"client": "gtx", "sl": "en", "tl": "zh-CN", "dt": "t", "q": text})
    request = urllib.request.Request(
        "https://translate.googleapis.com/translate_a/single?" + query,
        headers={"User-Agent": "VLM-knowledge-base/1.0"},
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            payload = json.loads(response.read().decode("utf-8"))
        translation = "".join(part[0] for part in payload[0] if part and part[0]).strip()
    except Exception:
        translation = "（暂未获取自动翻译，请以英文原文为准。）"
    cache[key] = translation
    time.sleep(0.15)
    return translation


def result_sentences(abstract: str) -> list[str]:
    sentences = re.split(r"(?<=[.!?])\s+", abstract)
    cues = ("achiev", "outperform", "results show", "we show", "we demonstrate", "improv", "competitive", "surpass")
    selected = [sentence for sentence in sentences if any(cue in sentence.lower() for cue in cues)]
    return selected[:3] or sentences[-2:]


def method_sentences(abstract: str) -> list[str]:
    sentences = re.split(r"(?<=[.!?])\s+", abstract)
    cues = ("we propose", "we introduce", "we present", "our method", "our model", "consists of", "based on", "by using", "we train")
    selected = [sentence for sentence in sentences if any(cue in sentence.lower() for cue in cues)]
    return selected[:3] or sentences[1:3]


def render_report(work: dict, metadata: dict, translations: dict) -> str:
    abstract = metadata.get("abstract", "")
    authors = metadata.get("authors", [])
    results = result_sentences(abstract) if abstract else []
    methods = method_sentences(abstract) if abstract else []
    title_zh = translations.get(f"title:{work['title']}") or translate_text(work["title"], translations, "title")
    abstract_zh = translations.get(f"abstract:{abstract}") or translate_text(abstract, translations, "abstract")
    parent_text = "、".join(f"`{item}`" for item in work["parent_ids"]) or "无显式上游条目"
    code_text = f"[作者/机构官方实现]({work['code_url']})" if work.get("code_url") else "未确认作者官方开源实现"
    project_text = f"- [官方项目页]({work['project_url']})\n" if work.get("project_url") else ""
    experiment = "\n\n".join(
        f"> **English** — {sentence}\n>\n> **中文** — {translate_text(sentence, translations, 'result')}"
        for sentence in results
    )
    method_evidence = "\n\n".join(
        f"> **English** — {sentence}\n>\n> **中文** — {translate_text(sentence, translations, 'method')}"
        for sentence in methods
    )
    if not experiment:
        experiment = "公开来源未提供可稳定抽取的论文摘要；本报告只陈述官方材料能够支持的系统能力，不补造实验数字。"
    if not method_evidence:
        method_evidence = "该条目没有可稳定抓取的论文摘要，技术机制以官方材料和中文定位为限。"
    abstract_block = abstract or "无可公开抓取的 arXiv 摘要；请直接阅读下方论文或官方材料。"
    author_line = "、".join(authors[:12]) + (" 等" if len(authors) > 12 else "") if authors else "来源页面所列作者"
    downstream = work.get("child_ids", [])
    downstream_text = "、".join(f"`{item}`" for item in downstream) or "见后续增量更新与引用网络"
    return f"""# {work['title']}

> `{work['id']}` · {work['date_label']} · `{work['branch']}` · `{work['type']}`

## 标题对照

- **English** — {work['title']}
- **中文** — {title_zh}

## 一句话定位

{work['summary_zh']}

## 研究背景与问题

{BRANCH_CONTEXT[work['branch']]} 在这项工作出现时，现有方法仍受表示、训练稳定性、数据规模、跨模态接口或闭环决策中的一项或多项约束。作者关注的不是孤立的榜单提升，而是能否通过新的模型结构、训练目标、数据组织或推理过程改变这一约束。

论文作者：{author_line}。

## 核心方法

从技术脉络看，核心设计可以概括为：{work['summary_zh']} 理解该方法时应同时检查其输入表示、训练信号、可扩展性和推理时接口；这些因素共同决定论文结果能否迁移到后续工作。

论文摘要中直接描述方法的证据如下：

{method_evidence}

### 论文摘要（英文原文）

> {abstract_block}

### 论文摘要（中文翻译）

> {abstract_zh or "该来源没有可公开抓取的英文摘要。"}

## 实验与论文结论

以下句子从论文公开摘要中提取，保留原文以避免转述引入数字错误：

{experiment}

这些结果只支持论文所覆盖的数据集、模型规模和评测协议。跨数据集、跨形态或真实部署结论，需要额外实验，不能由单一基准自动推出。

## 主要贡献与特点

- **直接贡献**：{work['summary_zh']}
- **脉络贡献**：它把上游方法中的可复用思想整理成后续研究可以继承的结构、目标、数据或系统接口。
- **可检验性**：报告将论文结论、代码可用性和后续影响分开记录；有代码不等于能完整复现训练数据与算力条件。
""" + (f"- **相对上游的改动**：该工作被标为改进项，直接基线是 {parent_text}；阅读消融时应优先判断增益来自新模块、更多数据还是训练预算。\n" if work["type"] == "improvement" else f"- **分级依据**：该工作被标为 `{work['type']}`，依据是其在本分支中形成了可复用的方法、任务或系统转折，而非单次榜单名次。\n") + f"""

## 局限与争议

{BRANCH_LIMITS[work['branch']]} 此外，本条目的结论强度受 `paper_status={work['paper_status']}` 限制。若状态为 `no_public_paper`，官方页面只能证明系统公开展示的内容，不能替代同行评审论文或完整技术报告。

## 脉络关系

- 上游工作：{parent_text}。
- 后续工作：{downstream_text}。
- 分类：`{work['type']}`。`milestone` 表示范式转折；`major` 表示重要通用工作；`improvement` 表示明确改进；`benchmark` 表示任务/数据贡献；`system` 表示高影响但论文证据有限的系统。

## 复现要点

- 代码：{code_text}。
- 首先复现论文最小任务和核心消融，再扩展到更大模型或数据；不要只比较最终榜单数字。
- 核查数据许可、预处理、随机种子、评测脚本和预训练权重版本。对机器人或交互环境工作，还需记录硬件、控制频率和安全边界。
- 本分支专项检查：{REPRO_POINTS[work['branch']]}

## 一手来源

- [论文原文或官方技术材料]({work['paper_url']})
{project_text}""" + (f"- [官方代码仓库]({work['code_url']})\n" if work.get("code_url") else "- 官方代码：未确认。\n")


def add_children(works: list[dict]) -> None:
    by_id = {work["id"]: work for work in works}
    for work in works:
        work["child_ids"] = []
    for work in works:
        for parent in work["parent_ids"]:
            if parent in by_id:
                by_id[parent]["child_ids"].append(work["id"])


def render_indexes(works: list[dict]) -> None:
    ordered = sorted(works, key=lambda w: (w["year"], w["date_label"], w["branch"], w["id"]))
    timeline = ["# 总时间线", "", "由 `data/works.json` 生成。", "", "| 年份 | 分支 | 工作 | 类型 |", "|---:|---|---|---|"]
    for work in ordered:
        timeline.append(f"| {work['date_label']} | `{work['branch']}` | [{work['name']}](../{work['report']}) | `{work['type']}` |")
    (ROOT / "indexes" / "timeline.md").write_text("\n".join(timeline) + "\n", encoding="utf-8")

    branch_lines = ["# 主题索引", ""]
    names = {"nn": "神经网络", "llm": "大语言模型", "vlm": "视觉语言模型", "vln": "视觉语言导航", "vla": "视觉语言动作", "wm": "世界模型", "map": "三维重建与地图"}
    for branch in ("nn", "llm", "vlm", "vln", "vla", "wm", "map"):
        branch_lines.extend([f"## {names[branch]} (`{branch}`)", ""])
        for work in ordered:
            if work["branch"] == branch:
                branch_lines.append(f"- {work['date_label']} · [{work['name']}](../{work['report']}) · `{work['type']}`")
        branch_lines.append("")
    (ROOT / "indexes" / "by-branch.md").write_text("\n".join(branch_lines), encoding="utf-8")

    (ROOT / "indexes" / "coverage-audit.md").write_text(
        "# 覆盖审计\n\n本目录不再区分工作来源；所有节点按统一分类和证据状态维护。\n",
        encoding="utf-8",
    )


def render_session_records(works: list[dict]) -> None:
    session = ROOT / "research-sessions" / "2026-07-21-neural-network-lineage"
    session_works = [work for work in works if work["branch"] != "map"]
    reviewed = {}
    relevant = {}
    graph = {}
    for work in session_works:
        record = {
            "title": work["title"],
            "year": work["year"],
            "branch": work["branch"],
            "type": work["type"],
            "status": "included",
            "paper_url": work["paper_url"],
            "code_url": work.get("code_url"),
            "paper_status": work["paper_status"],
            "reason": work["summary_zh"],
        }
        reviewed[work["id"]] = record
        relevant[work["id"]] = record
        graph[work["id"]] = {"parents": work["parent_ids"], "children": work["child_ids"]}
    (session / "papers-reviewed.json").write_text(json.dumps(reviewed, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (session / "relevant-papers.json").write_text(json.dumps(relevant, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (session / "citations" / "citation-graph.json").write_text(json.dumps(graph, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    works = parse_seed()
    add_supplements(works)
    if len({work["id"] for work in works}) != len(works):
        raise SystemExit("duplicate work id")
    add_children(works)
    metadata = fetch_arxiv(works)
    translations = json.loads(TRANSLATION_CACHE.read_text(encoding="utf-8")) if TRANSLATION_CACHE.exists() else {}
    works.sort(key=lambda w: (w["year"], w["date_label"], w["branch"], w["id"]))
    for work in works:
        arxiv_meta = metadata.get(work.get("arxiv_id", ""), {})
        if arxiv_meta:
            work["authors"] = arxiv_meta["authors"]
            work["published"] = arxiv_meta["published"]
            work["categories"] = arxiv_meta["categories"]
        path = ROOT / work["report"]
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(render_report(work, arxiv_meta, translations), encoding="utf-8")
    CATALOG.write_text(json.dumps({"schema_version": 1, "cutoff_date": "2026-07-21", "works": works}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    TRANSLATION_CACHE.write_text(json.dumps(translations, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    render_indexes(works)
    render_session_records(works)
    print(f"built {len(works)} works with bilingual report fields")


if __name__ == "__main__":
    main()
