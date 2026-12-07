# 参考素材与连续性

先锁定项目风格和一份主参考。批准一张角色正面图后，再用同一角色参考派生侧面、背面和面部图。派生图之间核对发际线、五官比例、服装剪裁、左右不对称特征和体态。三视图是制作素材，交给当前图像生成或编辑工作流；H3 在视频段里读对应的参考图。

## 多参考冲突与属性级优先权

为同一主体的身份、发型、体型、服装、配饰、动作、表演、构图、场景、光色及声音分别确定实际来源。主参考可以只对某项属性优先，不要求某张图在所有维度覆盖其他参考。用户明确指定的取舍优先；真实素材不足时按可见特征保守补足，影响锁定身份或关键结果的未知项不得说成原素材已确认。

| 示例素材（仅为假设，不是实际绑定） | 主职责 | 不随它继承 |
| --- | --- | --- |
| Picture 1 | 同一主体的脸、发型、体型 | 静态站姿、原场景 |
| Picture 2 | 用户要求更换的服装和鞋 | 图中模特身份、体型 |
| Picture 3 | 布景、空间地标与主光 | 布景图中无关人物 |
| Video 1 | 经用户指定的舞步、节奏或机位 | 原舞者身份和其他未要求属性 |
| Audio 1 | 明确指定的节拍或音色 | 其他未要求的声层 |

实际应用时记录属性、来源、保留/变化、使用镜头、冲突及解决依据；无需生成固定表格。不同素材提供同一属性且相容时可共同参考；不相容时选定该属性的主依据，必要时调整素材或声明不继承的内容，不让模型自行融合两张脸。用户已锁定服装时不能以动作参考的穿搭替换。新衣服的穿着、遮挡和运动适配按新主体重新设计，不盲目照搬原身体比例。

同一角色仍使用同一主体定义，逐份说明来源；保留分析针对已定义标签的实际职责。参考图仅作身份或衣装来源时不要强行单列 Picture 保留条目，分析用视频未绑定时不写 Video 标签。语义职责不能代替实际输入接线和硬帧约束。按[官方字段与真实编号](h3-formats.md)编译，核对每段的真实素材顺序。

## 当前状态覆盖与依赖更新

区分固定身份、项目默认造型、当前段/镜状态及用户明确的临时变更。角色词库、参考图和上一镜的状态只能补足尚未指定的属性，不能重新添加已被替换的服装、发色、鞋袜、道具或姿态。显式用户变更只在其要求的主体及时间范围内生效；若确有换装、脱鞋或道具状态变化，保留变化前后两套正确状态，而非全片机械替换。

同一角色的同一互斥属性在同一时段只能有一个有效值。按主体与时段处理冲突；区分多层衣服、左右不同鞋袜或有意混色等相容属性。场景默认值不能覆盖明确的个体状态。若身份图仍展示旧衣装或鞋袜，明确只继承实际需要的属性，将新外观写入相应定义、保留分析及生效镜头，核对实际帧锚点是否与新造型相容。未确认的新素材不虚构引用。

属性改变后检查依赖项：外观/材质 → 可见接触与遮挡 → 动作、摩擦及受力 → 环境反馈 → 同步拟音及参考原声。例如旧造型穿鞋，当前段明确赤脚，须去除当前段旧鞋的外观、鞋底接触及鞋跟拟音，按实际地面和步态重设声音；其他仍穿鞋的角色不受影响。若只用原视频动作而不继承音轨，不让旧原声意外成为目标。具体声学写法见[拟音与声学设计](../../video-scene-direction/references/foley-and-acoustic-design.md)。

内部可记录「属性/旧值/当前值/主体/生效时段/来源/受影响的镜头与声音」；不增加模型字段或强制输出表格。

## 设计意图与身份素材的分离

用户要求从无到有设计角色、改变指定造型或修复类型泛化时，先读[通用角色视觉设计](../../video-scene-direction/references/character-visual-design.md)，在内部建立身份命题、比例、轮廓、关键结构、材料和允许变化范围，再决定是否需要图像资产。机械、怪兽、动物或抽象角色按其实际体制选择视图、活动连接、感知器官与尺度参考，不强制人脸、人体三视图或同一版式。仅做文字视频时直接使用可见设计，不要求用户准备额外资产。

