# 统一导演执行计划

本页是新写、重写、局部修改和转换的唯一专项路由与复杂度判断入口，由 short-video-supervisor 负责。直接调用场面导演或 H3 时复用同一计划，不另启动第二套总导演流程。下述为 Agent 工作约定，不是已部署的自动调度器。

## 先完成导演设计，再交付 H3 提示词

本计划默认面向 MiniMax H3 视频生成，最终交付高质量、可直接用于实际工作流的 H3 提示词；导演先确定观众体验、戏剧变化和视听表达，再把决定转成 H3 官方正文，并按本项目真实接入方式封装 1160。提示词格式不能反向决定故事和导演意图，但流程也不能停留在内部导演设计。只有用户明确要求导演方案-only、剧本/研究/审片，或指定其他模型时，才改变最终交付。

复杂度允许合并思考，不允许跳过导演判断。内部判断至少能回答：观众此刻需要看懂/感受什么；人物或局势发生什么变化；哪一个视听选择最能表达它；用户锁定了什么；当前制作条件下有什么风险。L1 可将这些压成一条导演命题，L2/L3 再按需要展开，不要求每次填写表格。

在用户授权范围内，导演应作出明确的首选决定，而不是把所有方案都推给用户。只有不同选择会实质改变故事、角色、风格、成本或交付，且无法从委托合理推断时才提问。评判优先看作品是否成立：叙事信息是否清楚、情绪和节奏是否有效、表演与镜头是否表达同一意图、空间/动作/声音/剪辑是否形成因果、制作路径是否可行；不以提示词长度、术语数量或检查项数量代替质量。
## 先分任务，再选择执行深度

| 级别 | 典型任务 | 内部产物与验收 |
| --- | --- | --- |
| L0 局部处理 | 原样排版、局部修订、保真转换、已定位样片错误 | 锁原稿及修改范围，检查实际变化与相邻依赖；纯排版不改语义，转换只做必要的目标适配；差异核对，不重做完整导演 |
| L1 简明导演 | 单人、单场、少量可达动作、简单连续机位 | 创意意图 + 一份完整起中收的短导演/执行记录 + H3 正文及实际需要的 1160 封装 + 一次终审。四种职责仍成立，但不需要四份重复全文，不强制逐秒表 |
| L2 完整导演 | 多人、同场多镜、精确事件、K-pop 卡拍、复杂运镜、重要接触、指定逐秒交付 | 完整四阶段成稿与 H3 正文；按事件和必要秒拍建共享状态、动作与机位证据，真实切镜和相邻状态可核对 |
| L3 复杂制作 | 多段连续剧情、巨构大战、复杂原创美术/特效及高耦合动作 | L2 加项目级角色/世界/视听基准、分段边界、跨段继承、H3 分段正文、1160 交付与剪辑交接。素材或预演仅在实际需要且用户愿意时接入 |

等级由实际耦合与风险决定，而非时长、镜数、单个题材名称或固定字数。用户明确要完整四阶段、逐秒导演稿等时至少使用 L2；L0 若局部修改牵连关键事件，升级受影响段而非全片；复杂保真转换可用 L2/L3 深度核对，但不擅改原始语义。研究维护与批量生产是独立任务类型，不伪装成 L3 导演，也不自动运行模型。任务要求不因降级而删除；执行中发现实际矛盾可升级。同一任务记录一次选择，后续岗位复用。

## 共享导演状态（Director IR，轻量约定）

先确定意图与锁定项，再由选中的专长补必要状态，使用稳定的段/镜/事件及主体标识。可以是一份短文字记录或结构化表；L1 仅需目标、初态、主事件、落点、机位、声音及交付。L2/L3 按需扩展以下结构，不填无关空项，不作为 H3 附录：

| 状态域 | 维护职责 |
| --- | --- |
| intent | 用户要求、允许设计范围、观众应看懂/感受/期待的结果、故事/场景变化、必要事件、媒介、时长画幅；区分锁定、合理推断、导演新设计和未知 |
| subjects / objects | 身份、必要外形与材质、当前服装、持物与支撑、可变状态；主体+属性+有效时段 |
| world | 场景ID、地标、通路、固定结构、光源、动态物件和环境状态；空间关系不是画面左右 |
| timeline | 段内时间及真实切点、事件ID、入态、触发、行动者与目标、动作、相机目标及路径、环境反馈、声音、出态 |
| handoff | 相邻镜/段必要继承、允许变化、实际接镜依据；出框不自动重置 |
| delivery | 目标模型、实际模式/资产与职责、已确认工作流能力、正文语言与封装；模型特有字段仅在适配阶段 |
| evidence | 必要要求与实际生效句/段镜的对应、未验证项和冲突；仅用于导演及终审 |

