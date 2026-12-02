# 视频制作技能入口

在连接此仓库的新 Codex 对话中，可以用下表的 `$` 名称和任务一起发送。需要跨编剧、导演、H3 或审片时，从制作统筹开始。在其他工作区对话中可以使用同名本机技能，或让对话读取此目录的入口和相邻资料。

| 想做什么 | 调用名称 | 入口 |
| --- | --- | --- |
| 从创意到可生成的 H3 提示词、导演分镜与制作决策，或从样片审片并持续学习 | `$short-video-supervisor` | [AI 视频导演](short-video-supervisor/SKILL.md) |
| 选题、编剧、漫剧与单元剧、平台复盘 | `$short-video-production` | [原创短视频制作](short-video-production/SKILL.md) |
| 运镜切镜、人物调度、真人表演、奇幻场面、声音 | `$video-scene-direction` | [动作与视听调度](video-scene-direction/SKILL.md) |
| H3 1160 提示词、角色三视图和资产包、参考绑定 | `$h3-visual-prompting` | [H3 视觉提示词](h3-visual-prompting/SKILL.md) |
| 白模工程、预演视频与 H3 视频参考接入 | `$directordesk-h3-previs` | [DirectorDesk 白模预演](directordesk-h3-previs/SKILL.md) |

可直接发送 `$short-video-supervisor 根据下面的创意，作出导演判断并设计一段完整的视听方案；暂不编写模型提示词。`

