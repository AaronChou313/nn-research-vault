# 神经网络研究发展知识库

本仓库把神经网络、世界模型、大语言模型（LLM）、视觉语言模型（VLM）、视觉语言导航（VLN）、视觉语言动作（VLA）以及三维重建与地图的代表性工作组织为可追踪、可核验、可持续扩展的研究知识库。

## 快速入口

- [总时间线](indexes/timeline.md)：按年份阅读完整发展脉络。
- [主题索引](indexes/by-branch.md)：按七条研究分支浏览。
- [覆盖审计](indexes/coverage-audit.md)：查看知识库覆盖与维护说明。
- [工作目录](data/works.json)：机器可读的唯一事实源（source of truth）。
- [逐项报告](reports/)：每个工作一份独立报告。
- [覆盖范围与分级](methodology/scope-and-levels.md)：说明何谓里程碑、重要工作和改进工作。
- [调研与证据规范](methodology/research-protocol.md)：来源优先级、核验方式和更新流程。
- [报告模板](methodology/report-template.md)：新增工作时必须遵循的字段与章节。
- [本次调研记录](research-sessions/2026-07-21-neural-network-lineage/)：查询、纳入与排除记录。
- [本次调研综述](research-sessions/2026-07-21-neural-network-lineage/SUMMARY.md)：六条路线的综合结论、统计与研究空白。
- [三维地图调研记录](research-sessions/2026-07-21-lingbot-map-3d-gaussian/)：LingBot-Map 与 3D Gaussian 路线的检索、筛选和综合结论。
- [前端研究浏览器](src/main.jsx)：Vite + React 时间树与报告阅读界面。
- [原始脉络](ai-research-browser-tree.md)：用户提供的 84 节点输入快照，保留不改。

## 数据约定

`data/works.json` 是唯一需要人工维护的结构化目录。每个条目至少包含稳定的 `id`、年份、分支、工作类型、论文原文、官方代码（若存在）、上游工作、报告路径和证据状态。Markdown 索引从该文件生成或校验，不在多个位置分别维护同一份元数据。

工作类型：

- `milestone`：改变研究范式或形成后续路线的里程碑。
- `major`：影响广、结果强或形成标准工具/基准的重要工作。
- `improvement`：明确建立在已有方法之上的改进、扩展或工程化实现。
- `benchmark`：以数据集、任务定义或评测协议为主要贡献。
- `system`：论文信息有限但对真实系统或产业路线有显著影响；必须显式标注证据限制。

## 更新流程

1. 在新的 `research-sessions/YYYY-MM-DD-topic/` 中记录检索式和候选工作。
2. 按纳入标准筛选，检查同名、版本和重复发表。
3. 向 `data/works.json` 添加条目，并在 `reports/<branch>/` 撰写独立报告。
4. 运行 `python3 scripts/validate_kb.py` 检查 ID、路径、论文链接、代码字段与父子关系。
5. 更新索引并在调研会话中记录新增、修订或排除原因。

本仓库不把“有网页”视为“有论文”。没有公开论文原文的系统会被标记为 `paper_status: no_public_paper`，官方产品页只作为系统证据，不能代替论文。

## 启动研究浏览器

```bash
npm install
npm run dev
```

前端在启动和构建前自动把 `data/works.json` 与 `reports/` 同步到 `public/`，因此知识库更新后重新运行 `npm run dev` 或 `npm run build` 即可刷新地图。节点可通过 `?work=<id>` 深链定位，左侧支持搜索、分支/类型筛选和时间顺序切换。

## 部署

推送到 `master` 分支后，GitHub Actions 会自动构建并发布到 GitHub Pages：

<https://aaronchou313.github.io/nn-research-vault/>

仓库的 Pages 来源需设置为 **GitHub Actions**。部署工作流也可在 Actions 页面手动触发。
