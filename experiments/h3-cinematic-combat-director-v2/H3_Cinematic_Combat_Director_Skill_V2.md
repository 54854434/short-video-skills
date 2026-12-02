# H3 电影级 AI 打斗导演 Skill — V2

**版本：** 2.0  
**用途：** H3 多段连续打斗、角色连续性、镜头调度、动作编排与 HunyuanVideo-Foley 音频提示词  
**基准项目：** 7 段 × 10 秒；Warrior / Observer；哥特风暴战场；写实 3DCG；双轨音频

---

## 0. V2 的目标与边界

V2 不推翻原有七段故事、人物造型、场景气质和招式库。它把四份原始资料整理成可执行的四层工作流：

1. **Global Style Lock：** 全片固定的画风、材质、角色身份、场景锚点和摄影基调。
2. **Continuity State：** 每段开头和结尾的站位、朝向、武器数量、左右手、姿势、动量、损伤和环境状态。
3. **Shot Direction：** 每镜具体动作、攻防、镜头、焦段、构图、特效和时间码。
4. **Audio & Post：** 对白、Foley、静默窗口、音乐策略和接缝处理。

**核心优先级：** 角色/武器连续性 ＞ 动作因果与空间逻辑 ＞ 镜头叙事 ＞ 特效美学修饰。

V2 是提示词与制作流程规范，不保证任何单一模型必然遵循全部指令。实际输出仍需通过生成结果检查、剪辑和必要的局部重生成验证。

### 提示词作者权与技术验收边界

本项目所有创意提示词正文由用户本人撰写并决定，包括全局风格、角色/主体定义、summary、镜头动作、摄影、对白、Foley、声景和负向约束。助手不得主动代写、续写、扩写、改写、翻译、压缩、重排或润色这些内容，也不得把本文件中的示例或实验分镜自动当成用户的正式提示词。

用户提供提示词后，默认只做技术验收：Ref2VA 六字段及顺序、官方标签/关系标记语法、引用标签闭合、素材数量和引用角色、说话者 ID、镜号与切点、时间码和实际帧率、段长、字段长度建议、声音字段归属，以及 1160 工作流中实际文本输入与拼接路径。报告应指出原文位置、实际值、规范依据和 PASS / WARN / BLOCK；不直接改原文。如发现建议修正，先单独列出原因，只有用户明确授权后才实施最小差异，并保留原文对照。

本节的结构骨架只说明技术字段位置，不构成替用户填充创意内容的授权。现有 V2 示例提示词和编译稿是实验档案，不是用户已批准的最终提示词，也不得自动送入生产工作流。


---

## 1. 四份原始资料的职责分工

| 原始资料 | V2 中的职责 | 不应承担的职责 |
|---|---|---|
| `common_prompt.txt` | 全片画风、角色身份、场景空间、材质与全局连续性 | 不决定每段角色是否出镜，不强制每段采用同一种持剑姿势 |
| `Field-TestedLessons.md` | H3 容器、段间接缝、镜头节奏、音频双轨、常见失败规避 | 不覆盖具体故事动作，也不把经验性建议包装成模型保证 |
| `CombatChoreographyLibrary.md` | 为每镜提供具体招式、攻防组合和动作词汇 | 不要求每镜塞入大量招式；不替代空间、手部和武器状态说明 |
| `主提示词.txt` | 七段故事、角色弧线、镜头执行稿和声音场景 | 不应重复定义与全局规则冲突的身份或摄影规则 |

### 规则优先级

发生冲突时按以下顺序裁决：

1. 本段明确的 `Continuity State`（本段开始时的真实状态）。
2. 本段 `Start state` 和镜头动作指令。
3. 全局 `common_prompt` 的身份、材质和空间锚点。
4. 动作库中的招式参考。
5. 可选的风格修饰词。

局部指令可以改变角色姿势、位置、出镜与否，但必须写出变化过程；不能无解释地改变角色身份、装备数量、场景地标或运动方向。

---

## 2. 必须解决的原始冲突