AI 导演先确定作品意图、观众体验和戏剧变化，再选择摄影、剪辑、动作、表演、美术、特效与声音方案，并把这些决定落实为可生成的提示词。视频生成任务默认以 H3 为目标，交付 H3 正文及实际需要的 1160 封装；只有用户明确指定其他模型或只要导演方案时才切换。审片先判断作品是否成立，再诊断导演设计、模型转译、生成执行或后期问题。见[统一导演执行计划](short-video-supervisor/references/execution-plan.md)与[两轮调度与终审](short-video-supervisor/references/review-loop.md#两轮调度与终审)。

要让 AI 导演主动研究某项能力，可以发送 `$short-video-supervisor 针对最近作品中的某个问题，研究可迁移的导演方法并设计验证方案。` 研究会从实际创作问题出发，记录证据、适用条件、复验结果和未验证边界，沉淀到[研究记录](short-video-production/references/technique-findings.md)，而不是只收集提示词写法。

## 五个技能如何协作

同一条片共用一份镜头安排，按段与镜号记录必保留内容、可见变化、交付条件和待核对处。各入口沿用已有决定，按本次任务补需要的内容。

| 环节 | 交接中要带什么 | 下一环节 |
| --- | --- | --- |
| [短视频制作](short-video-production/SKILL.md) | 原意、世界观、人物目的、锁定对白、开场和结果 | [导演增强](video-scene-direction/references/prompt-enhancement.md#一句话创意的自动增强)选最贴合的具体拍法 |
| [场面导演](video-scene-direction/SKILL.md) | 地标和站位、表演触发、镜头路径、背景变化、声场与切点 | [H3](h3-visual-prompting/SKILL.md)转成实际输入，需白模时同稿交预演 |
| [DirectorDesk](directordesk-h3-previs/SKILL.md) | 按请求制作的机位、走位、动作时序或实播参考；标出有效段和承担的控制 | [H3 参考接入](directordesk-h3-previs/references/h3-handoff.md)，用真实素材和支持的入口绑定 |
| [H3 视觉提示词](h3-visual-prompting/SKILL.md) | 对应模式的正文、实际调度槽、原文与可检验的镜头证据 | [调度台终审](short-video-supervisor/references/review-loop.md#两轮调度与终审)检查正片需要能看见或听见什么 |
| [AI 导演核心](short-video-supervisor/SKILL.md) | 统一创作判断、专业设计、制作决策和作品审查；发现偏差时定位导演、模型或后期环节 | 视频生成默认交付 H3/1160；按用户明确要求也可交付导演方案、分镜、其他模型双版本或预演；样片证据回到对应知识模块 |

参考即梦效果时，用[同条件样片方法](short-video-supervisor/references/review-loop.md#比较一句话增强的收益)比较具体看点、节奏、运镜、表演与声画。新构思按场面补叙事和视听细节，已有样片按出现时间做局部校正。

## H3 与预演如何交接

需要 H3 生成交付时，由 `$short-video-supervisor` 完成导演设计，再调用 H3 Skill 按[官方正文与本机交付](h3-visual-prompting/references/h3-formats.md#从官方正文到本机交付)读取 MiniMax 官方指南并适配 1160。涉及切镜或跨段时，按[易穿帮状态](video-scene-direction/references/performance-and-blocking.md#逐项核对容易穿帮的状态)核对前后镜头。需要两项交付时，可在指令末尾加上「并附 DirectorDesk 分镜清单」，按 [预演交接](directordesk-h3-previs/references/h3-handoff.md#给写剧本的对话)处理。

普通文生视频及同场多镜先由导演完成[纯文字空间推演](video-scene-direction/references/spatial-continuity.md)，不需要学习 DirectorDesk 或制作白模。按[统一导演执行计划](short-video-supervisor/references/execution-plan.md)选择任务等级、维护共享状态并加载必要专题；H3 任务默认输出实际模型正文及所需 1160 封装。维护或比较技能版本时可用[固定回归任务与 A/B 正文](short-video-supervisor/references/h3-regression-cases.md)，它是待实测的测试集，不是生成质量报告。

## 按导演任务查阅

| 任务 | 阅读位置 |
| --- | --- |
| 武打场面从剧本到攻守、强弱、分段 | [高速动作与场面升级](video-scene-direction/references/action-direction.md#高速动作与场面升级) |
| 角色身份、三视图、表情和服装资产 | [完整角色资产总览](h3-visual-prompting/references/reference-assets.md#完整角色资产总览) |
| 设计景别、焦点、镜头路径或特殊机位 | [摄影与切镜调度](video-scene-direction/references/camera-and-cutting.md) · [特殊机位、运动与时间效果](short-video-production/references/camera-and-editing.md#特殊机位运动与时间效果) |
| 人物站位、走位、接镜和首帧 | [人物调度与首帧交接](video-scene-direction/references/performance-and-blocking.md) |
| 真人表演、口型、朦胧写真和自拍 | [真人表演、口型与写真质感](video-scene-direction/references/live-action-performance.md) |
| 舞蹈、齐舞、带音乐的动作和滑冰 | [舞蹈与冰上动作设计](video-scene-direction/references/dance-and-skating.md) |
| 半写实 3DCG、三渲二、真人电影、光色与衣发 | [画面美术与角色渲染](video-scene-direction/references/look-design.md) |
| 气流、水浪、光效、材质破坏与连续余波 | [特效、材质与环境响应](video-scene-direction/references/vfx-design.md) |
| 官方三字段、参考六字段、对白与素材标签 | [H3 官方结构和本机 1160](h3-visual-prompting/references/h3-formats.md) |
| 多余人声、说完后的口型、招牌与屏幕原字 | [对白与静默控制](h3-visual-prompting/references/h3-formats.md#对白与静默控制) · [画内文字与可读性](h3-visual-prompting/references/h3-formats.md#画内文字与可读性) |
| 拆解参考运镜、判断样片偏差、替换镜头 | [从参考推导路径与修正样片](video-scene-direction/references/camera-and-cutting.md#从参考推导路径与修正样片) |

每个技能从自己的 `SKILL.md` 进入，按任务加载相邻 `references/`。维护时保持此目录与本机五个技能的相对位置一致。公开样稿用于提炼可复用的方法。实际模型字段、素材职责和时长依当前工作流核对。
