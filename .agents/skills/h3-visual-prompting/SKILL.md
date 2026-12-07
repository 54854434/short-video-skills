---
name: h3-visual-prompting
description: 专门编写、保真转换和局部修订 MiniMax H3 视频提示词（MiniMax H3 video prompt writing, T2VA/I2VA/FL2VA/L2VA/Ref2VA, ComfyUI 1160）。支持五种模式的原生正文与本机 1160 交付，处理参考素材职责、可执行的镜头和声画设计，以及 Seedance 2.5 观感目标。
---

# MiniMax H3 视觉提示词

## 确定交付和模式

1. **锁定任务。** 纯排版只包原文，到此交付。保真转换保留人物、动作顺序、镜数、原台词、画内原字、风格和参考职责。局部修订只动目标及必要接点。用户明确自己写词或只要导演方案时，交付对应上游成果。
2. **从实际输入选模式。** 先打开[模式表](references/h3-formats.md#选择提示词模式)。纯文字走 T2VA；实际接入原生开场、首尾、结尾帧工作流时分别走 I2VA、FL2VA、L2VA；需要借身份、场景、表演、构图或声音（含本机 1160 带图生成）时走 Ref2VA。按[官方正文与本机交付](references/h3-formats.md#从官方正文到本机交付)取对应格式，按[素材职责与运行环境预检](references/h3-formats.md#素材职责与运行环境预检)核对参考标签与槽位。锁定素材缺失或组合未经确认时，说明哪项待接入或待确认。
3. **按目标入口输出。** I2VA、FL2VA、L2VA 只交付原生首行对齐句、空行与三字段正文，**不要套 1160 `[SHOT_START]` 外层**（本机 1160 加载图片一律按 Ref2VA 编码，不执行硬首尾帧）。用户只要正文或指定原生节点时直接交付模型正文；本机 1160 常规生成交付[完整 1160 分段块](references/h3-formats.md#适配本机-1160)，确保外层槽位与正文 `<Picture N>`、`<Video N>`、`<Audio N>` 一致。

纯排版和低风险的简单场面可按 L0/L1 直达。单镜只确定镜数，深度按[统一导演执行计划](../short-video-supervisor/references/execution-plan.md#先分任务再选择执行深度)判断。用户明确要细写，或动作、运镜、焦点与声音相互依赖时，即使一镜到底也按 L2 处理，按事件先后写清（仅真正需要精确卡点时再逐秒拆解）；局部修改只升级受影响的事件及接点。已有导演方案时复用同一份安排，详细设计沿用[四阶段成稿](../video-scene-direction/references/prompt-enhancement.md#h3-四阶段成稿)。

## 把导演意图写进实际镜头

先确定观众要看懂的变化和能证明它的画面或声音。围绕本镜任务挑必要控制，安静观察也可以用一个眼神或一次光线变化成立。

- **光线、质地与模式开场。** 用具体光源方位、软硬、冷暖色温反差与表面材质响应（如哑光布料对比湿石板或黄铜高光）替代 `cinematic`、`photorealistic`、`8k`、`dramatic atmosphere` 等空词。基础模式把媒介与光色写在 `[Shot 1]` 开头，`Ref2VA` 写在 `[Shot 1]` 前。使用 `I2VA`、`FL2VA`、`L2VA` 或带场景参考的 `Ref2VA` 时，从输入图推导光色并先锚定初始站位，不强加冲突风格；`FL2VA` 默认单镜写清中段动作路径与差距逐步收窄并最终落入 `Picture 2`，`L2VA` 先立兼容前置状态再随镜头收束落入 `<Picture 1>`。
- **事件顺序、物理表演与副运动。** 写清谁从什么状态开始、什么触发动作、何时接触或承重、最后留下什么与可读停留；相邻镜头继承站位、身份、持物、承重及布景状态。把抽象情绪落成目光转移、肩颈沉降、手指握力与呼吸停顿；显著动作自带发丝、衣摆、水汽或尘埃惯性随动，静镜也保留自然眨眼、呼吸或光影微动避免呆板。严禁「话音刚落/时间仿佛静止/氛围拉满」等套话，也不在句末堆叠关键词标签。
- **纵深构图与官方运镜词。** 写清景别、第一眼焦点、前中后景关系、机位何时移动、最后露出什么。按官方**「运镜类型 + 幅度 + 速度」**把运镜自然写入动作句（区分焦距缩放 `Zoom In/Out` 与物理位移 `Push In/Pull Out`、`Truck Left/Right`、`Pan/Tilt`、`Pedestal Up/Down`、`Arc Shot`、`Tracking Shot`、`Static Shot`；中等速度与幅度省略修饰词），需要揭示或转注意力时写出浅景深、拉焦或近景边缘视差。单镜内用事件先后或可读分段展开，同拍不塞互相抢注意力的强动作；真实切镜才标递增切点。
- **三层原生声画因果。** 明确说话者 `(S1)` 与 `<d>[Language] 原文</d>`（画外音写 `says in an off-screen voiceover` 并注明嘴唇闭合）。动作或接触同步关键声及场内音乐必须紧跟触发动作写进对应 `[Shot N]`，不能只放在 `overall_soundscape`。`overall_soundscape` 用 **1–4 句**写全片底声、环境声与物理声且不含 `<d>`（非刻意全片绝对静音不写 `N/A`，保留室内底噪/空气感避免模型自发脑补杂音）；`non_diegetic_music` 用 **1–3 句**写具体体裁/乐器、演奏法音色、速度与随画面推演的动态起伏，不用抽象情绪词，无配乐写 `N/A`。

追求 Seedance 2.5 观感时，从[观感目标](../short-video-supervisor/references/prompt-pair.md#只出-h3但以-seedance-观感为目标)选最影响本场的一两项，例如移交时两只手始终清楚，或道具触桌有一次同步轻响。把目标写在生效镜头里。用户明确要两版时，再按[双版本交付](../short-video-supervisor/references/prompt-pair.md)分写。

**交付前 5 秒自检：** ① 删空泛质量词并写清具体光向与材质反差（全入画镜一开始设腰/胸起幅防裁头）；② 用官方运镜词嵌句、无句末标签堆叠；③ 情绪落入体态细节并带副运动，多人先定左右防串脸；④ 开场前 1 秒先起势再开口 `<d>`（`<Audio N>` 定义行不写主观音色词），句尾写清闭唇停顿且静默近景首句锁闭唇；⑤ 同步硬音效留回 `[Shot N]`、`overall_soundscape` 给非静音底噪、`non_diegetic_music` 只写乐器节奏动态。对照范例：[T2VA](references/examples/door-key-t2va.txt) · [Ref2VA 对白](references/examples/ref2va-dialogue-1160.txt) · [FL2VA 原生](references/examples/fl2va-umbrella-native.txt)。

## 按需查阅与终审

| 当前问题 | 查阅位置 |
| --- | --- |
| 设定图、三视图、身份或素材职责 | [参考素材与连续性](references/reference-assets.md)；用户要求且条件具备时再用[预演交接](../directordesk-h3-previs/references/h3-handoff.md#给写剧本的对话) |
| 质感光源、运镜词表、物理接触与细节密度 | [镜头设计与提示词增强](references/shot-enhancement.md) |
| 运镜失败、切镜或跨段漂移 | [运镜控制](references/camera-control.md)与[专项路由](../short-video-supervisor/references/execution-plan.md#专项路由与取舍) |
| 对白、静默、画内原字 | [对白与静默控制](references/h3-formats.md#对白与静默控制) · [画内文字与可读性](references/h3-formats.md#画内文字与可读性) |
| 接触声、材质或声源错配 | [拟音与声学设计](../video-scene-direction/references/foley-and-acoustic-design.md) |
| 样片问题或试拍对照 | [样片反馈](../short-video-supervisor/references/sample-review.md#拿到样片后) · [首次 H3 配对试拍](../short-video-supervisor/references/sample-review.md#首次-h3-配对试拍) |

按[成稿倒查](../short-video-supervisor/references/review-loop.md#从成稿倒查镜头)逐项把锁定要求对回实际镜头句或声音字段。摄影、表演、画内内容、材质、参照、状态继承或声画触发只在与本场相关时展开，以生效句齐全为准。逐秒表和中间稿按任务需要使用，最终交付以用户要求为准。T2VA、I2VA、FL2VA、L2VA 和 Ref2VA 均可用[格式检查器](references/h3-formats.md#检查器可选参数与回归测试)，有两版时按[局部修改与版本对照](../short-video-supervisor/references/review-loop.md#局部修改与版本对照)。