| 冲突 | V2 统一规则 |
|---|---|
| 全局提示词写 Observer 常驻高塔，但第一段要求不出现 Observer | 全局只锁定 Observer 身份与造型；每段另设 `VISIBILITY GATE`，明确 `OFF-SCREEN / BACK VIEW / PARTIAL PROFILE / THREE-QUARTER REVEAL`。OFF-SCREEN 时禁止以倒影、剪影或背景模糊形式意外出现 |
| 规则禁止 360° 狂转，但动作库和主提示词有 360° 旋斩 | 禁止的是无动机、不可读的摄影机乱转；角色 360° 攻击可以保留，但必须写明支点脚、旋转轴、武器轨迹、落脚位置和攻击后的平衡恢复 |
| `18fps` 与 3x 高速描述混在一起 | `3x` 表示动作/播放速度意图；`18fps-style staccato cadence` 表示抽击观感，不等于实际摄影机采集帧率。实际时间码必须按项目输出帧率换算 |
| 14–20mm、ALEXA 65、变形镜头被写成一套必然可用的实体器材 | V2 将焦段视为**视觉等效焦段/镜头语法**。若需要真实摄影器材清单，再单独核对摄影机画幅、镜头覆盖、卡口和变形倍率；不要把风格描述误写成已验证的器材组合 |
| 10 秒段落中 3 个镜头都要求每镜 3.5–5.5 秒 | 数学上 3 × 3.5 秒已超过 10 秒。10 秒段落默认采用 **2 镜或一镜到底**；只有明确允许短插镜时才使用 3 镜，并标注例外 |
| 单手剑、双手重刃、剑柄攻击和空手施法的手部状态不清 | 每个动作阶段写明左手、右手、握柄位置、空手用途、武器数量；发生换手必须写出完整交接过程 |
| `<Picture 1>` 既像角色参考图又像首帧 | 改用语义名称：`Warrior_Design_Ref`、`Observer_Design_Ref`、`Opening_Keyframe`、`Previous_Segment_Context`。角色设计图只锁外貌/装备，不自动成为中段姿势或首帧 |
| 可见性、参考用途和连续性被写成额外顶层字段 | Ref2VA 正文保持官方六字段；可见性写进 `detailed_description`，参考来源写进 `subject_definitions` 与 `retention_analysis`，前后状态写进 `detailed_description`，不得新增 `visibility_gate`、`reference_usage`、`continuity_state` 等模型字段 |
| 对白和 Foley 可能混入同一声音描述 | 对白和与动作同步的 Foley 只写在对应 `[Shot]` 正文；`overall_soundscape` 只保留跨镜持续的环境底声；`non_diegetic_music: N/A` 保持不变 |

---

## 3. 全局公共提示词 V2（导演设计稿，送模前需核对接线）

以下英文块是全片导演层的统一约束，用于替换原 `common_prompt.txt` 的设计内容。它不是 MiniMax 官方独立模型字段。只有在本机 1160 工作流确实存在并已验证的 common-prompt 注入路径时，才可作为独立输入；否则须把必要约束合并进每段 `detailed_description`，不得假设单独文件会被模型读取。角色出镜与姿势由每段 `detailed_description` 中的可见性和连续性说明控制。

