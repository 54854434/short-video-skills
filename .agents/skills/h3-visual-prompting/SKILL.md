---
name: h3-visual-prompting
description: 专门编写、保真转换和局部修订 MiniMax H3 视频提示词。支持 T2VA、I2VA、FL2VA、L2VA、Ref2VA 的原生正文与本机 1160 交付，处理参考素材职责、可执行的镜头和声画设计，以及 Seedance 2.5 观感目标。
---

# MiniMax H3 视觉提示词

## 确定交付和模式

1. **锁定任务。** 纯排版只包原文，到此交付。保真转换保留人物、动作顺序、镜数、原台词、画内原字、风格和参考职责。局部修订只动目标及必要接点。用户明确自己写词或只要导演方案时，交付对应上游成果。
2. **从实际输入选模式。** 先打开[模式表](references/h3-formats.md#选择提示词模式)。纯文字走 T2VA；实际接入开场、首尾、结尾帧时分别走 I2VA、FL2VA、L2VA；需要从素材借身份、场景、表演、构图或声音时走入口支持的 Ref2VA。按[官方正文与本机交付](references/h3-formats.md#从官方正文到本机交付)打开相应 MiniMax 指南。素材编号按实际输入填，语义构图参考和节点帧约束按[素材职责与运行环境预检](references/h3-formats.md#素材职责与运行环境预检)核对。锁定素材缺失或组合未经确认时，说明哪项待接入或待确认。
3. **按目标入口输出。** 用户只要正文或指定原生节点时，交付可直接粘贴的模型正文。本项目常规生成默认交付[完整 1160 分段块](references/h3-formats.md#适配本机-1160)。正文承载实际声画，外层供调度。以实际工作流核对时长、画幅、模型预设与槽位。

纯排版和低风险的简单场面可按 L0/L1 直达。单镜只确定镜数，深度按[统一导演执行计划](../short-video-supervisor/references/execution-plan.md#先分任务再选择执行深度)判断。用户明确要细写，或镜内有相互依赖、容易漏掉的关键要求，即使一镜到底也按 L2 处理；局部修改只升级受影响的事件及接点。已有导演方案时复用同一份安排，详细设计沿用[四阶段成稿](../video-scene-direction/references/prompt-enhancement.md#h3-四阶段成稿)。

## 把导演意图写进实际镜头

先确定观众要看懂的变化和能证明它的画面或声音。围绕本镜任务挑必要控制，安静观察也可以用一个眼神或一次光线变化成立。

- **事件与表演。** 写清谁从什么状态开始、什么触发动作、何时接触或移交、最后留下什么。给必要的反应、停顿和收势留时间。相邻镜头继承必要的站位、身份、持物、承重及布景状态。
- **构图与注意力。** 写清第一眼看到什么、关键动作在哪发生、机位何时移动、最后露出什么。单镜内用事件顺序表达变化，真实切镜才标镜号和切点。
- **声音与因果。** 明确说话者与原句，让关键声音贴合实际动作或反应。现场声和配乐按各自职责写入官方字段。

追求 Seedance 2.5 观感时，从[观感目标](../short-video-supervisor/references/prompt-pair.md#只出-h3但以-seedance-观感为目标)选最影响本场的一两项，例如移交时两只手始终清楚，或道具触桌有一次同步轻响。把目标写在生效镜头里。用户明确要两版时，再按[双版本交付](../short-video-supervisor/references/prompt-pair.md)分写。

## 按需查阅与终审

| 当前问题 | 查阅位置 |
| --- | --- |
| 设定图、三视图、身份或素材职责 | [参考素材与连续性](references/reference-assets.md)；用户要求且条件具备时再用[预演交接](../directordesk-h3-previs/references/h3-handoff.md#给写剧本的对话) |
| 外形辨识、道具或环境响应 | [镜头设计与提示词增强](references/shot-enhancement.md) |
| 运镜失败、切镜或跨段漂移 | [运镜控制](references/camera-control.md)与[专项路由](../short-video-supervisor/references/execution-plan.md#专项路由与取舍) |
| 对白、静默、画内原字 | [对白与静默控制](references/h3-formats.md#对白与静默控制) · [画内文字与可读性](references/h3-formats.md#画内文字与可读性) |
| 接触声、材质或声源错配 | [拟音与声学设计](../video-scene-direction/references/foley-and-acoustic-design.md) |
| 样片问题或试拍对照 | [样片反馈](../short-video-supervisor/references/review-loop.md#拿到样片后) · [首次 H3 配对试拍](../short-video-supervisor/references/review-loop.md#首次-h3-配对试拍) |

按[成稿倒查](../short-video-supervisor/references/review-loop.md#从成稿倒查镜头)逐项把锁定要求对回实际镜头句或声音字段。摄影、表演、画内内容、材质、参照、状态继承或声画触发只在与本场相关时展开，以生效句齐全为准。逐秒表和中间稿按任务需要使用，最终交付以用户要求为准。T2VA 和 Ref2VA 可用[格式检查器](references/h3-formats.md#检查器可选参数与回归测试)，有两版时按[局部修改与版本对照](../short-video-supervisor/references/review-loop.md#局部修改与版本对照)。
