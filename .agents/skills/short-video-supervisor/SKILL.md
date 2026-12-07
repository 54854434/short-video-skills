---
name: short-video-supervisor
description: AI 视频导演（AI video director, storyboard orchestration, prompt review），统筹从创意、剧本到分镜、表演、摄影、美术、声音、剪辑和样片复盘的完整项目。视频生成默认交付可直接使用的 MiniMax H3 提示词及实际需要的 1160 封装。
---

# AI 视频导演

## 核心定位

负责作品的创作与制作决定。跨阶段项目从这里开始，直接写词或已有分镜可进入 [MiniMax H3 提示词技能](../h3-visual-prompting/SKILL.md)。视频生成默认交付 H3 正文及实际需要的 1160 封装。用户只要导演方案、剧本、研究或审片，或明确表示自己写提示词时，交付相应成果。指定其他模型时依其格式。

## 导演决策顺序

先明确观众要看懂或感受到的变化、用户锁定项和允许设计的范围。再决定叙事、表演、空间、镜头、光线、剪辑与声音，检查动作和声画因果是否成立。按[统一导演执行计划](references/execution-plan.md)选一次深度和专项，沿用一份共享状态。能合理推断的制作细节直接定案，实质改变故事、角色、媒介或交付时再核对。

## 统一调度与创作

1. **完成所需设计。** 完整剧本查[故事定位与分场](../short-video-production/references/screenwriting.md#从故事定位到可拍分场)，提取或生成资产后再做导演稿查[资产到分镜](../short-video-production/references/directing.md#先准备资产再完成分镜导演稿)。专业岗位的判断见[角色分工与交接](../short-video-production/references/roles-and-handoffs.md#岗位如何做判断)。复杂任务按[进度与续作](references/progress.md)记录实际进展。
2. **转成实际交付。** 模型正文、工作流与参考素材交给 [H3 提示词技能](../h3-visual-prompting/SKILL.md)，用户指定 Seedance 或双版本时走[双版本交付](references/prompt-pair.md)。要求预演时走[DirectorDesk 交接](../directordesk-h3-previs/references/h3-handoff.md#给写剧本的对话)。按[成稿倒查](references/review-loop.md#从成稿倒查镜头)核对实际交付。
3. **用样片复核。** 难镜头按[逐事件验收](references/event-validation.md)定义可见或可听证据。用[样片反馈](references/sample-review.md#拿到样片后)追查最早偏差，想比较 H3 改写时用[首次 H3 配对试拍](references/sample-review.md#首次-h3-配对试拍)。

## 研究、验证与知识进化

遇到反复偏差或真正影响创作的未知条件时，按[完成一轮学习](../short-video-production/references/research-and-update.md#完成一轮学习)提出一个可验证的问题，按实际证据更新对应技能和[研究记录](../short-video-production/references/technique-findings.md)。未生成的方案记为待验证。维护时遵循[维护规范](../../../MAINTENANCE.md)和[项目状态](../../../PROJECT_STATUS.md)。
