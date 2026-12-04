---
name: h3-visual-prompting
description: 为 ComfyUI MiniMax H3 自动增强视频提示词，结合 MiniMax 官方正文与本机 1160 封装，排查运镜、站位、动作和道具连续性。适用于 1160、H3 采样预设核对、Ref2VA、原生首尾帧及白底人物三视图、半身和面部细节参考。
---

# MiniMax H3 视觉提示词

本入口面向 H3 视频生成，默认最终交付可直接使用的 H3 提示词；在本项目常规本机路径中，按实际模式和素材完成官方正文，并封装为完整 1160 分段块。用户明确指定原生节点或只要正文时按实际入口输出，不附不需要的封装；用户明确只要导演方案或自行编写提示词时不代写。按实际模型、LoRA、时长、画幅与已绑定素材执行。走[官方正文与本机交付](references/h3-formats.md#从官方正文到本机交付)，按参考类型读取 MiniMax 官方指南，再按实际节点与用户用途决定正文和封装。已确认的角色、场景、对白和镜头意图作为改写约束。只有用户选择预演且有可用环境时走 [预演交接](../directordesk-h3-previs/references/h3-handoff.md#给写剧本的对话)。

设计或修改镜头时先读或复用[统一导演执行计划](../short-video-supervisor/references/execution-plan.md)，沿用同一等级、专项和共享状态，不另分派。按[统一终审](../short-video-supervisor/references/review-loop.md#第二轮只从实际生效的正文重建画面)核对实际正文及已绑素材；原样排版只检查原文与格式，局部改动检查必要接点。

- 从一句话或开放想法开始时按已选等级执行[成稿流程](../video-scene-direction/references/prompt-enhancement.md#h3-四阶段成稿)，L1 合并简明设计与执行记录，L2/L3 保持完整四阶段，L0 不重写无关部分。
- 交付 T2VA 或 Ref2VA 文件时，可用[格式检查器](scripts/check_h3_prompt.py)核对模型字段、镜头切点以及 1160 分段标记和素材槽。Ref2VA 正文定稿后可额外启用 `--strict-reference-coverage` 检查定义、保留行与跨字段引用是否闭合；已知实际输入计数和运行环境正文长度限制时启用[其他可选检查](references/h3-formats.md#检查器可选参数与回归测试)。去冗余与语义冲突归现有[成稿筛选](../video-scene-direction/references/prompt-enhancement.md)及[终审](../short-video-supervisor/references/review-loop.md)，不另加一轮问答。
- 做设定图、系列人物资产包、面部或场景道具参考前，查阅[参考素材与连续性](references/reference-assets.md)。具体造型设计由统一导演路由选择，保留实际身份参考及用户选择的媒介。
- 有台词、需要保持静默、或样片出现额外人声时，用[对白与静默控制](references/h3-formats.md#对白与静默控制)核对原文、发声时点和声景。用[对白时长与切镜](../video-scene-direction/references/music-and-sound.md#对白时长与切镜)检查能否保住自然语速、换气与反应。
- 镜头中有必须可读的招牌、道具屏幕或标识时，用[画内文字与可读性](references/h3-formats.md#画内文字与可读性)处理原字、载体、取景和失败后的参考或后期。
- 场景跨镜漂移或损伤复原时，按[场景连续性与破坏](../video-scene-direction/references/action-direction.md#场景连续性与破坏)把地标、受影响部位和残留写进实际镜头。
- 用户反馈运镜没执行、方向跑偏、切镜错时，或要求全程移动机位时，查阅[运镜控制与分段验收](references/camera-control.md)。先交付可单独测试的镜头，再标明需要在时间线精确完成的切点。
- 连续时空换镜、换角度或分段时，按[易穿帮状态](../video-scene-direction/references/performance-and-blocking.md#逐项核对容易穿帮的状态)核对人物站位、实际朝向、承重、持物、佩戴或挂置位置以及布景状态。关键接点写入前镜落幅和后镜起幅。
- 用户要实测改写效果时，用[首次 H3 配对试拍](../short-video-supervisor/references/review-loop.md#首次-h3-配对试拍)跑一组固定样例。已有成片时按[样片反馈](../short-video-supervisor/references/review-loop.md#拿到样片后)记录时间码、证据和下轮变量。动作没收完、运镜遮掉关键动作、环境声盖住对白时，可按[单变量诊断与回归样例](../short-video-supervisor/references/h3-regression-cases.md#单变量诊断与回归样例)定位该改哪一句。
- 动作先后、接触或运镜反复跑偏时，用[逐事件验收](../short-video-supervisor/references/event-validation.md)定义通过证据，再选择改正文、做关键帧预演或测试实际运动参考。
- 用户同时要 H3 和 Seedance 时，用[提示词双版本交付](../short-video-supervisor/references/prompt-pair.md)复用同一分镜，按实际模型分别交付可粘贴正文。用户只要 H3 但希望接近 Seedance 观感时，按[只出 H3 的观感对照](../short-video-supervisor/references/prompt-pair.md#只出-h3但以-seedance-观感为目标)落实少量本场可见、可听的目标，不附第二份正文。验证 H3 的提示词增强时，使用同一 H3 工作流进行对照。
- 做主体外观、运镜、切镜、表演或四步提示词增强时，查阅[镜头设计与提示词增强](references/shot-enhancement.md)。角色或动物缺少辨识度时，按[主体外形写法](references/shot-enhancement.md#让主体外形在画面里可辨认)挑选能在目标景别看见的特征。道具交互和背景响应按[场景交互写法](references/shot-enhancement.md#把场景交互写进镜头正文)明确触发、运动与结果。
- 有原稿和改稿、需要保护非目标镜头时，按[局部修改与版本对照](../short-video-supervisor/references/review-loop.md#局部修改与版本对照)核对受影响范围。有可用 Python 时使用[版本对照脚本](scripts/compare_h3_prompts.py)，否则人工核对并注明。脚本只检查文字，不代替语义和成片验收。
- 用户只要修背景、动作或运镜时，优先改镜头正文，保持素材映射、说话人和不相关字段。新增内容同时影响声景或引用关系时，再同步相应字段。区分官方结构、工作流接线要求和经验性改写。
