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

原生三字段是 `integrated_multimodal_description`、`overall_soundscape`、`non_diegetic_music`。I2VA、FL2VA、L2VA 的首行从官方原文取对应固定句，替换末镜编号和有效时长（如适用）。有效时长依实际帧数及节点行为确定，首尾图先按目标画幅准备。本机亦可在 `ComfyUI/custom_nodes/ComfyUI-JZL-MiniMax-H3/support_llama/presets/` 查阅对应的 `minimax_i2va.py`、`minimax_fl2va.py`、`minimax_l2va.py`。 [MiniMax 原生基础模式指南](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md)

原生固定句之后留一个空行，再进入三字段。I2VA 的首帧落在 `[Shot 1]` 的 0.00 秒。FL2VA 先设计首帧到尾帧的连续可行路径，默认单镜；指定多镜时，由实际末镜抵达尾帧。FL2VA 与 L2VA 用实际末镜编号和两位小数的有效时长。两种句子的 `Picture` 和 `Shot` 括号写法不同，按各自官方模板原样取用。

### 素材职责与运行环境预检

先记录本段实际启用的素材类别、编号、槽位名称、提供的特征以及用途（身份、动作、构图、真实首尾帧、音色、音轨等）。只给角色外观的图片作为主体来源，不新增单独的 Picture 定义或保留条目；若图片另承担构图或分镜锚点才单列。视频只提供人物动作时可在主体定义内注明视频来源，不强行单列整段视频职责；没有启用相应音轨时不写 Audio 标签。编号按实际加载的类别独立计数，不能只按文件数或槽位字符串数推测。

区别两类约束：Ref2VA 中写某参考图为首/尾画面，是提示词层面的语义锚点；实际接入原生 I2VA/FL2VA/L2VA、导引帧等，是工作流层面的帧控制。身份一致性和硬首帧可同时是用户意图，但实际能否在同一工作流接入由节点能力决定，不从图片用途自动推断互斥，也不将文字锚点宣传为硬绑定。在线 API 输入角色、数量、分辨率、时长、字符上限按对应版本的官方文档核对；本机按实际节点、工作流和日志，不能把第三方仓库列出的在线参数当本机默认。

明确区分模型正文和 1160 外层封装。若有真实限制，按运行环境的计量口径检查；不要设置未经核实的固定 7000 字符或固定 token 上限。格式正确不代表模型能处理全部动作负荷。模型正文超限或含不支持的输入时，优先保留锁定项与必要动作，去冗余后才决定拆分或改工作流。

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

视频的运镜、切镜与时间结构可以由独立的 `<Video N>` 描述。只借某个主体的表演或动作时，在该主体定义中注明视频来源，在实际镜头用同一主体标签写出动作。独立使用的视频标签需在定义和保留分析中各有一行。视频和音频各自编号，只有实际启用的音轨才能引用 `<Audio N>`。只借音色就为目标角色写实际台词。复用录音时注明复用范围和生效时机。

Ref2VA 的任务标记依据实际使用关系。`[video editing]` 适用于直接修改原视频，`[video continuation]` 适用于从它继续生成；只取拍法仍属 `[reference generation]`。直接复用已启用的声音信号用 `[audio reuse]`，只借音色、音质、节奏或延续感用 `[audio reference]`。多个目的组合时各写一次。视频文件内含声音但未实际接入音轨时，照实际输入写引用。

检查正文是否可以从画面和声音验收。关键现场变化写明触发者、受影响的物件、可见过程与残留，并在下一镜接续。机位写明从何处出发、为何移动、最终露出什么。环境通篇持续的声音放进声景，接触音、对白及场内音乐在发生的镜头标出。英文官方指南给出的常规长度用于判断描述是否充分，镜头数量、对白和关键事件决定本机提示词实际写多细。 [MiniMax 官方提示词技能](https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/h3-prompt-writing/SKILL.md)

