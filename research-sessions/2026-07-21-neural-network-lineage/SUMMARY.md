# 神经网络六分支发展脉络：调研综述

- 调研日期：2026-07-21
- 状态：完成
- 截止日期：2026-07-21
- 原始节点：84
- 补充节点：63
- 最终工作：147
- 独立报告：147
- 已确认官方代码：77
- 无公开论文、仅有官方系统材料：7

## 检索与筛选

以原时间线的 84 个节点为种子，分别检索神经网络、LLM、VLM、VLN、VLA 和世界模型。宽检索只用于发现候选；最终纳入必须通过论文标题、作者、arXiv/DOI/会议页和官方代码交叉核验。候选按范式影响、任务/数据影响、开放生态、直接上下游关系和代表性改进五类证据判断，不按引用数机械排序。

本轮补充重点不是枚举所有高分论文，而是修复主脉络断层：优化器与归一化、VAE/GAN/扩散生成、深度强化学习、上下文化语言表示与统一文本接口、RLHF 上游、参数高效微调、工具使用、单流/对比视觉语言预训练、连续环境 VLN、连续动作生成、模型式强化学习，以及潜表示世界模型。

## 综合结论

### 神经网络主干

主干经历了四次重心迁移：从逻辑神经元和局部学习规则转向可微多层表示；从架构可表达性转向大规模优化与数据；从判别任务转向 VAE、GAN、扩散等生成建模；再从监督学习转向掩码建模和可迁移基础表征。补充 Adam、BatchNorm、LayerNorm、U-Net、DQN、VAE、GAN、DDPM、潜扩散和 MAE 后，原脉络中“为什么深网能稳定扩大”和“现代生成模型从何而来”的缺口得到连接。

### 大语言模型

LLM 路线并不是简单的参数增长。word2vec/ELMo 解决表示上下文化，GPT/BERT/T5 建立不同预训练接口，Scaling Laws 与 Chinchilla约束参数—数据—算力配置，FLAN/InstructGPT/DPO/Constitutional AI 改变模型行为的后训练方式，CoT/Self-Consistency/o1/R1 把计算进一步推到推理阶段，ReAct/Toolformer 则把模型从封闭生成器变为可与外部环境交互的智能体。LoRA、MoE 和高效开放模型说明“能力扩展”和“部署成本”已经成为并行主线。

### 视觉语言模型

早期路线以图像描述和 VQA 的任务专用编码器—解码器为主；ViLBERT/LXMERT/VisualBERT/UNITER 把 BERT 式预训练迁入跨模态融合；CLIP/ALIGN/ALBEF 通过互联网规模图文对比学习建立开放词汇视觉表征；Flamingo、BLIP-2 用轻量连接器组合冻结组件；LLaVA、InstructBLIP、MiniGPT-4 则用视觉指令数据塑造交互能力。近期 Qwen-VL/InternVL/Qwen2-VL 系列把重点推向动态分辨率、OCR、文档、视频、定位和结构化输出。主要风险仍是语言先验掩盖视觉错误，以及基准无法充分测量接地和幻觉。

### 视觉语言导航

R2R 首先固定了任务和评测，Speaker-Follower/EnvDrop 用数据增强改善未见环境泛化，VLN-BERT/PREVALENT/Airbert 引入通用或领域内预训练，HAMT/DUET/BEVBert 加强历史、拓扑和全局—局部空间建模，VLN-CE/ETPNav 把任务从离散导航图推向连续环境。NavGPT/NaviLLM 代表 LLM 驱动的显式推理和多任务统一，但真实部署仍受到连续控制、在线建图、动态障碍、成本和安全约束。

### 视觉语言动作

这条路线从语言条件行为克隆和技能选择，演化为把视觉、语言和动作统一建模的通用策略。Gato/RT-1 证明多任务规模化，PaLM-E/RT-2 把互联网语义知识接入机器人，Open X-Embodiment 处理跨数据集和跨本体训练，OpenVLA/Octo 提供开放基线。Diffusion Policy、π₀、CogACT 使用扩散或流匹配生成连续动作，RT-H、FAST 则分别探索动作层级和高效 token 化。当前决定性瓶颈不是语言能力，而是机器人数据、硬件相关动作空间、闭环时延、失败恢复和安全评测。

