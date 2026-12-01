---
name: adult-scene-direction
description: |
  成人向短视频场面调度与 MiniMax H3／ComfyUI 1160 提示词专长。
  覆盖写实/半写实亲密场景的解剖准确性、男女生殖器、男娘/femboy/otokonoko、扶他、贞操锁、常见插入体位、足交/手交/口交/乳交、液体高潮、dirty talk、着衣露出、享受声与多语言对白、第一人称双手入画、接触绝对状态锁定、异形修复。
  当用户涉及成人内容、NSFW、生殖器、插入、口交、足交、手交、乳交、手淫、高潮、呻吟、男娘、贞操锁、体位、湿润、精液等任何成人向元素时优先调用。
  与 h3-visual-prompting 严格配合输出六字段/三字段正文；由 short-video-supervisor 调度时作为专长岗位自动介入。
---

# 成人场面调度与 H3 提示词

专门处理成人向内容在 H3 / 1160 中的高频风险：生殖器异形、接触融合、享受声失控、第一人称双手不自然、男娘/扶他/贞操锁锁定失败、非插入玩法描述不足。

先读或复用[统一导演执行计划](../short-video-supervisor/references/execution-plan.md)。本入口不再重复分派通用运镜、站位或成稿流程；按本次实际风险打开下方 references。已确认的角色、服装、对白、画幅和镜头意图作为改写约束。

与现有技能的关系：
- 由 `short-video-supervisor` 调度时作为专长岗位自动介入。
- 与 `video-scene-direction` 互补，只负责亲密接触、解剖与声音层。
- 与 `h3-visual-prompting` 严格配合：所有成稿必须符合官方六字段（Ref2VA）或三字段（T2VA），成人增强只写入字段内部。走[官方正文与本机交付](../h3-visual-prompting/references/h3-formats.md#从官方正文到本机交付)。
- 需要白模预演时仍走 `directordesk-h3-previs`。

## 使用要点

1. **边界确认**  
   写实程度、是否允许露出、人称、对白语言、时长、解剖类型（普通男女 / 男娘 / 扶他）。

2. **资产**  
   优先局部参考（见 [explicit-reference-assets.md](references/explicit-reference-assets.md)）。只有穿着全身图时，必须在正文强化解剖与露出瞬间锁定。

3. **设计强制检查**（成人场次特有）  
   - 关键接触/露出瞬间是否写清正确解剖与响应（接触驱动反应）  
   - 动作是否拆成清晰先后顺序，同一时间只让一个主接触成为焦点  
   - 享受声与对白是否分离控制  
   - 第一人称双手是否始终可见且自然  
   - 特殊解剖（男娘、扶他、贞操锁）与特殊玩法（足交等）是否被正向锁定

4. **成稿**  
   按 `h3-visual-prompting` 官方格式输出。成人专属写法见 references。交付前按[统一终审](../short-video-supervisor/references/review-loop.md#第二轮只从实际生效的正文重建画面)核对实际正文。

5. **终审重点**  
   只看模型实际会读到的正文：解剖是否在可见时被明确描述、接触因果是否清楚、声音是否与动作同步、特殊设定是否保持。

## 核心原则（必须遵守）

- **可见才描述**：生殖器、接触、形变只在实际出现时机写清正确形状与比例。露出瞬间是锁定黄金窗口。
- **正向精确描述优先**：`accurately shaped`、`correct proportions`、`natural soft deformation`、`clear contact` 等。
- **正向重复关键事实**：插入、接触、正确解剖、锁具状态至少在 summary / action / end state 出现 2–3 次。
- **接触驱动反应**：接触发生时，被接触部位必须有可见响应（形变、挤压、湿润 indents、肌肉紧张），与 director skills 的 contact-driven reactions 对齐。
- **动作拆分**：同一时间只让一个主要接触/露出事件成为焦点。
- **声音分层**：非语言享受声放 `overall_soundscape` + 动作同步；对白用标准标签 + `<d>[Language] 原文</d>`。
- **参考职责清晰**：身份图（即使只有穿着）与局部解剖图分开；只有穿着图时 retention 用条件句覆盖露出后状态。
- **男娘 + 锁具**：外表女性化 + 男性下体 + 锁具正确锁住，三件事必须同时正向锁定。

## 推荐阅读顺序（按本次风险取用）

**解剖与特殊设定**
- 生殖器异形 / 比例崩坏 → [anatomy-writing.md](references/anatomy-writing.md) + [genital-anatomy.md](references/genital-anatomy.md)
- 男娘 / Femboy → [femboy-and-otokonoko.md](references/femboy-and-otokonoko.md)
- 扶他 → [futanari-and-mixed.md](references/futanari-and-mixed.md)
- 贞操锁 → [chastity-cage.md](references/chastity-cage.md)

**动作与表现**
- 常见体位与特殊玩法（含足交/手交/口交/乳交） → [positions-and-acts.md](references/positions-and-acts.md)
- 液体、湿润、高潮 → [fluids-and-wetness.md](references/fluids-and-wetness.md) + [climax-and-orgasm.md](references/climax-and-orgasm.md)
- Dirty Talk → [dirty-talk-and-dialogue.md](references/dirty-talk-and-dialogue.md)
- 着衣露出 → [clothing-and-reveal.md](references/clothing-and-reveal.md)
- 多人 → [multi-person.md](references/multi-person.md)

**镜头、声音与实践**
- 成人向镜头与构图 → [camera-and-framing.md](references/camera-and-framing.md)
- 享受声与对白 → [pleasure-sound-and-dialogue.md](references/pleasure-sound-and-dialogue.md)
- 第一人称双手入画 → [first-person-intimacy.md](references/first-person-intimacy.md)
- H3 NSFW 最佳实践 → [h3-nsfw-best-practices.md](references/h3-nsfw-best-practices.md)
- LoRA / 触发词 → [lora-and-trigger.md](references/lora-and-trigger.md)

**资产与排错**
- 参考资产绑定 → [explicit-reference-assets.md](references/explicit-reference-assets.md)
- 常见失败与文本修复 → [common-failures.md](references/common-failures.md)

## 与调度台协作

当 `short-video-supervisor` 分派成人场次时，本技能负责：
- 解剖与接触层的导演稿
- 局部参考建议与绑定写法
- 享受声与对白的最终控制
- 异形风险的事前规避与事后文本修复建议

交付时附带简要风险提示（哪些部位最容易崩、建议生成策略）。不重复通用运镜与成稿流程。
