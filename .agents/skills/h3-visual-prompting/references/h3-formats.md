# H3 官方结构与 1160 输入

## 从官方正文到本机交付

1. **先确定实际输入和成片。** 根据下节选择原生文字/关键帧模式或 Ref2VA。用同一份导演安排核对真正的切点、人物站位、道具去向和声音，相关状态逐段写进模型实际收到的正文。只转格式时沿用用户已经确定的镜头与动作。
2. **读取 MiniMax 官方技能对应的指南。** 优先读取同一技能目录下已安装的 `h3-prompt-writing/SKILL.md`，配套读取 `h3-prompt-writing/references/base-en.txt`（T2VA、I2VA、FL2VA、L2VA）或 `h3-prompt-writing/references/ref-en.txt`（Ref2VA）。用官方指南定模型正文的字段、顺序、引用语法、真实切点和对齐句。当前工作区缺少本地官方副本时可读取官方仓库文件。 [官方技能](https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/h3-prompt-writing/SKILL.md) · [基础模式](https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/h3-prompt-writing/references/base-en.txt) · [全参考模式](https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/h3-prompt-writing/references/ref-en.txt)
3. **按实际接入方式交付。** 原生输入使用官方正文和实际接线。1160 自动分段和素材调度按本页[本机封装](#适配本机-1160)组装外层；用户只贴单段且已手动绑图时，可以直接交付正文。先核对模式和实际槽位，再按[成稿倒查](../../short-video-supervisor/references/review-loop.md#从成稿倒查镜头)检查动作、持物、布景和接点有没有在中文执行稿到最终正文的转写中丢失。

## 选择提示词模式

| 模式 | 使用条件 | 写法 |
| --- | --- | --- |
| Ref2VA / R2V | 用实际加载的图片、视频或音频传递人物、场景、构图、动作或音色 | 六字段；说明每份参考负责什么，在实际生效的镜头再次引用 |
| T2VA | 纯文字生成音视频，未使用参考图片、视频或音频 | 三字段，模型正文第一行采用 `integrated_multimodal_description: [Shot 1] ...` |
| I2VA | 原生首帧工作流，输入的是实际开场构图 | 官方首帧对齐句、空行、三字段；从图中可见状态接到后续动作 |
| FL2VA | 原生首尾帧工作流，确切掌握开场和最后画面 | 官方首尾帧对齐句、空行、三字段；写初态、中间动作和如何自然到达末态 |
| L2VA | 原生尾帧工作流，用尾图约束结果 | 官方尾帧对齐句、空行、三字段；推导合理初态，逐步收束到尾图 |

只用于分析的图、视频或音频可转成文字依据，模式仍由本次实际送入模型的素材决定。用户锁定的参考素材缺失时，标明相应交付待绑定。

- **原生三字段**：`integrated_multimodal_description`、`overall_soundscape`、`non_diegetic_music`。
- **原生关键帧模式（I2VA / FL2VA / L2VA）**：首行必须严格使用下方固定对齐句，**空一行后**进入三字段，**不要套用本机 1160 `[SHOT_START]` 外层**（1160 遇到图片一律进 Ref2VA；要在 1160 内把首尾图作语义参考，改用 Ref2VA 六字段并标 `[keyframe completion]`）。
- **本机对照参考**：有效时长依实际帧数及节点确定，首尾图先按目标画幅准备；原生预设见本机 `ComfyUI-JZL-MiniMax-H3/support_llama/presets/minimax_{i2va,fl2va,l2va}.py`。 [MiniMax 原生基础模式指南](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md)

```text
# I2VA（首帧落在 [Shot 1] 的 0.00 秒；后续允许切镜 [Shot 2]...）
For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.

# FL2VA（注意 Picture 1/2 无尖括号、Shot 1/N 无方括号；N 为末镜编号，S.SS 为两位小数有效时长）
How the reference pictures align with the target video — Picture 1 (from Shot 1) aligns with the 0.00-second mark of the target video; Picture 2 (from Shot N) aligns with the S.SS-second mark of the target video.

# L2VA（注意 <Picture 1> 有尖括号、[Shot N] 有方括号；N 为末镜编号，S.SS 为两位小数有效时长）
How the reference pictures align with the target video — <Picture 1> (from [Shot N]) aligns with the S.SS-second mark of the target video.
```

FL2VA 默认单镜以保持连续插值，指定多镜时由实际末镜抵达尾帧；L2VA 同样由实际末镜落在 `<Picture 1>`。两种句子的 `Picture` 和 `Shot` 括号写法不同，不得互换。

### 素材职责与运行环境预检

- **独立编号原则：** 记录实际启用的素材类别、编号、槽位名及职责。仅提供角色外观的图片作 `<Subject N>` 来源时，不单列 `<Picture N>`；图片承担首尾帧、构图或分镜面板才单列。视频仅给动作时在主体定义注明；无启用音轨不写 `<Audio N>`。编号在图/视/音各类别内独立计数。
- **语义锚点 vs 节点硬控制：** Ref2VA 中写「某图为首/尾帧」属提示词语义锚点；原生 `I2VA/FL2VA/L2VA` 与导引帧属工作流层硬控制。能否同开由实际节点决定，不可把文字锚点宣称为硬绑定。
- **长度限制口径：** 在线 API 角色数、时长与字符上限查官方文档，本机以节点和日志为准；不预设未经核实的 7000 字符或固定 token 上限。正文超限先保锁定项与关键动作，去冗余后仍超再拆段。

### 完整微事件与生成段边界

区分独立生成段和段内镜头。默认优先让每个独立生成段完成可辨认的微事件、情绪节拍或稳定动作阶段；时长、素材和模型能力合适时保留较长的连续动作，不按固定秒数平均切。完整微事件可以包含多个镜头，也可以是不变化的观察或等待，不要求每段都创造新剧情。

拆段前比较：在同一次生成保留动作链、在自然状态或视觉接点拆开、使用实际帧/运动参考续接。优先选既保住用户意图又可执行的方案。完成接触、落脚、持物稳定、揭晓、明确视点/地点/时间变化通常是较好的边界；仅因时长到达而在未完成的手部接触或复杂转身中切断会增加漂移风险。

并非禁止拆分未完成动作。如果用户要求连续舞步、长镜、未完成转身或跨段声画匹配，按下节核对真实帧输入、动作参考和剪辑能力，记录实际身体朝向、支撑脚、道具位置、未消失的动势、相机与声场。不能以文字声称已取得精确接帧。无法可靠续接时，考虑减少同拍负荷、改为可匹配遮挡切或按剧情自然重组；不擅自改变用户锁定的镜头结构。

每段时长遵循实际入口及有效输出，不套用外部项目的统一上限；段内镜号和切点独立重算，后期项目绝对时间留在导演表。

### 跨生成段的实际帧输入

- 先按[段间剪接](../../video-scene-direction/references/camera-and-cutting.md#让独立生成的片段能接起来)决定观众是否应看到换机位。计划用剪辑硬切时，前后各自交付可独立生成的片段，在正文写明接点两侧的状态。外部段间切点留给剪辑安排。`[Shot N] At MM:SS.mmm` 仅用于同一次生成内部的真实切镜。对切点要求精确而当前工作流还缺少样片验证时，优先把两个机位拆开生成。
- 要保持同一机位连续时，优先从已通过的上段选一张干净的接点 PNG。把上段剪到这张图对应的实际帧，并通过支持实际首帧的输入接到后段 I2VA。只有首尾都已有合适的实际目标图时使用 FL2VA，并按实际有效时长填写对齐句。送入原生节点的是相应模式的模型正文和真实图像。角色三视图、空布景和带字幕的截图分别按其用途管理。
- 使用当前 1160 的 Ref2VA 调度时，若选择加入上段末帧，把它作为构图和动作阶段参考，并用实图编号与实际槽位绑定。身份图与布景图仍按各自任务引用。只有经节点实际接入首帧条件时，才把首帧当作锚点。需要更高的时间连续精度时，可在支持的原生版本核对图像和视频引导输入与帧索引，再决定是否启用。 [MiniMax H3 基础模式](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md) · [ComfyUI 原生帧引导](https://docs.comfy.org/tutorials/video/minimax/minimax-h3-native#anchoring-guides-at-any-frame-15439)

如果用户明确采用有前导运动上下文、尾部预留帧或独立全局提示词的工作流，先核实实际节点，再按[生产区间及接入规范](../../short-video-production/references/h3-batch-production.md#实际续接工作流的保留区间)区分解码与保留时间、素材职责及最终送模内容。普通原生和 1160 交付仍保持现有字段、段内时间和实际引用，不凭外部示例新增控制字段或固定缓冲参数。

## Ref2VA 六字段分别负责什么

导演六段式用于把实际参考素材和成片意图落进 Ref2VA 正文。动笔时先定观众会看见的过程和结果，再核对参考素材能承担哪些职责。输出严格按下表顺序。纯文生用 T2VA 三字段，同样做导演设计。

| 字段 | 放入的内容 |
| --- | --- |
| `subject_definitions` | 每个需要追踪的内容各占一行，写清来源、可辨认特征和职责。同一角色的脸、衣服或动作来自不同素材时，合进一个 `<Subject N>`，逐份限定其作用 |
| `summary` | 用一个短段概括目标、主要参考关系和镜头最终结果。开头用实际任务类型标记。参考视频只提供走位、机位或节奏时用 `[reference generation]`；实际帧锚点用 `[keyframe completion]`。存在多种任务关系时可用 `+` 组合 |
| `retention_analysis` | 每个已定义标签对应一行，写清在哪一镜或哪一段生效、继承什么、允许改变什么。保留程度只针对已定义的职责。参考只负责身份时，新动作和新背景可以与身份的 `fully_preserved` 共存 |
| `detailed_description` | 全片共用的画风与光线先写在 `[Shot 1]` 前。逐镜写当前构图、主体位置和姿势、场景地标、主动作及结果、跟随或揭示的机位、背景响应和当下的声音。在素材真正提供身份、构图、动作或声音的位置写回对应标签 |
| `overall_soundscape` | 整段可听的环境底声、动作音效和非语言人声。安静环境也可有轻微底噪 |
| `non_diegetic_music` | 观众听到的配乐。现场收音机、唱歌或角色听得到的音乐放到镜头正文。无配乐写 `N/A` |

有参考才绑定对应来源。普通身份参考可写进 `<Subject N>` 的定义；图本身承担首帧、构图或多格分镜时，再单列 `<Picture N>` 并标出用到的镜头或面板。视觉关联可用 `fully_preserved`、`partially_preserved`、`attribute_transfer`、`weak_reference`。音频标记根据需求选 `fully_copy`、`partially_copy`、`reference` 或 `weak_reference`。参考音色时把本镜实际台词写清楚。 [MiniMax 官方全参考指南](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_ref_en.md)

视频的运镜、切镜与时间结构可以由独立的 `<Video N>` 描述。只借某个主体的表演或动作时，在该主体定义中注明视频来源，在实际镜头用同一主体标签写出动作。独立使用的视频标签需在定义和保留分析中各有一行。视频和音频各自编号，只有实际启用的音轨才能引用 `<Audio N>`。`<Audio N>` 在 `subject_definitions` 中只说明引用关系（如 `<Audio 1> is the voice-timbre reference for <Subject 1> (S1).`），不在该行主观形容音色；所需的发声质感写进 `detailed_description` 说话动作句，并写出本镜实际台词。复用录音时注明复用范围和生效时机。

Ref2VA 的任务标记依据实际使用关系。`[video editing]` 适用于直接修改原视频，`[video continuation]` 适用于从它继续生成；只取拍法仍属 `[reference generation]`。直接复用已启用的声音信号用 `[audio reuse]`，只借音色、音质、节奏或延续感用 `[audio reference]`。多个目的组合时各写一次。视频文件内含声音但未实际接入音轨时，照实际输入写引用。

检查正文是否可由画面与声音验收，关键细节写到生效镜头；运镜语法（`Type + Amplitude + Speed`）与质感密度（`Ref2VA` 生成通常 `350–500` 英文词、基础模式约 `150–300` 词）见[镜头设计与提示词增强](shot-enhancement.md)。 [MiniMax 官方提示词技能](https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/h3-prompt-writing/SKILL.md) · [MiniMax 全参考指南](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_ref_en.md)

- **语言与镜头号：** 正文写英文，对白和画内原字保留原语言；`Ref2VA` 风格开场放在 `[Shot 1]` 前，基础模式写在 `[Shot 1]` 后。`[Shot 1]` 不带时间戳；后续真实切镜用 `[Shot N] At MM:SS.mmm, ...`。
- **发声与声景分层：** 说话人按成片首次发声顺序编 `(S1)`、`(S2)` 跨镜复用（合说 `(S1,S2)`），台词写成 `<d>[Language] 原文</d>`，语气放标签外。画外音写 `says in an off-screen voiceover` 并紧接写嘴唇闭合。仅复用原音轨 `<Audio N>` 中的歌词且现场角色未唱时，不额外编 `(Sx)`。跨镜续句两侧接点标 `<scenetrans>` 并写声音连续；片尾截断用 `<cutoff>`。画内可见原字用英文双引号括起。`overall_soundscape` 写 `1–4` 句环境/物理声（非纯静音不写 `N/A`、不含 `<d>`），`non_diegetic_music` 写 `1–3` 句体裁/乐器/速度/动态（无配乐写 `N/A`），`<Audio N>` 按所属层填入。 [ComfyUI 提示词与镜头规则](https://docs.comfy.org/tutorials/video/minimax/minimax-h3-prompt-guide)

## 对白与静默控制

- **台词原文与标点：** 列出每次发声与原文，一句只在发声位置写一次；动作触发、对象与语气放 `<d>` 外，标签内保留 `[Language] 原文` 且只保留表达所需的 `, . ? !`（删掉多余波浪线、emoji 或项目符号）。
- **音色定型与首尾闭唇：** 说话人首次发声须在 `<d>` 外给出可复现的音色条件（如参考 `<Audio 1>` 的音色或具体年龄段/性别/音高/语速，不在 `<Subject N>`/`<Audio N>` 定义行堆主观音色词）；`[Shot 1]` 开场前约 1 秒先落起幅构图、呼吸或动作起势再出现第一句 `<d>`，并在句尾紧跟自然闭唇、停顿或下一可见动作以防止句末继续乱张嘴；画外音使用 `says in an off-screen voiceover: <d>...</d> while his lips remain completely closed`。
- **多声部与跨镜规则：** 合说用 `(S1,S2)`；跨镜续句在前后镜连接处各标 `<scenetrans>` 并写明声音连续（如 `continues seamlessly across the cut`），片尾截断用 `<cutoff>`；若仅复用歌曲 `<Audio N>` 的歌词而现场角色并未演唱，直接引 `<Audio N>` 触发点而不新建 `(Sx)`。
- 例：`The woman (S1) speaks in a calm, lightly raspy alto voice: <d>[Chinese] 你先把伞收起来吧。</d> Her lips close cleanly over a quiet pause.`（在 `Ref2VA` 的 `retention_analysis` 内不得写 `(S1)` 等说话人编号；`summary` 必须以 `[reference generation]`、`[keyframe completion]`、`[video editing]`、`[video continuation]`、`[audio reuse]`、`[audio reference]` 之一或其 `+` 组合开头且不可重复。）
- **切镜静默与防误发声：** 要静默的表演用视线、闭唇微笑、肩部放松和手上动作写出来；**切镜进入纯静默人物近景/特写时，将 `with lips softly closed` 直接写在 `[Shot N]` 第一句建立初始构图与表情**，防止首帧带出前段或默认发声的微张嘴惯性。出现额外说话时，检查静默段有没有「准备打招呼」「动嘴」「笑出声」等可能引向发声的描述，按导演意图换成准确的可见动作。纯环境声片段省去发声编号和标签。`overall_soundscape` 写环境声、动作声与确实需要的非语言声音，歌词和台词放在实际发声的镜头。无配乐时明写 `non_diegetic_music: N/A`。 [MiniMax 官方基础模式指南](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md) · [ComfyUI 提示词与声景规则](https://docs.comfy.org/tutorials/video/minimax/minimax-h3-prompt-guide)
- 样片多说、复读或说不清时，先定位发生在开口前、句中还是句后，并查嘴是否跟着动。核对实际送进节点的正文、增强是否重写台词，以及参考视频或音频有无原人声被带入。只有多余音频时，可保住画面并按时间线剪掉多余人声，用底声补齐；嘴也在多说时，重做对应片段或调整镜头覆盖。需要逐字交付时，独立录制准确音轨，并复查口型或按实际入口使用音频引导。

## 画内文字与可读性

- 招牌、包装、道具屏幕等需要读得出的文字，在对应镜头正文中用英文双引号括住原字。写明载体、固定位置、排向、字色和背景对比。地点名、素材槽名以及台词本身各有职责；需要给观众看到的原字，在实际入画处再明确绑定到载体。
- 给文字一个能读清的起止阶段，确保字面完整入画、焦点和亮度允许阅读，并在机位快速运动、反光或遮挡到来前让观众读到。优先照用用户原字，名称未定且允许补全时可用简短常见字。用户无需文字信息时，可直接设计成素面、图形或材质。画内招牌和后期字幕分别安排。 [MiniMax 画内文字规则](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md) · [ComfyUI 画内文字规则](https://docs.comfy.org/tutorials/video/minimax/minimax-h3-prompt-guide)
- 样片先区分文字没入画、整面太小或失焦、实际字形错漏、同一载体跨帧变字，再改构图或文字控制。在反射场景中先辨认文字是直接出现还是镜中倒影，按用户意图规划取景。必须逐字正确的内容可用含准确文字的实际场景图或后期贴字。贴字时检查透视、运动、遮挡和亮度随载体变化。

## 交付前审查官方正文

- **T2VA** 按官方示例排版，三个字段在各自的行内开始填写。第一行把 `[Shot 1]` 紧接在 `integrated_multimodal_description:` 后，先写画风和起始构图，再按动作顺序叙述。1160 的单镜内用动作顺序和明确触发安排节奏。实际切镜另起递增的 `[Shot N]`，用单一的 `At MM:SS.mmm` 写切点。Seedance 的时间段可作为导演稿，转成 H3 正文时依真实镜头数量组织。
- **Ref2VA** 按上表的顺序保留六字段。首镜从 `[Shot 1]` 直接写画面；后续实际切镜用 `[Shot N] At MM:SS.mmm`。时间范围可留在导演稿。最后按实际绑定顺序核对素材槽和编号，确认每个参考标签的职责与对应保留标记一致。同一标签同时承担身份和服装、且计划调整服装时，可用 `partially_preserved` 逐项写明身份保留与服装变化。
- **语言** 按[分级成稿](../../video-scene-direction/references/prompt-enhancement.md#h3-四阶段成稿)，L1 以核对后的共享设计/执行记录、L2/L3 以中文模型执行稿为依据写自然英文；L0 保留原文和非目标内容。按必要事件或[逐拍保留细节](../../video-scene-direction/references/prompt-enhancement.md#逐拍保留细节)倒查每个实际镜头。逐项复核方向、起终点、持续状态与声音落点。对白、画内文字、角色或槽位需要精确匹配的名称保留原文。本机封装按下节交付。
- **声音和文字** 按[对白与静默控制](#对白与静默控制)核对明示的发声次数、标签与非对白声景。需要与动作、接触卡点的声响及场内音乐必须紧跟触发动作写进对应 `[Shot N]`，不能只留在 `overall_soundscape`；`<d>` 须带 `[Language]` 前缀且不得出现在 `overall_soundscape` 或 `non_diegetic_music`。完整静音时两个声音字段填 `N/A`。要求读到字时按[画内文字与可读性](#画内文字与可读性)检查实际镜头。

官方示例见纯文生 [门缝里的钥匙](examples/door-key-t2va.txt)、全参考含对白 1160 [茶室对坐留白](examples/ref2va-dialogue-1160.txt) 及原生首尾帧 [雨中撑伞 FL2VA](examples/fl2va-umbrella-native.txt)。可用[格式检查器](../scripts/check_h3_prompt.py)静态校验五种模式，完整参数详见[检查器与对照指南](../scripts/README.md)。 [MiniMax 官方基础模式指南](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md)

### 检查器可选参数与回归测试

- **默认校验：** 五种模式字段与顺序、原生关键帧对齐首行与空行（拒绝套 1160）、连续镜号与递增切点（1160 省略 `--duration` 时按 `**时长**` 检验）、Ref2VA `summary` 6 类任务前缀、`retention_analysis` 枚举与禁放 `(Sx)`、`(S0)` 非法 ID、`<d>[Language]` 前缀与声音字段禁放 `<d>`，以及 1160 三组调度槽前缀/数量覆盖。
- **可选参数：** Ref2VA 可启 `--strict-reference-coverage` 检查标签闭合与图槽全覆盖；已核对素材计数或长度上限时传 `--asset-counts`（非负三元 JSON）和 `--max-body-chars`。版本对比复用上述全部校验（默认锁首行，可传 `--allow-header`）。
- **参数明细与测试边界：** 完整命令行选项与单元测试列表见[检查器与版本对照指南](../scripts/README.md)；动作物理与语义遵循交由[终审与样片验收](../../short-video-supervisor/references/review-loop.md)。

```bash
python scripts/check_h3_prompt.py prompt.txt --mode ref2va --duration 15 --asset-counts '{"Picture":1,"Video":0,"Audio":0}' --strict-reference-coverage --max-body-chars 6000
python -m unittest discover -s scripts -p 'test_check_h3_prompt.py' -v
```

## 适配本机 1160

- **交付外壳与语言：** 常规生成交付完整 `[SHOT_START]`..`[SHOT_END]` 分段块（原生 `I2VA`/`FL2VA`/`L2VA` 不套外层）。外层标题与元数据用中文，`===H3_PROMPT===` 默认英文（指定中文正文可参考[最后一块饼干](examples/biscuit-1160.txt)）；字段、标记、台词、画内字和槽名按原文保留。纯文生填三字段与空 `slots:[]`，带参考填六字段与实际槽位。
- **时长与分段：** 每个 `[SHOT_START]` 块对应一个独立生成段，块内 `[Shot N]` 从 `[Shot 1]` 编号；当前本机「短剧创作 V10」每段时长支持 `4–20` 秒整秒步进（多段共用面板时长；旧版节点或原生预设按实际界面为准）。排期与参考视频时长见 [DirectorDesk 参考时长](../../directordesk-h3-previs/references/h3-handoff.md#有效参考时长)。
- **槽位顺序、V10 边界与配对规则：** 图、视、音分别进对应槽位并独立从 `1` 编号；**注意本机 V10 `短剧创作` 节点已移除参考视频输入（仅支持图片与音频槽位，需传 `<Video N>` 时用旧资产管理器或原生 `MiniMaxH3ReferenceToVideo`）**，且穿透模式（`主界面文本`）下按资产配置的 `类型+字母` 精确键匹配（如 `角色:角色A`、`场景:场景A`、`音频:音色A` / `音色:音色A`），不再像旧版按人物显示名模糊匹配，正文也不得残留未编译的 `@角色A`。`1160` 启用视频参考时还会把 `AUDIO_INSTRUCTION` 前 `N` 个槽位按序配对给 `VIDEO_INSTRUCTION` 前 `N` 个视频作同步音轨，第 `N+1` 个起才是独立参考音频。
- **工作流预设：** 不凭提示词或 INT8 推断采样步数。旧 `Ref2VA INT8 + Ref2V Turbo v0.1` 4 步与 `Pika H3 Flex Ref2VA` 6 步 LCM 为不同适配器预设，按实际接入节点和日志核对。 [ComfyUI 原生 R2V 与 Turbo](https://docs.comfy.org/tutorials/video/minimax/minimax-h3-native) · [ComfyUI Pika H3 Flex](https://docs.comfy.org/tutorials/video/pika/pika-h3-flex)

下例为可粘贴六字段调度参考（无参考纯文字试测留空三组 `slots`）。

```text
[SHOT_START]
### Video_001
**标题**: 白兔和胡萝卜
**时长**: 10 秒
**景别**: 中近景
**运镜**: 固定
**角色**: 小白兔
**场景**: 木桌窗边
**道具**: 胡萝卜
**动作描述**: 小白兔拿起胡萝卜，咬一口后抬眼。
**氛围光影**: 午后自然侧光，背景窗帘在可辨认的焦外。

===H3_PROMPT===
subject_definitions:
<Subject 1> is the round white rabbit in <Picture 1>, with fine white fur, pink inner ears and dark eyes.
<Subject 2> is the orange carrot with a short green top in <Picture 2>.

summary:
[reference generation] In one continuous tabletop shot, <Subject 1> picks up <Subject 2>, takes one small bite and looks toward the camera.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - facial proportions, round body, white fur and pink inner ears.
<Subject 2> (appears in [Shot 1]): partially_preserved - orange color, green top and proportions; one bite leaves a small notch.

detailed_description:
Natural afternoon side light reaches a pale wooden table by a slightly open window. A white plate sits in front of the rabbit. A cream curtain is visible in the upper-left background, with enough detail to see its lower hem.
[Shot 1] In a locked medium close-up, <Subject 1> sits behind the table with both ears and front paws inside the frame. It lowers its gaze to <Subject 2> and its nose twitches. Around the third second, it slowly lifts the carrot with both front paws. As it lifts the carrot, a light draft from the open window pushes the curtain hem inward once. The cloth drops back and settles behind the rabbit. Around the fifth second, one small bite leaves a notch in the carrot. The rabbit chews softly, then holds the carrot and lifts its eyes toward the camera during the final three seconds. Its ears tilt slightly while the tabletop and plate stay in place.

overall_soundscape:
Quiet room tone, a light tap from the plate as the carrot lifts, one faint rustle from the curtain and a small crisp crunch followed by soft chewing.

non_diegetic_music:
N/A

===SCENE_INSTRUCTION===
{"slots":["角色:角色A","道具:道具A"]}

===VIDEO_INSTRUCTION===
{"slots":[]}

===AUDIO_INSTRUCTION===
{"slots":[]}
[SHOT_END]
```

将样例的槽位、素材称呼和时长替换为本次实际值。场景图作为真实参考加入时，按槽位顺序同步更新全部图号；纯文字补充的小物可直接写在镜头正文。