```text
GLOBAL VISUAL STYLE LOCK:
Premium photorealistic live-action 3DCG dark-fantasy cinema, with the humid material richness, grounded character rendering, and dramatic steel-and-crystal lighting of high-end fantasy game cinematics. Large-format anamorphic visual language, subtle 35mm film-grain texture, restrained 1/4 Black Pro-Mist-style highlight halation. Treat focal lengths as visual-equivalent lens language unless a physically verified camera-and-lens package is separately specified.

IMAGE AND MATERIAL FIDELITY:
Human skin has fine pores, delicate subsurface scattering, natural damp rain sheen, and restrained specular response. Tarnished silver armor and dark iron show brushed metal grain, machined chamfers, fine micro-scratches, oil patina, and wet specular roll-off. White silk remains fabric with visible weight, folds, translucency, and wind response. Blue runes, crystal edges, lightning, and sparks bloom softly without erasing their underlying shape. No plastic skin, flat metallic surfaces, 2D anime speed lines, painted white air ribbons, or flat particle overlays.

CAMERA MOTION LOCK:
No locked-off tripod shots. Every shot, including close-ups and dialogue, has continuous motivated physical camera motion with restrained organic inertia: low-mode Steadicam, dolly/slider, Technocrane/jib, weighted handheld, or FPV cinema drone. Choose one primary camera platform per uninterrupted shot. Do not combine incompatible camera rigs inside one continuous take unless a visible transition is specified. No uncontrolled camera spin, impossible body-penetrating camera paths, blade-edge POV, or unmotivated extreme focal-length snap-zooms.

ATMOSPHERE AND ENVIRONMENT:
Dense steel-blue volumetric storm fog and low ground mist fill the battlefield; wind-driven rain beads on wet basalt, armor, and stone. Fog must react to physical events: draw inward during charge, part along a high-speed path, compress into a pressure ring, or roll outward after impact. Preserve the same wet fractured basalt ridge, ruined gothic spires, burning gothic-industrial skyline, and hovering dreadnought airships unless a segment explicitly changes them.

CHARACTER IDENTITY LOCK — WARRIOR:
The same young male knight with damp silver-blue spiky hair, restrained cold expression, dark wet leather tunic, weathered tarnished-silver filigree armor, asymmetric left pauldron, and tattered desaturated burgundy coat. His face, hair silhouette, armor design, coat color, body proportions, and pauldron placement remain consistent. He remains completely silent unless a segment explicitly overrides this rule.

WARRIOR WEAPON LOCK:
Exactly ONE colossal dark-iron blue-runic magitek greatsword. Default single-hand configuration: left hand controls the single hilt; bare right hand remains visibly free for blue-gold rune channeling, balance, or defense. Two-hand configuration: both hands grip the SAME single long hilt. Any transition between configurations must be shown explicitly. Never create a second greatsword, duplicate blade, floating hilt, or detached weapon component.

CHARACTER IDENTITY LOCK — OBSERVER:
The same aloof, commanding woman with silver-white twin-tails, dark-iron hair ornaments, porcelain-matte 3DCG facial rendering, high-slit white silk gown, trailing sheer drapes, and dark spiked left-shoulder armor. Her identity, face, hair, outfit, armor, and proportions remain consistent. She never breaks the fourth wall and never stares directly into the camera lens.

OBSERVER WEAPON LOCK:
Exactly TWO distinct weapons: one colossal dark-iron blue-crystal greatsword resting across her RIGHT shoulder, and one glowing blue-crystal one-handed sword held in her LEFT hand. Preserve these two weapons and their hand/shoulder positions. Do not create a third blade or duplicate either weapon.

VISIBILITY GATE:
Global character identity does not mean the character must be visible in every segment. Each segment explicitly declares whether the Warrior and Observer are OFF-SCREEN, BACK VIEW, PARTIAL PROFILE, or THREE-QUARTER REVEAL. If a character is declared OFF-SCREEN, do not show that character as a reflection, silhouette, background figure, shadow, or accidental foreground fragment.

SCENE AXIS AND SPATIAL ANCHORS:
The battlefield is the fog-choked wet basalt ridge below. The high ruined gothic spire ledge is upper-left. The burning gothic metropolis and hovering dreadnought airships sit upper-right through storm fog. Default combat axis: Warrior screen-left facing screen-right; obsidian-horned beasts screen-right facing screen-left. Preserve this 180-degree axis unless a continuous camera move or neutral transition explicitly crosses it.

PHYSICAL CONTINUITY:
All armor plates, straps, hinges, bolts, hair ornaments, and mechanical parts remain attached to their correct bodies and joints. No floating, detached, mirrored, duplicated, or misaligned parts. Characters and weapons remain solid, with readable contact, weight, inertia, and follow-through. No static pose jumps. Maintain continuous motion between action states.

VFX DEPTH:
Use three readable depth layers: foreground droplets, embers, gravel, and defocused debris; midground contact flash, weapon contact, pressure ring, or lightning strike; background fog wall, smoke plume, spire silhouettes, and secondary environmental destruction. Keep one dominant VFX event per shot and no more than one or two supporting effects. All particles have solid volume, shape, and directional motion.

NEGATIVE CONSTRAINTS:
No extra weapons, duplicate limbs, fused hands, detached armor, floating joints, mirrored character design, static pose jumps, accidental face reveal, direct-to-camera gaze, 2D speed lines, white ribbon trails, full-frame whiteout, random camera spin, impossible camera penetration, unmotivated slow motion, or unintended background music.
```

---

## 4. Continuity State：每段必须维护的状态账本

每段生成前，先从上一段结尾更新以下账本。不要只写 `same character / same scene`。

```text
CONTINUITY STATE:
Warrior:
- Visibility: ON-SCREEN / OFF-SCREEN
- Position and facing: screen position + facing direction
- Body state: standing / crouched / airborne / sliding / braced / recovering
- Left hand: exact grip and contact point
- Right hand: exact grip / free hand / rune channel / support
- Weapon: one greatsword; blade direction and current location
- Momentum: travel vector, speed state, and whether momentum is rising/falling/stopping
- Damage: armor, clothing, skin, and body damage that persists

Observer:
- Visibility: OFF-SCREEN / BACK VIEW / PARTIAL PROFILE / THREE-QUARTER REVEAL
- Position and facing: high spire ledge or other explicit location
- Right shoulder: greatsword resting position
- Left hand: one-handed blue-crystal sword position
- Expression and dialogue state: hidden / neutral / appraisal / final reveal

Enemies:
- Remaining count and screen side
- Which enemies are standing, wounded, displaced, defeated, or destroyed
- Their facing direction and distance from Warrior

Environment:
- Ground condition: intact / cracked / cratered / vitrified
- Persistent damage: broken columns, snapped chains, trenches, craters, debris
- Fog state: dense / parted / pulled inward / cleared
- Light direction and dominant color
- Background landmarks and airship/spire positions

Camera handoff:
- Current camera platform and height
- Current movement vector and direction
- Current focal-length language and focus target
- Intended next shot: continuous move / motivated hard cut / foreground wipe
```