同一状态的权威记录只维护一处；各专业补充自己的可见或可听控制，不独立重写故事。变化按作用域传播：例如脱鞋更新主体鞋袜状态及接触、支撑、拟音，不修改其他角色或未受影响段。区分世界位置、主体左右、画面位置；分开计划与实际成片证据。两种要求冲突先保锁定项、实际入口和必要事件，次要装饰可舍弃。没有工具时可直接以自然语言维护，不声称持久数据库、几何求解或程序自动验证已经存在。

## 交接与质量门控

1. 调度者只做一次意图分类、等级选择和专项路由。实际打开所需资料或其相关章节，记录采用的具体设计决定，而非仅列技能名。
2. 在共享状态中做专业设计及冲突检查，再按[成稿流程](../../video-scene-direction/references/prompt-enhancement.md#h3-四阶段成稿)选择对应深度。复杂任务保持逐拍对应；简单任务允许合并中间稿，不省掉用户要求及可见因果。
3. 面向视频生成的任务默认由 H3 Skill 负责最终适配，交付[官方正文与本机交付](../../h3-visual-prompting/references/h3-formats.md#从官方正文到本机交付)规定的 H3 正文及实际需要的 1160 封装；用户明确指定其他模型时按其真实格式处理，不把 H3 标签和槽位套到其他模型。真实引用才绑定。只有用户明确只要导演方案或自行编写 H3 提示词时，才不做模型编译。
4. 调度者对实际交付正文做[统一终审](review-loop.md#第二轮只从实际生效的正文重建画面)，对局部任务做范围/差异核对。发现失败先回负责状态或具体句子修复，再检查受影响项；不重复启动整套流程。具备工具时运行对应结构或差异检查，不声称语义和成片已经由程序验证。
5. 交付用户要的结果，内部记录仅在用户要求时展示。研究日志、测试集、预演及维护规范不进入普通创作，除非实际任务触发。对话内无执行工具时如实标注检查范围。

## 专项路由与取舍

从本轮实际风险选择能改变导演决策的资料；先查表，再读必要章节。无需遍历全部专长。任务分类和执行等级以上面的规则为准。

| 当前任务风险 | 优先打开的资料及实际产物 |
| --- | --- |
| 原创角色、造型重设计、类型或审美泛化 | [通用角色视觉设计](../../video-scene-direction/references/character-visual-design.md)，巨构/非人类按需读[专项设计](../../video-scene-direction/references/mecha-and-creature-design.md)；先造型后渲染，不重画锁定身份 |
| 原创地点、建筑美术、服化道与世界观 | [生产美术](../../video-scene-direction/references/production-design.md)，必要时结合[服装设计](../../video-scene-direction/references/character-visual-design.md#服装设计与文化逻辑)；用途、共同设计关系、可拍摄空间 |
| 前中后景、遮挡揭示、视差与焦点交接共同承担叙事 | 按需结合[生产美术](../../video-scene-direction/references/production-design.md#前景中景与背景的叙事分工)、[空间推演](../../video-scene-direction/references/spatial-continuity.md)、[摄影与切镜](../../video-scene-direction/references/camera-and-cutting.md#景深选择与焦点交接)及[动态构图](../../video-scene-direction/references/cinematic-shot-plan.md#动态构图与视线流)；交付各层职责、起中末可见/遮挡状态、可达机位路径及焦点起点/触发/目标/停留，不强制填满三层或使用拉焦 |
| 动态构图或跨镜注意力 | [动态构图与视线流](../../video-scene-direction/references/cinematic-shot-plan.md#动态构图与视线流)；起幅、转折、落幅及注意力接点 |
| 表面质感、衣发动态、天气及特效融合 | [材质与动态表面](../../video-scene-direction/references/material-and-surface-behavior.md)，必要时结合[特效融合](../../video-scene-direction/references/vfx-design.md#特效与镜头的融合检查)；区域表面、附着、接触、深度及实际状态 |
| 材质、光色、风格或视觉主次 | [画面美术与渲染](../../video-scene-direction/references/look-design.md)；实际光源、色值、表面响应和观看重点 |
| 简单单人、固定机位、写真 | [创意增强](../../video-scene-direction/references/prompt-enhancement.md#一句话创意的自动增强)，按需要补[真人表演](../../video-scene-direction/references/live-action-performance.md)；可见动作和收势 |
| 多人、同场多镜、走位或复杂运镜，即使还未出错 | [空间推演](../../video-scene-direction/references/spatial-continuity.md)先建立共同空间，再按需打开[人物走位](../../video-scene-direction/references/performance-and-blocking.md)与[摄影切镜](../../video-scene-direction/references/camera-and-cutting.md)；关键站位、路径、切点和状态 |
| 起停、转身、持物、递接、物体状态变化 | [动作速度与惯性](../../video-scene-direction/references/action-direction.md#动作时间速度曲线与惯性)、[道具恒存](../../video-scene-direction/references/performance-and-blocking.md#关键道具的恒存支撑与归属)；支撑、运动阶段、归属与收势 |
| 多人共同搬运、推拉、扶持或持续承重接触 | [多人共载与受力反馈](../../video-scene-direction/references/action-direction.md#多人共载接触约束与受力反馈)；共享物体轨迹、握点、支撑变化与接触反馈 |
| 第一人称、手机实拍、自拍或固定摄录 | [真实摄录行为](../../video-scene-direction/references/camera-and-cutting.md#第一人称视角与真实摄录行为)；操作者、设备、手、实际视点与必要光学响应 |
| 舞蹈、持续肢体动作及音乐 | [舞蹈动作](../../video-scene-direction/references/dance-and-skating.md)；脚位、承重、手势及可见重音；精确同步以实际音轨为准 |
| 鞋袜、接触、材质、重要拟音、原创生物/机械声源或声音故障 | [拟音设计](../../video-scene-direction/references/foley-and-acoustic-design.md)；当前状态、发声/驱动机制、触发与声音身份 |
| 听觉主观性、声音主导的悬念/情绪/空间揭示 | [听觉视点与声音叙事](../../video-scene-direction/references/music-and-sound.md#听觉视点与声音叙事)；听觉基准、叙事触发、声场变化及声源真实状态 |
| 特定对白、口型及画内原字 | [H3 格式](../../h3-visual-prompting/references/h3-formats.md)与按需[声音设计](../../video-scene-direction/references/music-and-sound.md#对白时长与切镜)；原文、说话人和停点 |
| 真实参考输入或外部视频拆解 | [素材职责](../../h3-visual-prompting/references/reference-assets.md)，需要逆向时读[视频重建](../../video-scene-direction/references/video-to-prompt.md)；实际绑定和证据范围 |
| 高速交锋、奇幻、动作密集场面 | [动作升级](../../video-scene-direction/references/action-direction.md#高速动作与场面升级)、[高密度动作与特效](../../video-scene-direction/references/cinematic-shot-plan.md#高密度动作与特效分镜)；主形、空间、结果及破坏残留 |
| 环境冲击、破坏、水浪、气流、魔法效果 | [特效与环境响应](../../video-scene-direction/references/vfx-design.md)；触发、主形、受力、声响及残留 |
| 场景损伤、破坏残留或布景跨镜漂移 | [场景连续性与破坏](../../video-scene-direction/references/action-direction.md#场景连续性与破坏)；同一地标、受影响范围及持续状态 |
| 复杂长镜、详细分镜或连续揭示 | [电影镜头设计](../../video-scene-direction/references/cinematic-shot-plan.md)、[镜头观察任务](../../video-scene-direction/references/cinematic-shot-plan.md#镜头的观察任务与注意力交接)；起幅、阶段、落幅及信息交接 |
| 角色表演、动作性格、姿态与节奏（动画/CG/真人） | [人物走位与表演](../../video-scene-direction/references/performance-and-blocking.md#表演主姿态次级动作与静止节拍)；主姿态、策略变化、次级动作、微停顿及机位可读性；写实近景再读[真人表演](../../video-scene-direction/references/live-action-performance.md) |
| 真人表演、自拍写真、情绪与潜台词 | [真人表演](../../video-scene-direction/references/live-action-performance.md)；可见触发、反应及余波 |
| 系列或连续多段视听一致性 | [全片视听签名](../../video-scene-direction/references/look-design.md#全片视听签名与跨段状态)、[跨段声音](../../video-scene-direction/references/music-and-sound.md#跨段声音事件与静默)；固定基准与动态状态 |
| 其他模型样片或结构化提示词迁移 | [样片拆解与风格迁移](../../video-scene-direction/references/visual-style-transfer.md)；证据与目标入口可用表达 |
| 研究、回归或生产执行 | 按请求读[固定测试](h3-regression-cases.md)或[生产接入](../../short-video-production/references/h3-batch-production.md)；不在普通提示词任务中加载 |

核心是原始意图、必要导演资料、实际目标模型格式（仅需模型交付时）和一次终审。其余专题按本次是否有独立控制价值选择；已读取且适用的同一资料在本轮不重复打开。不能据标题宣称已使用专长，最终正文应有对应生效句。研究记录仅在需要复验、未知写法或维护时读取有关条目，外部仓库不能覆盖本机已核实的格式。

冲突按层次处理：用户明确的创意与交付目标优先保留；官方语法及真实工作流能力决定可用表达和硬控制边界，两者冲突时说明不可同时实现，不虚构接线；导演手法是可取舍方案，实测有效且同条件的经验优先于未经验证的通用建议；泛化质量词和次要装饰最后处理。一个专长负责一个问题，其他资料只补缺，统一写入同一份时间线。默认不要求白模、额外素材或确认每镜。

在内部时间表检查并发难度，而非按固定镜数/动作数限流：若关键接触同时叠加大幅运镜、复杂表演和新特效，先决定关键证据必须在哪个画框可读，再把不必要的机位变化、次要反应、特效或声音移到前后拍；保留必须同步的因果事件。用固定机位或简单连续路径不是降级艺术质量；用户明确要求的长镜、大幅运镜和动作不因简化而被删除。确实无法满足的硬要求如实注明。
