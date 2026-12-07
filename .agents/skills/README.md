# 视频制作技能入口

在连接此仓库的 Codex 对话中，发送下表的技能名和任务。其他工作区可使用同名本机技能，或读取相应的 `SKILL.md`。

| 想做什么 | 调用名称 | 入口 |
| --- | --- | --- |
| 直接写、改或转换 H3 提示词，核对原生模式或 1160、参考绑定及角色资产 | `$h3-visual-prompting` | [MiniMax H3 视觉提示词](h3-visual-prompting/SKILL.md) |
| 从创意到完整导演分镜、跨专业制作决策、样片复盘 | `$short-video-supervisor` | [AI 视频导演](short-video-supervisor/SKILL.md) |
| 选题、剧本、漫剧、单元剧与平台复盘 | `$short-video-production` | [原创短视频制作](short-video-production/SKILL.md) |
| 人物走位、动作、表演、镜头、剪辑与声音 | `$video-scene-direction` | [动作与视听调度](video-scene-direction/SKILL.md) |
| 白模工程、预演视频与 H3 视频参考接入 | `$directordesk-h3-previs` | [DirectorDesk 白模预演](directordesk-h3-previs/SKILL.md) |

- 直接写词可以说「`$h3-visual-prompting` 10 秒，竖屏，猫在窗边看雨，固定机位。无参考，只给原生 H3 正文。」
- 完整导演项目可以说「`$short-video-supervisor` 根据这段创意设计完整的视听方案，暂不写模型提示词。」

## 五个技能如何协作

同一作品沿用一份镜头安排。制作技能交接原意、人物目的、锁定对白和事件结果，场面导演补站位、动作、机位与声音，H3 把已选设计写进实际送模正文。任务分级、专业分派和共享状态见[统一导演执行计划](short-video-supervisor/references/execution-plan.md)。

## H3 与预演如何交接

普通文生可先用[纯文字空间推演](video-scene-direction/references/spatial-continuity.md)处理多镜连续性。需要白模时可要求「并附 DirectorDesk 分镜清单」，按[预演交接](directordesk-h3-previs/references/h3-handoff.md#给写剧本的对话)确认实际参考、有效范围和绑定。模型字段及封装见[H3 官方正文与本机交付](h3-visual-prompting/references/h3-formats.md#从官方正文到本机交付)。

## 按导演任务查阅

按[专项路由表](short-video-supervisor/references/execution-plan.md#专项路由与取舍)查动作、摄影、表演、美术、声音等专题。制作身份参考可直接看[角色资产总览](h3-visual-prompting/references/reference-assets.md#完整角色资产总览)。复盘或比较写法时用[成片反馈](short-video-supervisor/references/sample-review.md#拿到样片后)与[固定回归任务](short-video-supervisor/references/h3-regression-cases.md)。

维护入口见[仓库维护规范](../../MAINTENANCE.md)及[项目状态](../../PROJECT_STATUS.md)。安装或复制到本机时，保留各技能与相邻资料的相对位置。