按官方格式交付时，描述正文写英文，对白和可见文字保留原语言。Ref2VA 的风格开场放在 `[Shot 1]` 前；基础模式写入 `[Shot 1]`。第一镜从片头开始；后续镜头才加递增的切点，如 `[Shot 2] At 00:04.250, cut to an insert of the loose hinge.`。对白使用稳定的 `(S1)`、`(S2)`，台词写成 `<d>[Chinese] 你准备好了吗?</d>`，说话人和语气写在标签外。画外音说明嘴唇保持闭合；跨镜台词按官方 `<scenetrans>` 处理。 [ComfyUI 提示词与镜头规则](https://docs.comfy.org/tutorials/video/minimax/minimax-h3-prompt-guide)

说话、唱歌和独立旁白的编号按成片中首次发声顺序分配，同一个人跨镜复用，合说可写 `(S1,S2)`。Ref2VA 若在主体定义绑定目标角色音色，沿用成片的说话人编号。只有已复用的音轨里出现歌词、现场角色并未演唱时，用 `<Audio N>` 指明声源。跨镜延续同一句时，两段的连接处标 `<scenetrans>` 并说明声音连续。确因片尾截断的发声用 `<cutoff>`。官方英文画外音用 `says in an off-screen voiceover`，画面有对应角色时紧接对白写嘴唇闭合。实际要出现在画内的文字用英文双引号括起，保留原词和标点。

## 对白与静默控制

- 列出成片要听到的每次发声、说话人和原文。一句只在实际发声的位置出现一次，续句跨镜按官方连接写法。把动作触发、对象与语气放在 `<d>` 外，标签内保留语言标签和台词原文。需要说完一句再反应时，让结尾明确落到自然闭唇、呼吸或下一动作，给关键句留足时间。
- 要静默的表演用视线、闭唇微笑、肩部放松和手上动作写出来。出现额外说话时，检查静默段有没有「准备打招呼」「动嘴」「笑出声」等可能引向发声的描述，按导演意图换成准确的可见动作。纯环境声片段省去发声编号和标签。`overall_soundscape` 写环境声、动作声与确实需要的非语言声音，歌词和台词放在实际发声的镜头。无配乐时明写 `non_diegetic_music: N/A`。 [MiniMax 官方基础模式指南](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md) · [ComfyUI 提示词与声景规则](https://docs.comfy.org/tutorials/video/minimax/minimax-h3-prompt-guide)
- 样片多说、复读或说不清时，先定位发生在开口前、句中还是句后，并查嘴是否跟着动。核对实际送进节点的正文、增强是否重写台词，以及参考视频或音频有无原人声被带入。只有多余音频时，可保住画面并按时间线剪掉多余人声，用底声补齐；嘴也在多说时，重做对应片段或调整镜头覆盖。需要逐字交付时，独立录制准确音轨，并复查口型或按实际入口使用音频引导。

## 画内文字与可读性

- 招牌、包装、道具屏幕等需要读得出的文字，在对应镜头正文中用英文双引号括住原字。写明载体、固定位置、排向、字色和背景对比。地点名、素材槽名以及台词本身各有职责；需要给观众看到的原字，在实际入画处再明确绑定到载体。
- 给文字一个能读清的起止阶段，确保字面完整入画、焦点和亮度允许阅读，并在机位快速运动、反光或遮挡到来前让观众读到。优先照用用户原字，名称未定且允许补全时可用简短常见字。用户无需文字信息时，可直接设计成素面、图形或材质。画内招牌和后期字幕分别安排。 [MiniMax 画内文字规则](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md) · [ComfyUI 画内文字规则](https://docs.comfy.org/tutorials/video/minimax/minimax-h3-prompt-guide)
- 样片先区分文字没入画、整面太小或失焦、实际字形错漏、同一载体跨帧变字，再改构图或文字控制。在反射场景中先辨认文字是直接出现还是镜中倒影，按用户意图规划取景。必须逐字正确的内容可用含准确文字的实际场景图或后期贴字。贴字时检查透视、运动、遮挡和亮度随载体变化。

## 交付前审查官方正文

- **T2VA** 按官方示例排版，三个字段在各自的行内开始填写。第一行把 `[Shot 1]` 紧接在 `integrated_multimodal_description:` 后，先写画风和起始构图，再按动作顺序叙述。1160 的单镜内用动作顺序和明确触发安排节奏。实际切镜另起递增的 `[Shot N]`，用单一的 `At MM:SS.mmm` 写切点。Seedance 的时间段可作为导演稿，转成 H3 正文时依真实镜头数量组织。
- **Ref2VA** 按上表的顺序保留六字段。首镜从 `[Shot 1]` 直接写画面；后续实际切镜用 `[Shot N] At MM:SS.mmm`。时间范围可留在导演稿。最后按实际绑定顺序核对素材槽和编号，确认每个参考标签的职责与对应保留标记一致。同一标签同时承担身份和服装、且计划调整服装时，可用 `partially_preserved` 逐项写明身份保留与服装变化。
- **语言** 按[分级成稿](../../video-scene-direction/references/prompt-enhancement.md#h3-四阶段成稿)，L1 以核对后的共享设计/执行记录、L2/L3 以中文模型执行稿为依据写自然英文；L0 保留原文和非目标内容。按必要事件或[逐拍保留细节](../../video-scene-direction/references/prompt-enhancement.md#逐拍保留细节)倒查每个实际镜头。逐项复核方向、起终点、持续状态与声音落点。对白、画内文字、角色或槽位需要精确匹配的名称保留原文。本机封装按下节交付。
- **声音和文字** 按[对白与静默控制](#对白与静默控制)核对明示的发声次数、标签与非对白声景。完整静音时两个声音字段填 `N/A`。要求读到字时按[画内文字与可读性](#画内文字与可读性)检查实际镜头。

官方英文正文示例见[门缝里的钥匙](examples/door-key-t2va.txt)。[格式检查器](../scripts/check_h3_prompt.py)可从该技能目录运行，输入可以是正文或 1160 完整分段块。例如 `python scripts/check_h3_prompt.py references/examples/biscuit-1160.txt --mode t2va --duration 10`。它检查字段、镜号和切点，以及完整封装使用的分段标记和素材槽 JSON。语言与实际素材关系由交付审查核对。 [MiniMax 官方基础模式指南](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md)

### 检查器可选参数与回归测试

默认检查原有字段、镜号、切点和 1160 结构，并在 Ref2VA 的 `retention_analysis` 中校验明确的单行 `<Subject N>`、`<Picture N>`、`<Video N>` 或 `<Audio N>` 条目（可带括号内用途/镜号说明，冒号后为固定英文关系标记）。视觉条目只接受 `fully_preserved`、`partially_preserved`、`attribute_transfer`、`weak_reference`；音频只接受 `fully_copy`、`partially_copy`、`reference`、`weak_reference`。大小写、空标记、错类或未知值报错，未识别为上述结构的行不作枚举判断。默认不检查条目覆盖率；Ref2VA 可额外启用 `--strict-reference-coverage`，要求 `subject_definitions` 中每个独立定义标签恰好出现一次、在 `retention_analysis` 中恰有一行，并要求摘要、逐镜正文和声音字段使用的标签均已定义。只作为来源、嵌套在 Subject 定义中的 Picture/Video 标签不强制单独定义；若它们在其他字段中独立出现，则须有自己的定义和保留行。该检查只验证标签闭合，不判断素材职责、属性解释或实际绑定是否正确。T2VA 不增加此检查。版本比较器复用默认正文检查；严格覆盖需显式运行格式检查器。

已核对本段实际启用素材数量时，可额外使用 `--asset-counts`；三个独立类别必须全部提供非负整数，0 表示没有启用。只检查一段，多个 1160 分段分别校验，避免错误复用编号。它会检查正文中 Picture、Video、Audio 来源标签的索引是否在对应数量内；允许未被引用的素材，也不要求仅作为来源的 Picture/Video 另立条目。它不读取节点日志，不验证实际文件、绑定名称、语义职责或独立主体的保留关系。

若运行环境已确认正文字符上限，可选 `--max-body-chars` 传入正整数。计量的是提取并去首尾空白后的每段模型正文的 Python Unicode 字符数，不含 1160 元数据和 JSON 调度；不是 token、字节或在线接口的实际计费/限长证明。未传参数就不猜测上限。

从 h3-visual-prompting 技能目录运行（以下 6000 仅为演示，按实际入口替换或省略；素材数量也必须按日志填写，JSON 引号按所用 shell 传递）：

```bash
python scripts/check_h3_prompt.py prompt.txt --mode ref2va --duration 15 --asset-counts '{"Picture":1,"Video":0,"Audio":0}' --strict-reference-coverage --max-body-chars 6000
python -m unittest discover -s scripts -p 'test_check_h3_prompt.py' -v
```

测试覆盖原有模式、镜号及切点、来源图片无需独立定义、越界及禁用输入编号、独立计数、非法数量、正文长度、1160 单/多段入口、Ref2VA 关系标记枚举，以及可选严格覆盖检查中的缺失/重复定义、缺失/重复保留行、未定义引用和独立 Picture 锚点；版本比较复用枚举检查。脚本仅检测确定性结构与边界；动作物理可行性、景别、标签语义和实际声画遵循由[终审与样片验收](../../short-video-supervisor/references/review-loop.md)处理。

## 适配本机 1160

此项目默认只给可直接粘贴的完整分段块，从 `[SHOT_START]` 到 `[SHOT_END]`。外层标题与元数据值保留中文，`===H3_PROMPT===` 里的生成描述默认用英文。用户要求中文正文或中英对照时依要求交付。字段、标记、台词、画内文字和实际素材槽名按原文保留。纯文生用三字段，三组 `slots` 留空；带参考用六字段并填实际槽位。用户明确需要时间表或 [DirectorDesk 预演清单](../../directordesk-h3-previs/references/h3-handoff.md#给写剧本的对话)时再附。英文封装见下文参考示例。指定中文正文时可参考[最后一块饼干](examples/biscuit-1160.txt)。

1160 是外层封装与调度，不绑定固定采样步数。旧的 **Ref2VA INT8 + Ref2V Turbo v0.1 四步**是可选预设；实际走 **Pika H3 Flex Ref2VA** 时，按已接入的适配器及其六步 LCM 调度核对，不照搬旧四步、也不叠第二个加速 LoRA。以工作流及日志确认实际模型、LoRA、时长、采样和素材，不从 INT8 精度或提示词推断步数。两类预设使用同一套外层标记与实际模式对应的 H3 正文字段。身份参考按实际 Ref2VA 槽绑定；需要原生首帧或首尾帧精确接线时，选相应原生节点和模型路径。 [ComfyUI 原生 R2V 与 Turbo](https://docs.comfy.org/tutorials/video/minimax/minimax-h3-native) · [ComfyUI Pika H3 Flex](https://docs.comfy.org/tutorials/video/pika/pika-h3-flex)

- 原生节点粘贴模型正文。下面的 `[SHOT_START]`、`[SHOT_END]`、`===H3_PROMPT===` 与调度行是 1160 管理器读的外层。用户贴出的片段末尾有结束标记；整理成完整分段时补齐开头，使用真实换行。
- 1160 穿透模式成功提取 `===H3_PROMPT===` 时，用提取出的正文生成。外层的标题、动作描述和画面说明用于标记分镜，逐秒设计里的关键动作、等待、连续状态和接触条件须落实到模型正文。
- 穿透模式的单段正文可直接贴入中央提示词框。需要明确调度时，用下面的完整块。每个外层块是独立生成的一个视频段，正文内的 `[Shot N]` 是这段视频内部的镜头。当前本机管理器的「每段视频时长」支持 4–15 秒、整秒步进。多段先确认运行时如何分配各段时长，排期与文字标题以真实节点设置为准。对白装不下时先试读再按可用时长安排分段。参考视频的有效输入时长另见 [DirectorDesk 参考时长](../../directordesk-h3-previs/references/h3-handoff.md#有效参考时长)。
- 图片、视频、音频分别放在相应槽位。图片槽位的实际绑定顺序决定 `<Picture 1>` 等编号。每段重算，早一个素材绑定失败会改变后续顺序；通过日志和实际素材核对。无参考时留空槽位并去掉虚构的 `<Picture N>` 等引用。带参考视频或音频的模板要核对该管理器的音轨配对；原生节点的音轨接线按其独立输入。
- 使用本机 1160 的「参考元素切换」时，素材管理的名称写实际人物、道具和场景名称。正文的主体定义保留这些名称及 `<Subject N>`、`<Picture N>`，首次入镜或重入画时沿用完整名称。显示引用按名称转为缩略图，编辑器序列化时保留名称。优先用完整分段和实际槽位固定引用顺序。当前本机穿透模式在未获得参考图时，可按启用素材名称在正文中首次出现的顺序补绑定。采用这条路径时核对名称唯一、文件已启用以及正文的编号与顺序一致。运行时用节点日志核对实际加载的图片数量。
- 下例假设已有角色A的兔子参考图和道具A的胡萝卜参考图。对首次只想测原来纯文字版本的人，可沿用原来的无图输入和中文正文，仅把待测背景动作加到原有镜头中。

### 可粘贴的六字段样例与调度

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