### 世界模型

世界模型存在两条相互影响但不能混同的路线。一条从 Dyna、PETS、MBPO、PlaNet、Dreamer、MuZero、TD-MPC 出发，目标是用学到的动力学提高决策与规划的数据效率；另一条从视频预测扩展到 GAIA-1、Genie、GameNGen、Oasis、Sora 和 Cosmos，目标是生成可控或可交互的环境观测。IRIS 以 Transformer 预测离散潜 token，V-JEPA/V-JEPA 2 则避免像素重建，直接预测抽象潜表示并向机器人规划延伸。核心判断标准应是动作干预后的闭环动力学正确性，而非单纯视觉逼真度。

## 关键研究空白

1. **证据与开放性不对称**：部分影响巨大的系统只有博客或技术页，训练数据、消融和失败分布不可核验。知识库已将其降级为 `system` / `no_public_paper`。
2. **评测被能力表象混淆**：LLM/VLM 的语言先验、世界模型的视频保真度、VLA 的离线动作误差都可能高估真实闭环能力。
3. **跨分支接口仍不统一**：VLM 的视觉 token、世界模型的潜状态和 VLA 的动作表示尚没有稳定通用接口；不同机器人本体使这一问题更突出。
4. **数据治理不足**：网络图文、导航扫描、机器人轨迹和驾驶视频的许可、重复、偏差及隐私问题会直接影响可复现性和部署边界。
5. **近期工作缺少时间检验**：2024—2026 的工作不能仅凭发布演示称为里程碑；本库多数标为 `major` 或 `system`，等待后续采用、复现和反证。

## 结果统计

| 分支 | 工作数 |
|---|---:|
| 神经网络 (`nn`) | 27 |
| 大语言模型 (`llm`) | 35 |
| 视觉语言模型 (`vlm`) | 23 |
| 视觉语言导航 (`vln`) | 15 |
| 视觉语言动作 (`vla`) | 21 |
| 世界模型 (`wm`) | 26 |

| 类型 | 工作数 |
|---|---:|
| 里程碑 `milestone` | 52 |
| 重要工作 `major` | 66 |
| 改进工作 `improvement` | 16 |
| 基准/数据 `benchmark` | 6 |
| 系统材料 `system` | 7 |

## 链接与一致性校验

最终外链快照检查 220 个去重地址：216 个直接可达，4 个 DOI/出版社页因自动访问策略返回 403；没有确认的 404。403 涉及 PNAS、MIT Press/MIT Direct 等正式来源，不代表 DOI 失效。详细结果见 `data/link-check.json`。

`python3 scripts/validate_kb.py` 已检查全部 ID、必填字段、分支、分类、论文链接、父子引用、报告路径、章节和代码链接，结果为 0 错误、0 警告。

## 文件清单与复现

- `data/works.json`：147 个工作及关系的机器可读事实源。
- `data/arxiv-metadata.json`：arXiv 作者、摘要、日期和类别缓存。
- `indexes/timeline.md`：完整时间线。
- `indexes/by-branch.md`：六分支索引。
- `indexes/coverage-audit.md`：63 个补充工作的纳入理由。
- `reports/`：147 份独立报告。
- `papers-reviewed.json` / `relevant-papers.json`：本轮纳入记录。
- `citations/citation-graph.json`：工作级上游/下游关系。
- `excluded-candidates.md`：边界和代表性排除项。

重新生成与检查：

```bash
python3 scripts/build_kb.py
python3 scripts/validate_kb.py
python3 scripts/check_links.py
```

季度更新时，以本次截止日期为下界进行增量检索；年度复核时重新检查 `milestone` 分级、无公开论文系统、官方代码归属和失效链接。