**状态账本原则：** 只更新发生变化的字段；已经发生的损伤和环境破坏不得在下一段自动复原。若剧情要求复原，必须写出原因或时间跳跃。

---

## 5. H3 段落容器与时间码规范

### 5.1 段长

- 原工作流默认使用 `& 8 &` 或 `& 10 &`。
- 本项目七段均采用导演稿分段标记 `& 10 &`，每段新增表演时长为 10 秒；此标记不是 H3 官方字段。
- 第一段没有前段上下文缓冲，动作区间为 `00:00.000–00:10.000`。
- 第二段起沿用原工作流记录的 22 帧上下文缓冲与 12 帧尾部延续；尚未以本轮实际 1160 运行日志复核。原文件的 `00:00.917` 以 24fps 为基准：22 帧 ÷ 24 = 0.9167 秒；12 帧 ÷ 24 = 0.5 秒。
- 按原稿时间码推定 24fps 解码时间线，后续段总长度为 11.4167 秒：0.9167 秒上下文 + 10 秒新增表演 + 0.5 秒尾部延续。若项目输出帧率不是 24fps，必须重新计算，不可照抄小数。

### 5.2 上下文帧

第二段起的前 22 帧只负责承接上一段：
- 保留上一段最后的运动方向、人物位置、镜头惯性、雾流和粒子状态。
- 不新增姿势、不重复上一段冲击、不重复对白、不插入新的决定性事件。
- 22 帧结束后，按需要选择连续运镜或有动机的硬切；禁止出现“既没接续也没切干净”的半卡顿。

最后 12 帧只延续出口速度和环境声，不增加新对白或决定性动作。

### 5.3 镜头数量与时长

- 10 秒段落默认 **2 个完整镜头**，每镜约 4.5–5.5 秒；或使用有明确动作路径的一镜到底 Oner。
- 8 秒段落默认 2 镜，每镜约 3.5–4.5 秒；或一镜到底。
- 一个 `[Shot]` 区块代表一个连续摄影机镜头：镜头内不得暗藏硬切、换摄影机平台或不可能的焦段跳变。确需切镜就另起 `[Shot]`，并计入镜头数量与时长。
- 三镜结构只能作为例外：必须明确哪一个是短插镜，并承认其不满足“每镜 3.5–5.5 秒”的常规规则。
- 禁止为了展示更多招式而把一段塞成 4–5 个短碎切。

### 5.4 帧率与速度语言

- 时间码使用项目真实时间线帧率。
- `3x` 是动作/播放速度意图，不等于摄影机拍摄帧率。
- `18fps-style staccato cadence` 仅描述跳格抽击观感；不要把它误写成 ALEXA 或 H3 实际采集帧率。
- 只有在明确的高光点使用慢动作；常规战斗保持 native speed 或项目设定的 3x 速度。

---

## 6. 动作编排：从招式库到可生成的动作闭环

### 6.1 每镜 1–2 个动作闭环

每个动作闭环必须写清：

1. **预备：** 支点脚、重心、屈膝/转胯、握柄、攻击距离。
2. **发力：** 具体招式、攻击高度、进攻矢量和武器轨迹。
3. **防守/卸力：** 对手如何格挡、闪避、受力或失去平衡。
4. **命中反馈：** 2 帧 hit-stop（如适用）、材质破坏、身体形变、滑退或倒地。
5. **恢复/交接：** 攻击者如何回到下一动作状态，镜头如何交给下一拍。

### 6.2 招式选择规则

- 每镜从 `CombatChoreographyLibrary.md` 抽取 1–2 个具体招式，不使用 `fights fiercely`、`exchanges rapid blows`、`slashes wildly` 等抽象概述。
- 同一段内轮换距离：远距突进 → 中距交锋 → 贴身缠斗 → 倒地/掩体借物；不要求每段全部覆盖，但不能长期停留在同一距离。
- 攻击高度轮换：上段（头/颈/肩）、中段（肋/腹/腕）、下段（膝/胫/踝）交替；避免连续两拍重复同一高度或同一招式。
- 每次攻击必须有明确目标、路径和结果；不写“连续打了很多下”而不说明发生了什么。
- 动作库是选择菜单，不是堆砌清单；动作数量越多，越容易造成肢体、武器和镜头逻辑崩坏。

### 6.3 武器状态铁律

**单手武器：**
- 写明哪只手持武器。
- 空手必须有明确用途：剑诀、护肋、格挡、支撑、符文施法或平衡。
- 不允许空手在同一时间既持有另一件武器又施法。

