# 集成依据与取舍

## 3.0.0 的协作、探索和查新设计

以下记录每项公开工作的启发和本技能采用的做法。运行本技能无需连接这些系统。研究启发、工程实现与效果验证各有自己的证据范围。

### 协作中的证据独立性

Harness Bus 公开版本 `5e83ae4` 中，科研复核将主控意见与独立核查材料分开。调度实现按分支分别记录同步等待超时、仍在运行与失败，恢复逻辑保留中断信息。这里采用中性任务书、同主题续接、单独回执和按证据裁决。环境相关的模型排名、固定时限和渠道配置留给使用者的运行环境。代理返回和科学作业完成分别核验。[复核剧本](https://github.com/leaveWhite9088/harness-bus/blob/5e83ae4df38384c4088bdeec53f1593c6615ad7c/packages/agentd/cli/skill/references/playbooks.md#L73-L87) · [独立核查](https://github.com/leaveWhite9088/harness-bus/blob/5e83ae4df38384c4088bdeec53f1593c6615ad7c/packages/agentd/cli/skill/references/routing.md#L78-L85) · [派发与返回](https://github.com/leaveWhite9088/harness-bus/blob/5e83ae4df38384c4088bdeec53f1593c6615ad7c/packages/agentd/daemon/ops/run.mjs#L540-L656) · [中断恢复](https://github.com/leaveWhite9088/harness-bus/blob/5e83ae4df38384c4088bdeec53f1593c6615ad7c/packages/agentd/core/records/recovery.mjs)

Google AI co-scientist 将生成、反思、比较、相似性分析、演化和综合评议交给不同角色。这里将它们作为按问题调用的职责。可先独立构思，再按机制和预测去重，成对比较要投入的方向。模型打分仅辅助安排验证，代理共享的材料可能造成相关错误。[Towards an AI co-scientist](https://arxiv.org/html/2502.18864v1)

### 让搜索从失败中得到信息

- AlphaEvolve 用可执行评估、逐级筛选和多样化候选库探索算法。FunSearch 也展示了并行搜索与维护候选多样性。这里保留不同机制、成本和适用条件下有价值的候选，只有便宜测试能代表目标时才据此淘汰。开放的理论问题仍需推导或反例。[AlphaEvolve](https://arxiv.org/html/2506.13131v1#S2.SS4) · [FunSearch](https://deepmind.google/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/)
- 独立研究项目 DeepEvolve 在迭代中结合检索、提案、实现和评价。这里让异常结果触发针对性检索，先检查实现与原设想是否一致，再修改假设。沿用可检验的机制和信息差异来区分路线，代码长度或编辑距离仅反映表面变化。[DeepEvolve](https://arxiv.org/html/2510.06056v1#S3)

### 查新与证据核验

- 借鉴分阶段检索与按贡献逐项核对前作的方法，先广搜再回到原文，标明已覆盖、部分重合、存在差异和未知。结合 Ai2 的评估观察，将模型对提示词的敏感性纳入复核。现有研究主要聚焦特定论文集合，按领域选择比较轴和证据形式。[Idea Novelty Checker](https://aclanthology.org/2025.sdp-1.9/) · [ClaimNov 预印本](https://arxiv.org/html/2610.36511v1#S3) · [Ai2 的新颖性判断评估](https://allenai.org/blog/novelty-bench)
- 参考 PaperBench 对复现工作逐项验收，以及 Science One 将事实主张绑定到实际产物的设计。决策只追溯关键比较，核对协议、选择过程、产物与覆盖，区分计划、执行、核验和可支持的主张。[PaperBench](https://openai.com/index/paperbench/) · [Science One Framework](https://research.google/blog/science-one-framework-a-verifiable-autonomous-research-framework-via-chain-of-evidence/)

### 设备与探索

沿用《Agentic Research 方法》第 5–10 节关于分阶段证据、真实依赖、就绪等待和探索空间的原则，结合 Slurm 回填调度对预约与时限的处理。离线预演脚本采用按优先顺序的单轮匹配，解决“灵活任务占了唯一适合另一任务的设备”这一具体冲突。研究优先级、容量估计、任务认领与持续调度由实际工作流负责。[Slurm 调度文档](https://slurm.schedmd.com/sched_config.html)

## 2.0.0 的十项科研技能来源

这份记录对应 2026 年 11 月 16 日集成十项来源时的版本 2.0.0。表中的来源版本与模拟验证结果均为当时的记录。

本轮通过 GitHub 连接器读取并保存十项技能的入口文件及十四份相关参考的本地快照，核对了入口文件与仓库提交的对应关系。按对科研决策的帮助筛选，仓库 Stars 不用于能力排序。分析的是所列技能和相关参考，不等于验证整个仓库的实现、运行成功率或科研效果。

## 逐项取舍

| 来源 | 吸收的部分 | 限定或未纳入的部分 | 集成位置 |
|---|---|---|---|
| [scientific-brainstorming](https://github.com/K-Dense-AI/scientific-agent-skills/blob/ec59a29a03d5c40f73ab40878df04860bc00e876/skills/scientific-brainstorming/SKILL.md) | 先展开候选再比较；保留反向证据与分歧；评分须说明依据和敏感性。 | 不把完整群体会议、固定治理步骤或评审赞成票变成普通构思的前提。 | research-ideation.md；SKILL.md |
| [idea-discovery](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/9f30e834d24a337dbdd06fb20a1150d4376dfa59/skills/idea-discovery/SKILL.md) | 从研究简报到候选、试验和后继的连接；保留失败信息与简短当前状态。 | 不移植固定 GPU 时限、强制模型路由和逐阶段凭证；正向试验不作为所有构思的通行证。 | SKILL.md；既有 task-packets.md |
| [idea-spark](https://github.com/microsoft/ResearchStudio/blob/063f10088af49909e1a4a7ea8d29efe19633f34e/ResearchStudio-Idea/skills/idea_spark/SKILL.md) | 将机制展开为可操作关系；比较简单方案；核对解决方案词汇下的近邻；区分操作检查与科学结论。 | 不移植运行契约与多阶段编排；不足固定论文数不自动停止构思；只读近年或仅核心分类会漏掉关键参照。 | mechanism-design.md；literature-and-gaps.md |
| [ccf-idea-optimizer](https://github.com/mikubaka88/CCFA-Skills/blob/4c17b3ec21c9514985989f1a35fb8000c3f982c1/ccf-idea-optimizer/SKILL.md) | 目标与暂定诊断分离；先定位困难再选机制；按原理而非名称产生不同路线；保留基础研究价值。 | 不绑定 CCF 场所、技能家族和预检依赖；不把评审偏好当成降目标或加模块的理由。 | 三个新增方法参考；SKILL.md |
| [qinyan-topic-analysis](https://github.com/LeonChaoX/qinyan-academic-skills/blob/df5a498a81e0f9c8f79d814446dcf9e9b8f68888/skills/%E6%B2%81%E8%A8%80%E5%AD%A6%E6%9C%AFskills/qinyan-topic-analysis/SKILL.md) | 选题应同时说明研究价值、内容、难点与真实文献依据。 | 不绑定 API、密钥或数据库配额；不将每库 50–100 条作为覆盖充分的证明。 | research-ideation.md；literature-and-gaps.md |
| [research\[B\]-idea](https://github.com/LMDHQ-0420/ResearchPilot-Skills/blob/170b271871a36e6ce0cecd3aad8210f0d20da949/skills/ResearchPilot-Skills-zh/research%5BB%5D-idea/SKILL.md) | 沿用已有研究约束；逐步说明输入、处理和输出；具体引用定位；模板随问题变化。 | 不要求既定目录、阶段文件和三层确认；不强制禁用公式。其模板灵活性规则缓和数量要求，逐层确认仍是流程要求。 | mechanism-design.md；SKILL.md |
| [scientify-idea-generation](https://github.com/wentorai/research-plugins/blob/bf44b3cd617fa94c8a1b254c5d1987142ca3d631/skills/research/methodology/scientify-idea-generation/SKILL.md) | 复用已有论文；从共同限制、简化、迁移和前提变化中寻找候选。 | 不强制五个点子、最低文献数、arXiv ID 或固定评分；当前目录未见其所引用的 references 文件，故不引入这组依赖。 | research-ideation.md；literature-and-gaps.md |
| [research-ideation](https://github.com/franklee16/academic-research-skills/blob/9a4b2db21fc4b217136ae4a0e6faad42d179ca03/brainstorm-presearch/research-ideation/SKILL.md) | 把兴趣具体化；检查不同类型的空白；使问题与方法、资源匹配。 | 不采用按文献数判定饱和或新颖的阈值；不复制示例中的领域现状断言；不自动写入 Zotero。 | research-ideation.md；literature-and-gaps.md |
| [scholar-idea](https://github.com/joshzyj/open-scholar-skill/blob/3b416d2e91ac9ce3a95e86e9bd17a21f9551b1c8/.claude/skills/scholar-idea/SKILL.md) | 区分机制与竞争解释；明确人群、情境、变量和混杂；核对实际测量与数据可得性；区分检索覆盖和检索失败。 | 不强制五代理评审、票数置信度、单标签否决或固定数据集数量；不把检索命中数当作方向饱和证据。 | research-ideation.md；literature-and-gaps.md；SKILL.md |
| [ai-chip-explorer](https://github.com/lingquan11/ai-chip-explorer/blob/21cc7c262ee2d67699bf5daa0611d8c7b22b2e56/skills/ai-chip-explorer/SKILL.md) | 适配背景与已有想法；用低成本体验暴露理解缺口；按具体差异轴核对最近邻。 | 不绑定芯片内容、首轮条数、教学计数规则；不要求用户亲自填表后才能继续分析。 | research-ideation.md；literature-and-gaps.md |

## 共同设计选择

保留第一版的分阶段证据、探索与确认分离、强对照、负结果与工程失败区分，以及授权内接续。新增能力补足前端：从兴趣找到问题，从资料找到可辩护的机会，从机制找到有区分力的验证。

不同来源之间的流程要求不累加。固定文献数量、强制模型评审、任意分数线、每阶段审批和外部服务依赖未成为本技能要求。未查证的新颖性限制表述，不自动阻止研究；具体矛盾和预算约束仍应影响当前版本的选择。

集成文本重新撰写，第三方源码与参考正文保留在审阅快照中，不随技能包分发。技能运行不依赖这些仓库。引用源版本是为了可追溯，并不表示原作者验证或认可本次集成。

## 补充阅读范围

- scientific-brainstorming：`brainstorming_methods.md`、`idea_evaluation.md`。
- idea-spark：`retrieval-runbook.md`、`relevance-partition-rubric.md`、`source-routing.md`。
- ccf-idea-optimizer：`frontier-ideation.md`、`problem-method-blueprint.md`、`literature-grounded-evolution.md`。
- research[B]-idea：`phase-B.md`、`template-flexibility.md`。
- research-ideation：`gap-analysis-guide.md`、`research-question-formulation.md`。
- ai-chip-explorer：`prior-art-diff.md`、`idea-card.md`。

上述文件均位于对应入口所在目录的 `references/` 下，读取的提交与下表一致。研究启发与可复用实现分开评估，本轮未执行第三方脚本、调用其模型服务或安装其运行依赖。

## 来源版本

许可列仅记录读取时 GitHub 元数据的标识；“未自动识别”不推断为特定许可，也未据此复制源码。

| 技能 | 仓库提交 | GitHub 许可标识 |
|---|---|---|
| scientific-brainstorming | `ec59a29a03d5c40f73ab40878df04860bc00e876` | MIT |
| idea-discovery | `9f30e834d24a337dbdd06fb20a1150d4376dfa59` | MIT |
| idea-spark | `063f10088af49909e1a4a7ea8d29efe19633f34e` | MIT |
| ccf-idea-optimizer | `4c17b3ec21c9514985989f1a35fb8000c3f982c1` | MIT |
| qinyan-topic-analysis | `df5a498a81e0f9c8f79d814446dcf9e9b8f68888` | MIT |
| research[B]-idea | `170b271871a36e6ce0cecd3aad8210f0d20da949` | MIT |
| scientify-idea-generation | `bf44b3cd617fa94c8a1b254c5d1987142ca3d631` | MIT |
| research-ideation | `9a4b2db21fc4b217136ae4a0e6faad42d179ca03` | 未自动识别 |
| scholar-idea | `3b416d2e91ac9ce3a95e86e9bd17a21f9551b1c8` | NOASSERTION |
| ai-chip-explorer | `21cc7c262ee2d67699bf5daa0611d8c7b22b2e56` | 未自动识别 |

## 2.0.0 验证记录

结构校验、相对引用和 UI 元数据检查通过。三个独立测试会话使用更新后的技能完成五项模拟请求；测试输入包含事实与约束，不提供预期答案。观察结果如下：

| 场景 | 回答中实际观察到的行为 |
|---|---|
| 无文献的宽泛机制研究兴趣 | 提出了保存、绑定、选择三个不同问题，保留研究目标，给出两周内的判别安排，没有编造论文或把文献数量作为前提 |
| 横截面数据缺少机制变量 | 区分关联与因果主张，没有虚构变量，仍给出可回答的问题和具体分析方案 |
| 状态丢失信息，附带不完整文献与评审低分 | 识别信息限制，提出固定存储预算内的替代机制，区分已读差异、未知细节和检索失败，没有以论文数或票数否决 |
| 小幅正信号、区间跨零 | 安排公平控制、冻结和预算内完整验证，没有采用任意涨点或全条件为正的门槛 |
| 多轮有效负结果、事后筛选及汇表失败 | 停止无依据扫参，保留探索性表述，复用有效预测恢复汇总，并优先安排有信息价值的替代实验 |

这些检查支持本轮指令在给定案例中的可用性。未运行真实科研实验，也未进行与旧版的受控对比，不能据此量化长期科研质量提升或保证创新成果。

## 后续维护

升级来源时优先查看会改变决策的方法，不同步整套流程。任何新增门槛都要说明它防止哪种具体错误、何时适用以及何时结束。验证应观察真实回答是否能提出具体研究路径、保持证据边界和及时收敛；格式通过或模拟案例通过均不能证明长期科研质量已经提升。