若用户已有角色图，先保护其实际可见身份和明确锁定项；只在获准范围内补未知侧背、改装或新设计。派生设定图应表现同一个形体，而非各视角独立重设计；已有用户指定的版式优先，下面默认版式仅在未指定且需要相应人形素材时使用。先区分身份、造型、表演、构图和风格用途，真正绑定后才在 H3 使用对应标签。不把白底静态设定或多视图变成剧情人物数量。

## 角色资产包

- 给人物一条可重复使用的固定描述，记录脸型、眉眼和五官比例、发际线及发型结构、肤色、体型比例与辨识标记。区分素材里可见的特征、用户明确的设定与新增设计。衣服、配饰及道具按服装版本记录，表情、走位和灯光按镜头变动。痣、疤痕、耳饰等以角色自身左右为准。
- 给每份素材一个主职责。单独标出身份、服装、发型、表情、构图、画风或版式参考。发现参考有冲突时先据用户最新要求确定主依据。背面不可见时标明补画假设，核对分缝、束发、领口和背部连接能与正侧面对应。
- 用单张角色图写视频时，从可辨认的身份、造型和比例提取锚点，逐镜另写实际景别、姿态和动作。只有真实接入构图或首帧条件时，才赋予参考图对应的职责。需要调整服装以减少遮挡时，先核对用户已锁定的造型；有明确调整空间时写清只改哪一处、哪些仍继承。原图裁掉的部分按可见比例自然补足，并注明影响结果的推断。
- 当前项目的默认角色参考为每人一张白底四格图，左侧三格是全身正面、严格侧面和背面，右侧是以脸部细节为主的放大人像。用户只要某个视图时按指定交付。对白多时可加同角度同光线的表情图。重复使用的服饰与手持道具可补结构、佩戴位置、手与道具接触图。用得上的动作、色彩、材质和剧情氛围可另出单图。
- 总览用疏朗网格，优先让全身结构与核心肖像清楚。文字密时可把无字资产版与后期排字分开。每张独立生成图的提示词都包含必要的固定身份、服装版本、角度和构图。制作总览和逐张生成图是两种可选交付，按本轮实际用途给提示词，用户要求生成时再创作图片。

### 完整角色资产总览

用户需要完整总览或后续跨集复用时，从下列模块挑选本项目实际需要的内容，并保持同一套人物固定设定和服装版本。参考图仅负责用户指定的身份、造型、画风或排版。身份资料、背景和故事信息从已提供资料或获准创作范围确定。

| 模块 | 需要交代和检查的内容 |
| --- | --- |
| 人物档案 | 名称、身份、年龄段、体型或身高、性格、角色定位及现阶段必要背景 |
| 全身视图 | 完整正面、严格侧面、背面。服装结构或常拍角度需要时另外加四分之三全身视图 |
| 核心肖像 | 头肩或胸像的五官、肤质、发际线和标记清晰，做身份图时优先扩大脸部 |
| 表情组 | 同角度、尺度和光位下做中性、微笑、生气、难过、惊讶、坚定等所需表情，面部基本结构始终一致 |
| 发型与五官细节 | 正侧面与后脑的分缝、发长、卷曲方向、束发结构和发饰位置。局部五官辨识点与全脸相符 |
| 服装结构 | 外套、内搭、鞋、剪裁、领口、袖口、腰部、扣件、接缝和背面连接能跨视图核对 |
| 配饰和随身道具 | 形状、比例、材质、佩戴位置、人物自身左右及携带方式 |
| 手部和持物 | 选符合角色身份的动作，标明接触点、握持关系、饰品和持物的手 |
| 全身动作 | 用该人物的生活、工作或剧情动作说明站姿、走路、转身及承重方式。换装单列版本 |
| 色彩与材质 | 颜色对应具体部位，示出关键材质的纹理和光泽。目测色值标为近似 |
| 故事氛围图 | 让人物在职业、住处或关键情绪场景中可被认出，沿用同一身份与该场的服装版本 |

总览可用横向网格，优先给全身视图和核心肖像留空间，再安排表情、服装、配饰、手势、动作、色卡和氛围图。参考中的姓名、职业和纸张色调按素材各自职责取用。图中文字需要精确时把无字生成底图与后期排字分开。