**双手重刃/长杆：**
- 写明双手共握同一根长柄，手距和握持位置保持一致。
- 若要进行剑柄/配重球攻击，说明武器如何转向、哪只手保持控制，以及剑刃指向何处。
- 若从双手握持切换为单手或空手施法，必须写出先释放哪只手、另一只手如何保持武器控制、动作完成后是否重新握回。
- 跨镜的换手必须在前镜落幅或后镜起幅明确呈现：原控制手持续持稳，空出的手完成动作后再回到同一剑柄；不能只在下一镜宣布“现在双手握持”。

**本项目固定配置：**
- Warrior：一把巨型蓝符文大剑。默认左手持剑、右手空手施法；需要双手重斩时，明确写成双手握同一剑柄。
- Observer：右肩扛一把巨型蓝晶大剑，左手持一把单手蓝晶剑。始终只有这两把武器。

### 6.4 物理与动量

- 蓄力必须出现支点、重心下沉、地面受压、雾/碎石吸入等前兆；释放必须有明确方向和加速度。
- 腾空变向必须有支点：蹬地、蹬墙、踩敌肩背或其他可见接触面。
- 重质量着陆必须出现反作用力：屈膝承重、脚底滑移、岩面破裂、碎石外抛或身体短暂失衡。
- 受击位移必须与冲击方向一致；不要让角色在受击后无原因地瞬间站稳或反向移动。
- 数字化尺度（12 米、30 米、100 米等）只作为有意的视觉尺度锚点；避免堆叠无法在画面中辨认的巨大数字。幻想物理可以夸张，但内部因果必须一致。

---

## 7. 摄影、构图与焦点调度

### 7.1 首镜构图

第一镜必须从张力构图开始，优先选择：
- 极端前景遮挡，约占画面 35%–55%；
- 贴地超低仰角；
- 偏心压边和负空间；
- 俯拍或斜角构图。

避免平视、居中、全身拍齐、舞台站桩式开场。

### 7.2 每镜一个主运镜

从以下平台选一个主运镜：
- FPV cinema drone：贴地穿雾、快速追踪、垂直攀升、空中环绕。
- Low-mode Steadicam：脚步跟随、贴身跟拍、平滑绕身、背影揭示。
- Weighted handheld：近身冲击、落地震动、受击后的惯性回弹。
- Dolly/slider：微推、横移、精准眼神或接触特写。
- Technocrane/jib：从低位升至高位、揭示空间关系、终局拉远。

每镜明确：起始高度、主体方位、运动方向、运动速度变化和结束位置。不要在同一个无剪辑镜头里同时要求 FPV 无人机、手持摄影和摇臂三种物理平台。

### 7.3 焦段与对焦

- 焦段是视觉语法：超广角强调近大远小和速度；中焦强调空间关系；长焦强调压缩、眼神和浅景深。
- 同一镜头尽量只保留一个主焦段；如需切换焦段，写明硬切或明确的光学变焦动作。
- Rack focus 必须写清焦点起点与终点：例如“前景模糊的蓝晶剑刃 → Observer 半侧颜眼睛”或“前景丝绸 → 远景战场”。
- 光学虚焦只用于快速推拉、主体进入焦平面或冲击后的短暂焦点搜寻；随后必须明确恢复 tack-sharp。
- 禁止无动机的 `135mm → 14mm` 急拉式焦段跳变。

### 7.4 360° 动作与轴线

- 摄影机不做无目的 360° 狂转。
- 角色可以做 360° 旋斩，但必须写明支点脚、旋转方向、刀刃圆弧、敌人相对位置和落脚结果。
- 对打双方默认 Warrior 在左、敌人在右。越轴必须通过连续绕轴运镜或中性正背/顶拍过渡，不可无说明硬切。

---

## 8. VFX 与冲击帧规范

### 8.1 三层纵深

- **前景：** 雨滴、失焦碎石、火星、晶粒、丝绸边缘擦镜。
- **中景：** 武器接触、雷电命中、冲击环、身体/装甲破坏。
- **背景：** 浓雾墙、烟柱、哥特尖塔、飞空舰和二次环境破坏。

每镜一个主特效事件，最多配一至两个辅助事件。不要让雷电、火焰、雾墙、晶粒、冲击波和爆炸同时抢夺视觉中心。

### 8.2 五类元素

- 风：高速侧向风压、衣摆和雨线偏转、雾墙被压力环切开。
- 火：橙金火焰、实体余烬、热扰动；火焰接触湿石时形成白汽。
- 雷：可见压力环、重低频雷鸣、松散碎石同步震动。
- 电：蓝白电弧沿金属边缘和湿表面爬行，不生成额外金属刀刃。
- 水：水片、雾帘和高速水滴；水滴方向必须与冲击方向一致。

### 8.3 冲击帧分类

