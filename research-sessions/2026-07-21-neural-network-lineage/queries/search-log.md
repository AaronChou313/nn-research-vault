# 检索记录

## 2026-07-21：六分支宽检索

- 渠道：AnySearch `academic.search`，开放获取，Computer Science。
- 查询：`seminal landmark neural network deep learning architecture papers CNN RNN normalization generative models diffusion`
- 查询：`landmark large language model papers pretraining scaling alignment tool use reasoning survey`
- 查询：`landmark vision language model papers contrastive pretraining multimodal large language models survey`
- 查询：`vision language navigation survey seminal benchmark pretraining planning landmark papers`
- 查询：`vision language action models survey robot foundation policy landmark papers`
- 查询：`world models survey landmark latent dynamics model based reinforcement learning generative simulators`
- 结果：每式最多 10 条。宽检索排序噪声较高，仅用于发现综述与术语，未直接按排名纳入。

## 2026-07-21：标题级核验

- 渠道：AnySearch 学术垂直检索、arXiv API、论文官方页、GitHub。
- 查询组：EnvDrop、IRIS、V-JEPA、Oasis；随后核验 Adam、U-Net、LayerNorm、Deep RL from Human Preferences、MAE、Constitutional AI、V-JEPA 2。
- 方法：标题与 arXiv ID 一一核对；抓取作者、摘要、首次公开日期和类别；代码仓库必须能确认作者/机构归属。
- 结果：纳入项见 `indexes/coverage-audit.md`。无法确认的 RoboCat、BC-Z、GameNGen 第三方实现没有标成官方代码。

## 外链核验

- 脚本：`scripts/check_links.py`。
- 范围：目录内所有去重后的论文/官方材料与代码链接。
- 判定：2xx/3xx 为可达；401/403/429 标记为站点限制；其余 4xx 为失败并人工复核。
- 输出：`data/link-check.json`，包含 UTC 检查时间、HTTP 状态和重定向终点。