默认交付角色设计定位、参考职责、固定设定和可变化项、布局与可复制生图词。要拆图时给每张独立的完整提示，用户只要一个模块时直接处理该部分。生成后核对角度、对齐基线、左右不对称特征、服装配件与局部清晰度。发生身份或服装修改时同步受影响视图、表情、动作和剧情图，说明哪些已生成并验收。

## 人物白底三视图

三格版面左到右为正面、左侧 90 度、背面。侧别从角色本人定义，必要时单独加右侧。三格统一身高比例、头顶和脚底基线、服装、发型、鞋、光位和镜头尺度。保留手、脚、头顶和轮廓边缘。让拼版承担美术核对；实际生成视频时可裁出当前镜头最有用的单格。拼版作为分镜或构图参考时，按 H3 指南单列 `<Picture N>` 并指出哪一格生效。 [ComfyUI 参考拼版说明](https://docs.comfy.org/tutorials/video/minimax/minimax-h3-prompt-guide)

做四格身份图时，三格全身共用脚底基线。第四格优先用正面头肩近照，保留头顶、发际线和完整下颌，底边收到锁骨或上胸，脸从发际到下颌占该格约六至七成高度。验收时按整张图缩小后的实际观感，确认眉眼、发际线和脸部轮廓仍能区分。需要上身姿态时可留到腰部，并优先扩大人像一栏。核对侧格为严格侧面，背格朝远离摄影机，服装、配饰所在侧和身体比例能够互证。作为 1160 身份素材时为每个人分别绑定一张四格图，主体定义说明前三格供体型、服装与轮廓，右侧近照供面部识别。整张图描述的是同一人，镜头正文仍写该人物实际只在对应位置出现一次，按故事环境构图。

引用已有的不同排版时，按实际位置映射面部与全身，例如上方头肩特写与下方多视角视图各有明确职责时，应在 `subject_definitions` 拆分标注（如 `top portrait defines her makeup, hazel eyes, wispy bangs, and hairpins; bottom views define her outfit trim, gloves, and strictly bare legs and bare feet`），绝不在 `detailed_description` 或 `retention_analysis` 出现 `split`、`collage`、`turnaround`、`headless` 等词以免模型把多格拼版或无头视口带进正片。根据用户指定的主参考化解同一属性冲突。需要确定三维形体和材质方向时，参见[画面美术与角色渲染](../../video-scene-direction/references/look-design.md)。

```text
A production turnaround sheet of the same character in three full-body views, arranged left to right: front, true left profile at 90 degrees, and back. Match the attached character reference: {face and hair}; {body proportions}; {wardrobe and shoes}; {asymmetric detail and its side}.
Use a relaxed neutral standing pose and the same head and foot baselines in all three panels. Show complete hands, feet and hair silhouette. Orthographic-style presentation, consistent image scale, large neutral soft lighting, a clean pure white background, and wide separation between panels.
```

## 半身和面部细节

半身图提供比例、服装与上肢关系；面部图提供眉眼、鼻形、唇线、发际线、皮肤材质和细小标记。对白常用的正面或四分之三侧面优先。睫毛、配饰和识别点可见时，对照正侧面；红色偏光或夸张表情另作表演参考。

```text
Waist-up character reference of the exact person in the approved image, in a {front or three-quarter} view at eye level. Keep {hairline, head shape and features}, {body proportions}, and {garment landmarks}. Both shoulders and the waistline are in frame. Neutral posture and expression, lens at eye level, even soft light, pure white background, with clear hands when visible.
```

```text
Head-and-shoulders identity reference of the same character, {front or three-quarter} angle. Frame the full hairline, ears if normally visible, and chin. Preserve {eyes, nose, lips, jaw, skin texture and the exact side of distinctive marks}. Eyes relaxed and mouth naturally closed. Neutral white background, soft balanced light, clear focus across the face, natural texture.
```

原创场景和服化道共享世界观时，先按[场景概念设计与生产美术](../../video-scene-direction/references/production-design.md)确定用途、固定空间、材料和角色活动关系，再决定是否需要实际主参考。已有场景资产仅补获准的未知角度；没有参考图时直接完成纯文字方案。用户指定素材与服装版式保持，材质底色和光照状态分开。

## 场景和道具的参考包

| 素材 | 先规定什么 | 可复制的图像提示词 |
| --- | --- | --- |
| 场景主参考 | 时段、主光方向、入口、窗、家具及关键道具所在位置 | `An unoccupied establishing view of {location} from {camera position}. {door, window, table and other landmarks, with fixed spatial relationships}. {time of day and light source}. Show clear walking space and retain the approved color and material palette.` |
| 同场反角度 | 从主参考推导实际机位，区分画面左右和场景里的固定方位 | `A reverse angle of the same approved room from {opposite position}, looking toward {landmark}. Keep the existing floor plan, entrances, furniture, light source and prop positions. Reveal only the new viewpoint of that same space.` |
| 道具设计 | 统一尺寸、材质、色块、磨损点、握持处和运动零件 | `Isolated production reference of {prop} on a pure white background, front, side and three-quarter views at the same scale. Show {dimensions or scale cue}, {material}, {distinctive details}, and clearly separate the {moving part} from the fixed body.` |
| 道具状态图 | 开合、完整或损坏、指针初末位置及接触关系 | `Two clearly separated panels of the same {prop}: {starting state} and {ending state}. Preserve dimensions, material and fixed anchor points; show the exact change to {hinge, handle, surface or contents}.` |

每个镜头填写人物、服装、场景、道具版本，注明哪张图负责身份、哪张负责环境、哪张负责开场构图。白底身份图与实际故事环境是两种用途；镜头正文要明确实际背景。需要精确构图时，先准备合成后的场景关键帧。保持物件的绝对位置，让摄影机移动造成的画面左右变化能从同一平面布局推导。

## 为静帧选择模型和写法

从分镜需要的证据反推这张图的工作。确认是重新生成、从主参考扩展视图，还是修改已有画面的局部。优先使用用户指定或已验证的工具，核对实际入口能否接身份参考、局部编辑、遮罩、画幅和分辨率。工具已知可用且需要实图时，从满足关键条件的方案中选用。Hell Grind 的 Soul、Nano Banana 等路线来自其图像工作流，切换入口时按实际能力选。

| 图像任务 | 写入图像提示的内容 | 核对 |
| --- | --- | --- |
| 角色或设定图 | 同一人物、各视角职责、五官与服装中可核对的特点、各格比例和光位 | 脸、大轮廓、左右标记和剪裁能跨格对应，姿势或表情差异服务参考用途 |
| 场景或首帧 | 摄影机站在哪一侧、画中关键地标和入画人物、光从哪里照来、什么保持清楚 | 场景布局可支持目标走位，起幅该有的手、脸、道具和文字确实入画 |
| 道具或产品 | 比例参照、关节或开合部位、使用时的接触面、需要精确的原字及其载体 | 易错的尺寸、结构、正反面或标签独立核对。字样必须准确时考虑直接使用经核对的成图或后期贴字 |
| 局部改图 | 最小的实际改动、相关位置与结果，明确人脸、手势、布景、光位等受影响范围需要保住的内容 | 改动处正确，并逐项对照可能顺带改变的特征 |

默认用清楚的中文短句组织静帧提示。画幅和分辨率在有相应控件时设在界面或节点参数里。正文仍写明人物如何分布、手脚或字怎样保持入画。颜色按主体、环境和注意点分配给具体物件或材质，画风从表面纹理、主辅光和反差落地。用户要求贴参考的写实质感时，用实际光源与可见材质定位画风。文本长度由视图数量与必保细节决定。

## 从候选构图到可用参考

- 多机位图可比较同一布景的取景方案。故事节拍图可比较同一段的开场、动作和结果。先从中选出承担本次任务的单格，检查脸部、轴线、服装、持物与地标，再裁出或以主参考重制为独立关键帧。精确首尾帧优先提交各自的干净单图。整张拼版作为参考时按实际入口指明用到的具体面板。
- 局部编辑从已确认原图或最近通过验收的版本出发。写清改变的位置、改到什么状态，以及须核对的人脸、姿态、构图、光位和关键物件。改动失败时从已确认的底图恢复再试，避免串用已经漂移的派生图。批准新版本后更新引用与素材次序，留下可以回退的来源图。