- **Hit-stop：** 重击使用 2 帧清晰阻力，随后恢复完整运动；不是整帧白闪。
- **Impact Frame：** 只在招牌重击使用短暂高反差剪影和接触闪光；主体轮廓仍可辨认。
- **Detonation Frame：** 用于终结技，表现从核心向外扩散的爆压、碎石和烟尘；避免把整帧处理成无细节白屏。
- **反相/黑冰蓝冲击帧：** 仅作为全片 1 次左右的特殊视觉签名，不与每次普通命中混用。

### 8.4 慢动作与跳格

- 全片只在 2–3 个关键构图点使用慢动作/跳格组合。
- 建议组合：0.4–1.0 秒慢动作 → 9–10 帧 step-frame（24fps 下为 0.375–0.417 秒）→ 瞬间恢复 native speed / 3x。若输出帧率不同，按整数帧重新计算。
- 常规群战不反复快慢快；否则削弱速度感和重量感。

---

## 9. 双轨音频规范

### 9.1 轨道职责

**对白轨：**
- 台词只写在对应 `[Shot]` 正文。
- 明确语言、说话者、起止时间、语气和口型要求。
- 台词前后各留至少 0.3 秒静默缓冲。
- 对白期间禁止近景爆炸、火花嘶声或高密度武器音效覆盖。
- Warrior 默认全片静默；Observer 只在指定镜头说日语。

**环境底声与同步 Foley：**
- `overall_soundscape` 只总结跨镜持续的环境底声，如风、雨、远雷、空间底噪与持续回响。
- 脚步、金属摩擦、武器接触、碎石、爆压等与具体动作同步的声音，写在对应 `[Shot]` 的 `detailed_description`。
- 禁止在 `overall_soundscape` 写入 speech、voice、shout、yell、grunt、groan 等人声；角色对白只在实际发声镜头出现。

**音乐：**
- `non_diegetic_music: N/A`。

### 9.2 Foley 负向提示词

在当前项目 Foley 轨道的负向提示词中保留：

```text
human voice, speech, talking, dialogue, shouting, yelling, screaming, grunting, groaning, vocal, singing, music, background music, clipping, distortion, noise
```

### 9.3 声音质感

避免只用“刺耳、尖锐、震耳欲聋”等抽象形容词。优先描述声音来源、材质、距离、持续时间和低频质感，例如：
- deep resonant metallic impact
- solid low-end pressure wave
- warm pressurized steam hiss
- heavy iron scraping across stone
- wet gravel scattering across basalt

### 9.4 工作流限定

原文件记录的 48kHz Foley 与 H3 原声对白分工属于本项目工作流设定。不要把它描述成所有 H3 或 Foley 模型都天然提供的独立多轨能力。若当前界面使用 `#27` 作为运动速度滑块，含对白镜头按原工作流将其归零；该编号属于界面操作项，不写进通用提示词正文。

---

## 10. 七段主项目：连续性与镜头时间码 V2

以下只调整镜头分配，不改变原故事的主要事件顺序。

| 段落 | 故事功能 | 镜头 1 | 镜头 2 | 连续性重点 |
|---|---|---:|---:|---|
| 1 | 战场压迫、蓄力、音爆突进 | 4.500s | 5.500s | Observer 明确 OFF-SCREEN；先建立敌群、雾流和 Warrior 蓄力，再完成弹射 |
| 2 | 3x 高速斩杀、眼神特写、踢碎石柱 | 5.417s | 4.583s | 右手从符文手势重新握回同一剑柄；原始三头怪兽均失去战斗能力；四头新援军在段尾入场 |
| 3 | 空中跃起、等离子投射、360° 旋斩；Observer 背影首次登场 | 4.500s | 5.500s | Warrior 右手投枪后重新握回同一剑柄；四头新援军受创但存活；Observer 只允许背影 |
| 4 | 三段闪电突进、剑柄重击、五道天雷；Observer 半侧颜 | 5.208s | 4.792s | 从双手握柄明确切换为左手控剑、右手施法；四头敌人均存活但分散；Observer 只露半侧颜 |
| 5 | 十二米垂直跃升、慢动作满弓、跳格蓄能、陨星贯地 | 4.917s | 5.083s | 右手从天雷手势重新握回同一大剑；四头敌人状态延续；空中姿态、下坠方向和落点一致 |
| 6 | 三十米等离子柱、百米碎石浪、月光深坑和拔剑 | 4.500s | 5.500s | 终结爆发后四头新援军全部被消灭；巨剑从岩层拔出并扛回肩上 |
| 7 | Observer 三分之四揭面、日语挑战、远景收束 | 5.500s | 4.500s | Observer 仍不直视镜头；焦点由前景蓝晶剑刃拉至远处 Warrior |

**时间码调整说明：** 上表按 24fps 整数帧重新排期，显示值四舍五入到毫秒。段 2–7 解码时间线为 22 帧前导上下文（0.917s）+ 240 帧新增表演（10.000s）+ 12 帧尾部延续（0.500s），总计 274 帧（11.417s）。各段实际切点分别为：段 1 4.500s（108f）；段 2 6.333s（152f）；段 3 5.417s（130f）；段 4 6.125s（147f）；段 5 5.833s（140f）；段 6 5.417s（130f）；段 7 6.417s（154f）。所有内部动作/对白时间也按帧边界取整；例如 0.3s 冲击帧用 7 帧（0.292s），不再写成非整数帧时长。切点改变时，必须同步重排该镜动作与对白，不能只改标题时间。

### 七段可见性门控

1. Segment 1：Observer `OFF-SCREEN`。
2. Segment 2：Observer `OFF-SCREEN`。
3. Segment 3：Observer `BACK VIEW ONLY`。
4. Segment 4：Observer `PARTIAL SIDE PROFILE ONLY`。
5. Segment 5：Observer `OFF-SCREEN`，除非故事明确需要她出镜。
6. Segment 6：Observer `OFF-SCREEN`，爆发与战后余波归 Warrior。
7. Segment 7：Observer `THREE-QUARTER REVEAL`，不直视镜头。

---

### Ref2VA 编译细则（按官方指南）

- `subject_definitions` 中的 `<Subject N>` 是可复用的被引用内容；身份图只作为来源时，在 Subject 定义中引用 `<Picture N>`，不要额外创建独立 Picture 条目。
- `summary` 必须使用已定义的 Subject 标签概括主要引用主体；`detailed_description` 在主体首次清晰出现的镜头引用同一标签，后续镜头继续沿用，不另起新身份。
- `retention_analysis` 仅写已定义标签的结构化保留行，标记值后用 ` - ` 接说明；不要写成 `fully_preserved.`，也不要把导演意图段落混入此字段。
- `overall_soundscape` 只总结跨镜持续的环境底声。具体同步的脚步、武器、碰撞、材质、冲击与物件声写在对应镜头的 `detailed_description`；对白也只在实际发声镜头出现。
- 格式检查器只验证声明的结构，不会推断真实素材绑定、角色语义或声音同步。实际 Picture/Video/Audio 数量必须来自当前段真实启用的输入。

## 11. Ref2VA 结构验收骨架（创意正文由用户撰写）

下面仅提供 Ref2VA 六字段的技术结构骨架。所有方括号占位内容均由用户自行撰写；助手只检查字段结构、标签和引用关系，不代填、改写或压缩创意正文。`visibility_gate`、`reference_usage`、`continuity_state` 只作为导演设计概念，不得作为额外顶层字段输出；分别并入 `detailed_description`、`subject_definitions` / `retention_analysis`。本项目 `& 10 &`、带起止时间的 `[Shot N: ...]` 是导演/1160 工作流记录，不是 MiniMax 官方正文的镜号语法。最终送模前须按[H3 官方六字段与切点](../../.agents/skills/h3-visual-prompting/references/h3-formats.md#ref2va-六字段分别负责什么)编译成 `subject_definitions`、`summary`、`retention_analysis`、`detailed_description`、`overall_soundscape`、`non_diegetic_music` 六字段，并使用真实素材槽位；不要把本导演稿直接冒充已通过格式检查的模型正文。

```text
subject_definitions:
<Subject 1> Warrior: [identity reference source + visible traits + stable weapon identity]
<Subject 2> Observer: [only when actually referenced/visible; identity source + reveal visibility]
Enemies: [count + active/down/defeated state + screen side]
Environment: [fixed landmarks + persistent damage + lighting/fog state]

summary:
[reference generation] [One short paragraph stating the dramatic purpose and final visual result.]

retention_analysis:
<Subject 1> (appears in [Shot 1], [Shot 2]): fully_preserved - [Stable identity/weapon traits preserved; segment-specific action and pose may change.]
<Subject 2> (appears in [Shot 2]): fully_preserved - [Include only if Subject 2 is defined and actually referenced.]


detailed_description:
Segment visibility: [who is on-screen/off-screen and what reveal stage is allowed.]
Continuity: Previous ended with [exact state]. Pick up from [exact action]. Preserve [positions, facing, hands, weapon, damage, momentum, camera vector and landmarks].
[Global style opening if it is part of this model body; otherwise supply only through a verified project-specific common-prompt path.]
[Shot 1] [Opening composition and continuous action.]
[Shot 2] At 00:XX.XXX, [actual hard cut; one camera platform/lens per shot.]

overall_soundscape:
[Continuous ambience across the segment only; shot-synchronous Foley and dialogue stay in the corresponding detailed_description shot.]

non_diegetic_music:
N/A
```

导演时间表可在模型正文之外保留镜头起止时间、帧编号、动作阶段和交接状态。编译时只把真正的镜头切点写入 H3 正文；对白按 H3 官方说话人和 `<d>` 语法写入实际发声镜头，不能把中文导演稿里的时间区间原样当作官方切点格式。

## 12. 生成前 QA 检查表

每段生成前逐项检查；任意 P0 项失败，先修提示词，不直接生成。

### P0 — 必须通过

- [ ] 角色是否明确出镜/不出镜？Observer 是否符合本段揭面阶段？
- [ ] 敌人数量是否从上一段逐个继承？新增援军、失能、死亡和离场是否有可见原因？
- [ ] 每次换手是否明确写出原控制手、空手动作和重新握柄过程？
- [ ] 每个 `[Shot]` 是否只有一个连续摄影机平台和镜头？内部硬切是否另起镜号？
- [ ] 导演稿中的自定义备注是否已并入六字段，而非新增 H3 顶层字段？
- [ ] Warrior 与敌人的左右站位、朝向和 180° 轴线是否明确？
- [ ] 每把武器数量、左右手、握持位置和剑刃方向是否明确？
- [ ] 是否有动作从上一段自然接续，而不是突然回到中立姿势？
- [ ] 每次攻击是否有预备、发力、接触/防守、受击反馈和恢复？
- [ ] 受击方向、身体位移、落脚和环境破坏是否一致？
- [ ] 已发生的伤害、碎裂、坑洞、断链和雾状态是否延续？
- [ ] 对白是否只写在 Shot 正文，Foley 是否没有人声？
- [ ] 时间码是否与实际帧率一致，所有镜头时长是否加总为 10 秒？

### P1 — 强烈建议通过

- [ ] 首镜是否有前景遮挡、低角度、偏心或俯拍张力？
- [ ] 每镜是否只有一个主运镜平台？
- [ ] 焦段与焦点变化是否有明确动机？
- [ ] 是否从招式库选择了具体动作，而非抽象战斗词？
- [ ] 是否轮换攻击高度和交战距离？
- [ ] 是否控制每镜一个主 VFX 事件？
- [ ] 是否只在关键点使用慢动作/跳格？
- [ ] 是否避免全白闪、额外刀刃、2D 速度线和无目的镜头旋转？

### P2 — 成片检查

- [ ] 手部、剑柄、剑刃、护甲铰链是否稳定？
- [ ] 角色脸、发型、服装、护肩是否漂移？
- [ ] 镜头是否发生穿模、瞬移或焦点错误？
- [ ] 雾、雨、火星、碎石是否沿正确方向运动？
- [ ] Foley 是否与接触点同步，低频是否有重量而不过载？
- [ ] 对白是否清楚，前后静默窗口是否保留？

---

## 13. 建议的项目目录

```text
experiments/h3-cinematic-combat-director-v2/
├── README.md
├── H3_Cinematic_Combat_Director_Skill_V2.md
├── common_prompt_v2.txt
├── 主提示词_V2_修订稿.txt
└── V2_AUDIT.md
```

当前实验分支已包含七段、十四个导演镜头的内容级执行稿，并修订敌群状态、武器换手、单镜头摄影机连续性和 24fps 帧边界。它仍是导演/1160 工作流稿，不是七段已经编译并通过官方检查的 H3 模型正文；真实参考素材槽、common-prompt 注入方式和本机 1160 接线尚待确认。下一步应先选第一段编译为标准 Ref2VA 六字段并运行格式检查，再核对实际工作流，之后才考虑批量编译其余六段。

---

## 14. 来源与适用范围

本 V2 以本次对话提供的四份原始资料为依据：
- `common_prompt.txt`：全局视觉、角色和场景锚点。
- `Field-TestedLessons.md`：H3 段长、接缝、摄影、VFX、对白静默泡和 Foley 规范。
- `CombatChoreographyLibrary.md`：肉搏、冷兵器、枪炮和能量武装动作词库。
- `主提示词.txt`：七段、十四镜头的 Warrior / Observer 故事结构。

V2 中的“状态账本”“四层架构”“可见性门控”和 QA 优先级属于基于原资料所作的结构化重构；它们是导演工作流建议，不是原文件中已经验证的 H3 内置功能。 本项目的导演稿仍保留 `& 10 &` 段分隔和时间范围标注；这两者是本项目的导演/1160 记录约定，不是 MiniMax 官方 Ref2VA 字段。仓库的 H3 官方规范要求六字段顺序，实际切镜用 `[Shot N] At MM:SS.mmm`；本包不得在未按实际素材槽编译、运行 `check_h3_prompt.py` 并核对 1160 接线前宣称可直接送模。