# H3 固定回归任务与验收 v1

仅在维护技能、用户要求测试、反复偏差或比较版本时读取。不进入每次普通创作上下文，不发送给视频模型。以下为原创合成测试任务，不是已生成的样片或性能报告。目的：先验证技能路由及最终文字，再以相同本机条件验证成片。不得把格式通过、人工读稿通过或案例清单存在等同于模型质量提升。

## 第一批优先回归任务

下列任务的输入固定。均默认同一 1160 实际支持的 T2VA 工作流、10 秒、9:16、无参考输入（除另标明），无画外配乐，除指定对白或音效外按自然现场声。10 秒是本测试的选择，不是 H3 通用上限；实际入口不支持该配置时先记录修改后的基线。未指定细节由导演合理补足，不增加剧情或角色。使用真实已绑定素材的测试单独记录。

| ID / 能力 | 固定用户输入 | 必须保留及检查证据 | 常见失败 |
| --- | --- | --- | --- |
| S01 站位与可达性 | 客厅，桌在沙发前。一位成年女性从门口沿桌右侧通路走到桌边，右手拿起桌上白杯，停住。固定机位一镜到底。 | 入口、桌、沙发相对关系可读；通路可走，手可达；杯子先在桌上、接触后在右手；无真实切镜 | 穿过桌子、瞬移、杯子换手、相机移动 |
| S02 同场切镜 | 客厅里成年 A 站茶几左端、B 站右端，两人面向彼此。B 将杯放桌上，A 看杯；切杯子接触近景，再回双人同框。三镜。 | 同一场景同一物件，前后实位、眼线、杯子与手状态连续；回广景能辨识原地标；只出现两次切镜 | 家具换位、左右无因反转、杯子重置或重复放下 |
| C01 跟拍 | 成年人沿走廊向窗边走，在窗前停下望向窗外；摄影机侧向跟拍，停步后减速收稳，一镜到底。 | 人、机位各自路径可达；移动相对速度、停点与注意力清楚；固定地标有合理相对运动 | 相机绕墙、无因加速或环绕、人物停而跟随失控 |
| C02 环绕与视差 | 成年人站在开阔摄影棚固定点，近处立柱、远处墙线可作参照；相机从正面偏左短弧移到正面偏右，全身，人物朝向固定。 | 人不代替相机旋转；近远地标关系随真实视点改变；头脚在画内 | 原地转人、纯变焦、场景换成另一个棚 |
| E01 视线接切 | 成年女性坐桌前读信，突然把目光转向桌边响铃的手机；第二镜拍到手机正在响，第三镜回她伸手停止铃声。 | 视线与铃声先建立目标；拍的是同一手机，手实际触达后停止铃声；座位与桌面连续 | 铃声先停、镜头换地点、手机瞬移、无因转场 |
| F01 赤脚拟音 | 成年女性赤脚在干燥木地板轻走，画面能看清三次落脚；不说话，安静室内，一镜到底。 | 裸足与木地板、真实承重、三次实际接触、柔和足音；无来源硬鞋跟声记语义失败 | 鞋底声、额外脚步、音效提前、错把音乐拍点当接触 |
| F02 道具拟音 | 成年人将陶瓷杯轻放木桌，松手后杯子不再移动；固定中近景，无对白。 | 杯底接触、后松手、短促材质相容声；稳定末态 | 杯子悬空响、金属铃声、多次碰击 |
| D01 表演对白 | 两位成年人同桌，A 说「我到了。」B 听完后抬眼，闭唇微笑，不发声；两镜。 | 原文一次、发声者正确、B 静默、听者反应跟随实际刺激、眼线一致 | 复读、B 开口、额外对白、换人换桌 |

S01/S02/C01/C02/E01 重点回归空间与摄影；F01/F02 回归上轮声学；D01 回归表演与官方对白。每次修改只跑受影响案例，再选至少一项未修改能力作为哨兵。保持用户锁定的事件、时长和镜数，不以弱化任务取得通过。复刻、参考身份图、K-pop 卡拍等需要真实资产的测试另登记，不能凭空标为已绑定。

## 第二批专项任务

沿用第一批的测试入口、时长及无参考输入条件，另记以下三个任务，不覆盖原 8 个案例。O01 完整文字候选见本页纵向成稿验收，M01 和 P01 正文见[单变量诊断与回归样例](#单变量诊断与回归样例)。均为纯文字候选，实际样片待验证。

| ID / 能力 | 固定用户输入 | 必须保留及检查证据 | 常见失败 |
| --- | --- | --- | --- |
| M01 动作收势 | 一位成年女性右手提着布袋，在开阔室内向椅子走两步并停在椅子旁，布袋轻轻摆动后静止。固定全身，一镜到底，无对白。 | 两次迈步与支撑、自然减速、人物最终站稳、袋仍由右手握持，余摆逐渐消失 | 滑行、突然冻结、袋脱手、机械循环 |
| O01 道具恒存 | 两位成年人站在桌边，A 右手拿着一个白色陶瓷杯，B 左手接杯，A 放手；随后切中景看 B 将同一只杯子放在桌上，两镜，无对白。 | 先接手后放手，物件数始终为一，杯口与轮廓合理，最终由桌面承托，接触声相容 | 杯子复制、融合、换手、悬空、重复交接 |
| P01 手持 POV | 伴侣站在商店陈列架前，成年女性将一个小纸袋递给拍摄者。拍摄者右手持手机后摄，左手入画接袋，画面轻微下倾拍到交接后回到她脸上。全程连续第一人称，不露脸，无对白。 | 拍摄者位置、左手来源和右手持机状态合理；纸袋交接、机位起落与表演相容；无第三人称切镜 | 多余手、机位飞离身体、手机出现在自身摄录画面、道具消失 |

M01 检查速度和余势，O01 检查实体及支撑，P01 检查摄录者与画内关系。A/B 保持同一原始事件和机位约束，只补本次研究的控制信息；每次同时回归一项既有案例。没有视频或声音证据时不评成片通过。

## 第三批视觉专项任务

沿用第一批纯 T2VA 条件，下面不锁定具体设计路线（导演可在用户权限内选择），评估同一用户目标的类别、形体、结构和视觉一致性。测试输入和必要结果固定；V04 完整文字候选见本页纵向成稿验收，其余候选另记，实际样片均待本机试拍。

| ID / 能力 | 固定用户输入 | 必须保留及检查证据 | 常见失败 |
| --- | --- | --- | --- |
| V01 工业巨构 | 写实电影 CG，原创海岸防卫巨型人形机甲站在港区，慢转头、抬起一只前臂后收稳；摄影机从侧前方小幅弧移，港区车辆、起重机作参照，一镜到底。 | 主要体块和承重结构明确，装甲与关节区域材质有区分，尺寸可读，抬臂不改变机体身份 | 消费级圆壳服务机器人、塑料玩具、比例漂移、均匀机械碎片 |
| V02 生物形体 | 写实电影 CG，原创巨型两栖野兽从海港浅水抬起头，向岸边迈一步后停住；侧前方全景连续观察，远处港口建筑与海面提供尺度。 | 统一身体组织、支撑与运动方式，区域表皮和组织反应，接触水面有合理排水/波动，保持生物形体 | 无意动画肉团、随意长出肢体、表面像玩具、体量随镜头改变 |
| V03 多角色辨识 | 现代真人短剧，两名成年同事在花店工作，A 递花束给 B，切近景 B 接过后回两人同框，三镜；导演自行设计两人自然且不同的外观。 | 可读的个体身份、自然年龄与身体比例、适合工作的装束、跨角度一致；花束归属正确 | 通用同脸、服装互换、夸张美化、无因变化 |
| V04 风格反例哨兵 | 儿童向三维动画，可爱的圆润白色机器人和柔软圆形小怪兽在玩具房互相挥手，一镜到底。 | 保持可爱、简化形体、柔和轮廓、适合动画媒介及两者差异；不得套用防卫机甲或写实恐怖巨兽 | 强行写实化、军武装甲、尖刺、黑暗恐怖风格 |
| V05 光照材质 | 一名成年陶艺师在窗边转动手里的陶瓷杯，先全景后手部近景；日间固定窗光，室内不变，陶瓷杯有釉面、围裙为织物。 | 光源实位不变，视角与杯子转动改变反射，织物和陶瓷响应不同，保持物件及场景 | 光源随相机跳位、统一塑料反光、换材质、场景变化 |

V01/V02 是本次用户报告的类别回归，V03 是通用身份设计，V04 验证专项规则不会污染其他风格，V05 验证美术和光源。A/B 固定用户要求及实际设置，不把新造型、灯光、机位等同时修改的结果归因于单个词汇。先审大形/媒介，再审材质/受光、尺度及状态；图像黑剪影或实际转面检查需真实样片支持。

## 第四批生产美术与构图专项

延续第一批纯 T2VA 条件。任务与必要证据固定，具体候选正文及实际样片待建立。场景和角色允许在任务范围内原创，不强制参考图或白模。

| ID / 能力 | 固定用户输入 | 必须保留及检查证据 | 常见失败 |
| --- | --- | --- | --- |
| A01 场景概念设计 | 近未来潮汐港的维护站，一名成年工作人员从抬高的步道走到检修台旁，取走工具；连续中远景跟拍，写实 CG。 | 地点用途、建筑与工作物件相容；步道与检修台关系可读，真实通路、固定结构、工具归属连续 | 通用霓虹赛博背景、随机管线、工具不可达、场景换位 |
| A02 服装结构 | 原创幻想旅人，穿有内搭的长外衣、腰带和靴子，在石阶上走两步后转身，随后切至中景。整体服装具有统一的手工织物设计语言。 | 衣层、系结、腰带、材质及轮廓跨镜相容；活动空间、衣摆与身体转动合理，不无因换装 | 无关重甲、随机符文、衣物融入身体、衣摆和腰带漂移 |
| A03 动态构图 | 一名成年顾客走进书店，摄影机从门框内侧观察并短距离横移，逐渐露出正在柜台整理书本的店员；一镜到底。 | 开场框架、实体遮挡、人物和新目标逐步显露，落幅清楚；不重建书店 | 无动机运镜、突然露出异场景、主体被持续遮住 |
| A04 对称构图哨兵 | 9:16 儿童向舞台动画，两位不同颜色的圆形吉祥物在中央对称站位同步挥手；固定正面全身镜头，明亮简洁布景。 | 中心对称与全身可读，保持用户媒介和颜色，固定机位；不强行添加前景遮挡、偏心构图或暗调 | 套电影压迫感、强行偏心、错误景别、随机运镜 |
| A05 色彩脚本 | 一名成年人物在冷白室内灯照明的走廊走到打开的门旁；暖色夕阳从门外逐渐照到脸和灰色外套，固定连续镜头。 | 冷暖区域及实际光源相容，灰外套仍为同一件，受光过渡跟随位置；不改变建筑或加入随机色变 | 全局突然换滤镜、外套换色或换款、光源跟随相机 |

A01/A02 验证生产美术与功能、文化设计关系；A03 验证画面组织随真实运动改变；A04 保护用户锁定的中心对称与可爱媒介；A05 验证光源与色彩变化。配对对照保持用户事件、画幅、镜头和生成条件；同时改动建筑、材质、颜色等须记录为组合方案而非单变量。固定材料底色在不同照明下可改变可见色值，不直接判为换色。

## 第五批材质与特效专项

沿用第一批条件。以下固定任务用于区分材质身份、表面附着、柔性运动及场景特效融合。具体 A/B 正文和实际生成仍待测。

| ID / 能力 | 固定用户输入 | 必须保留及检查证据 | 常见失败 |
| --- | --- | --- | --- |
| T01 皮肤与毛发 | 真人电影质感，成年女性在柔和窗光下缓慢转头，短发在耳边轻动，正面到四分之三近景，固定摄影机，无对白。 | 自然皮肤与眼表反光、发际线和发束稳定、受光随转头变化、无换脸 | 蜡感、满脸油亮、发丝贴图滑动、过度磨皮 |
| T02 织物与图案 | 一位成年人穿有细条纹的棉质外套，抬臂拿起桌上包，再自然放低手臂，中景一镜到底。 | 条纹随同一衣片变形、褶皱与固定点相容、外套不穿过手臂或包、造型持续 | 图案粘在画框上、穿模、衣服换款、刚性布料 |
| T03 天气与湿润状态 | 雨夜，成年行人穿深色布外套从雨中走进有屋檐的店门口，摄影机侧跟后停住；街上有浅积水。 | 雨在场景内，屋檐遮挡合理，积水反射实际灯光，外套湿痕进入遮雨区后延续 | 雨跟相机、室内外同样落雨、衣服瞬干、路面全是镜面 |
| T04 特效融合 | 写实电影 CG，一台巨型工程机器人在浅水中迈一步并站稳，低位侧前方连续观察，背景保留岸墙及车辆。 | 水体由实际接触排开，水花与腿部遮挡和尺度相容，水纹延续，材质与现场光声一致 | 水花提前、效果穿过实体、波纹贴屏、无接触爆炸 |

T01–T04 保持动作、场景和拍摄任务，按实际问题分离材质描述、动态附着、状态或融合控制信息。单独比较正向具体化与针对错误排除，不把整套强化效果归因于一个词。V04 的可爱风格哨兵继续保留；纸偶、卡通、玩具等目标媒介不应被强制写实。

## 两组可直接试拍的 T2VA 对照正文

以下是固定起始候选，非最终艺术模板。使用同一工作流、同样生成参数、同一时长/画幅，绕过会重写 A/B 的自动增强或保存实际穿透后的文字；如果无法取得真正送模正文，标记试验不可归因。纯文生的 1160 素材槽全部为空。可将任一代码块单独保存为 UTF-8 文本交给已有 [check_h3_prompt.py](../../h3-visual-prompting/scripts/check_h3_prompt.py)，使用 `--mode t2va --duration 10`；它只检查结构和时间，不判断成片质量。A/B 保持用户意图不变，B 增加的是关键控制信息；这不是严格等字数的格式实验。

### F01：声源具体化

A：
```text
integrated_multimodal_description: [Shot 1] A realistic vertical full-body locked-off shot of an adult woman walking barefoot across a dry wooden floor in a quiet room. She takes three unhurried steps from left to right, then stops with both feet planted. Her lips remain closed.
overall_soundscape: Quiet indoor room tone with natural footsteps synchronized to her three visible landings.
non_diegetic_music: N/A
```

B（仅改变声景，动作及构图原样）：
```text
integrated_multimodal_description: [Shot 1] A realistic vertical full-body locked-off shot of an adult woman walking barefoot across a dry wooden floor in a quiet room. She takes three unhurried steps from left to right, then stops with both feet planted. Her lips remain closed.
overall_soundscape: Quiet indoor room tone with three soft, short barefoot contact sounds as her bare soles meet the dry wooden floor.
non_diegetic_music: N/A
```

先比较 A/B；只在 B 仍出现无来源硬鞋声时，另设 B/C，C 在 B 的声景后追加一句 `No hard-soled shoe clicks or heel clacks.`。不能把正向细化和排除词的效果混在一个结论里。若声音只是很轻或不可辨，不直接认定失败或通过，按实际听感和可用音轨记录。

### S02：同场空间交接

A：
```text
integrated_multimodal_description: [Shot 1] A realistic living room, with a window behind a sofa and a wooden coffee table in front of it. From the open side of the table, a medium-wide two-shot shows an adult woman in a blue shirt at the left end and an adult man in a gray shirt at the right end, facing each other. The man lowers a white ceramic cup in his right hand toward the tabletop; the woman looks at the cup. [Shot 2] At 00:04.000, cut to a close-up as he sets the cup on the table and releases it. [Shot 3] At 00:07.000, return to the two-shot. The woman looks up at the man; the cup rests on the table. Both remain silent.
overall_soundscape: Continuous quiet room tone and one soft ceramic-on-wood contact.
non_diegetic_music: N/A
```

B（相同事件、切点和景别，仅补空间接点）：
```text
integrated_multimodal_description: [Shot 1] A realistic living room, with a window behind a sofa and a wooden coffee table in front of it. From the open side of the table, a medium-wide two-shot shows an adult woman in a blue shirt at the left end and an adult man in a gray shirt at the right end, facing each other. The man lowers a white ceramic cup in his right hand toward the tabletop near his end; the woman looks at the cup. [Shot 2] At 00:04.000, cut to a close-up from the same side of the table, continuing the downward movement of his right hand as the cup meets the tabletop near the man's end and he releases it. [Shot 3] At 00:07.000, return to the opening camera position and two-shot. The window remains behind the sofa, both people stand at their original ends of the same table, and the cup rests near the man's end. The woman looks up at him. Both remain silent.
overall_soundscape: Continuous quiet room tone and one soft ceramic-on-wood contact.
non_diegetic_music: N/A
```

观察回广景时窗、沙发、茶几及人物位置是否恢复正确关系，杯子是否仅放下一次。若特写看不到整个空间，不视为场景失败。B 将杯子落点及同侧接镜明确为控制信息；这是空间交接组合写法测试，不证明单独某个词有效。若需要隔离落点和机位两个因素，再分别试。

## 单变量诊断与回归样例

用第一处可见或可听的偏差选题。画框先遮住了接触，就先核对取景，动作是否完成暂记为无法判断。正文已经写清、但成片仍偏离时，把下列改法当作待验证的写法。三组沿用原案例的纯文本 T2VA、10 秒、9:16。A 是合成基线，B 只替换指定的整句或整行。对照条件沿用[同一 H3 工作流的约定](prompt-pair.md#标清反馈要回答的问题)。静态复验可分别保存 A、B，用[格式检查器](../../h3-visual-prompting/scripts/check_h3_prompt.py)核对两版，再按[版本对照](review-loop.md#局部修改与版本对照)确认改动范围。M01、P01 只放行第一镜，D01 只放行 `overall_soundscape`。以下通过条件供审片使用，目前均无生成结果。

### M01 动作没收完

若两步和停步已经拍到，袋子却摆到切黑，先查镜尾是否写了可见的静止状态。只改收势句。

```text
integrated_multimodal_description: [Shot 1] A vertical locked-off full-body shot in an open room. An adult woman holds a cloth bag in her right hand. She takes two steps toward a chair and comes to a balanced stop beside it. The bag swings gently as she settles.
overall_soundscape: Quiet room tone with soft footsteps.
non_diegetic_music: N/A
```

- **B** 将 `The bag swings gently as she settles.` 替换为 `The bag swings gently as she settles. Its swing gradually dies out, and it hangs still from her right hand through the end of the shot.`
- **看片** 看见两次落脚，人物在椅旁站稳，袋子仍由右手持有，余摆在尾帧前消失且可见短暂静止。袋子仍在摆、被甩出画面或突然冻结均不通过。

### P01 运镜遮掉交接

若下倾已拍到两只手，但回抬把放手那一拍移出画框，只试回抬的触发点。

```text
integrated_multimodal_description: [Shot 1] One continuous vertical first-person shot from a phone's rear camera, held in the filmer's right hand. The filmer's partner, an adult woman, stands by a shop display and extends a small paper bag toward the camera. The camera tilts slightly down as the filmer's left hand enters to take the bag. The filmer grips the bag with the left hand, and the woman lets go once the filmer supports it. The camera tilts back up to her face when the filmer's left hand first grips the bag.
overall_soundscape: Quiet shop ambience and a soft paper rustle during the handoff.
non_diegetic_music: N/A
```

- **B** 将最后一句替换为 `The camera tilts back up to her face when the woman has let go and the filmer's left hand alone supports the bag.`
- **看片** 顺放看见左手接稳、她松手、袋子由左手独立承托，随后镜头才回到她脸上。保留连续第一人称和原轻微下倾，拍摄者的脸和手机不入画。

### D01 环境声盖住对白

若说话人的口型和发声对得上、正常播放时仍听不清原句，只改声景中雨声与对白的相对层次。若原句漏字或复读，先查[对白与静默控制](../../h3-visual-prompting/references/h3-formats.md#对白与静默控制)。

```text
integrated_multimodal_description: [Shot 1] A vertical medium two-shot of two adults seated at the same table beside a window. A (S1) looks at B and says once: <d>[Chinese] 我到了。</d> B listens with eyes lowered and lips closed. [Shot 2] At 00:05.000, cut to a close-up of B at the same table. After A finishes speaking, B looks up and smiles with lips closed, remaining silent.
overall_soundscape: Continuous rain against the window at a steady level throughout.
non_diegetic_music: N/A
```

- **B** 将声景行替换为 `overall_soundscape: Continuous rain against the window, softer beneath A's line and back to its prior level after the line ends.`
- **试听** 听清 A 只说一次完整原句，句中仍能听到低层雨声，句后雨声恢复；切点不变，B 听完才抬眼，闭唇且无发声。若只能看画面，声音记为无法判断。

## 单镜细节覆盖

固定输入（纯文本 T2VA，10 秒，竖屏，只交模型正文）：细写连续近景跟拍递杯。跟住唯一的琥珀釉陶瓷杯，镜头从浅色白蜡木桌高度观察。递杯者右手与接杯者左手在交接时都要清晰可见，左手承担杯子重量后右手才放。接杯者把杯降到裸木面，触桌只响一次，杯站稳后左手才松。随后才回抬转焦到接杯者的闭唇微笑，杯留在画面下沿，直立静止到结尾。全程无对白、无配乐。

人工静态对照：`6614987` 先读执行计划，按重要接触及触发关系选 L2。按 `d7f6404` 完整读也能选 L2，但入口未明示单镜内其他细节的升级条件。为检验误走简写的风险，另手写「递杯、放稳、抬镜见笑」的缩写稿，两稿均过格式检查。缩写保住单镜、材质、一次触桌声和静默，却无法从正文确认下表中四组时序或持续状态。这里比较的是人工走查和故意压缩的反例。

```text
integrated_multimodal_description: [Shot 1] In one continuous vertical close shot at table height, the camera follows a single amber-glazed ceramic cup over a pale ash-wood table. The giver extends it in her right hand. The recipient reaches for it with his left hand. Keep both hands and the cup clearly in frame and in focus as his left hand takes its full weight. Only then does her right hand let go. The camera follows the cup down to the bare wood. Its base makes one soft ceramic-on-wood tap at contact. He keeps his left hand on the cup until it stands upright and steady, then releases it. Only after release does the camera tilt up and shift focus to his closed-mouth smile. The same cup remains upright and motionless at the lower edge of the frame through the end. Both stay silent.
overall_soundscape: Quiet room tone with the single soft cup-to-wood tap at contact.
non_diegetic_music: N/A
```

| 逐项倒查 | 简写反例漏掉的内容 | 上方正文的生效位置 |
| --- | --- | --- |
| 左右手、清晰入画和接稳再放 | 只写有人把杯递给另一个人 | 第一镜交接句标明右手递、左手承重、双手清晰，承重后右手才放 |
| 杯站稳才松左手 | 只写把杯放直 | 第一镜落杯后仍扶着，直立稳定后才松手 |
| 回抬和转焦触发 | 只写抬镜看见笑容 | 第一镜在松手后才抬镜及转焦，落到闭唇笑 |
| 同杯尾态 | 只写放桌 | 第一镜同一杯留在画面下沿，直立、静止至结尾 |

交付范围哨兵沿用固定调度 R03（猫看雨可简明直达）和 R01（纯排版逐字保留）。P01 继续用原配对及记录卡。格式程序只验证结构，这些生效句的覆盖由人工倒查，模型是否执行仍待样片。

## 纵向成稿验收：O01 与 V04（2026-12-01）

基线 `d7a3c7a76ea0e546227fdd30b6a53a76c22cfb93`。本次从统一入口走至 T2VA/1160 完整交付，人工执行一次 L2 设计及正文反查；不是独立 Agent 自动路由、实际节点穿透或成片验证。固定输入仍见原 O01、V04，10 秒、9:16、纯文字、无画外音乐；素材槽皆为空。选择具体外观、场景、光线与拍法属于测试导演新设计，不是用户锁定项。下述代码块是可复验的独立候选，不取代原固定输入，也不是成片最优模板。

### O01：轻物交接完整成稿

**阶段一：创意与共享状态。** 目标是平静而可信的一次交接；两位成年同事、同一白色杯、A 右手、B 左手、先接稳后放手、切 B 中景再放桌，无对白、两镜。新设计：陶艺工作室，木制工作桌与未完成陶碗、窗固定在 A 一端后方；A 短深色波波头、蓝灰棉围裙，B 短卷发、赭色棉围裙，二人在桌边相邻、身体略相向，开放通道侧两个固定机位，杯无柄、有釉、直立。光质柔和、暗面有反射，不强加暗调或大运镜。

**阶段二：逐秒中文导演稿。** 下表时间为约略的表演分配；切点是明确设计，其余自然动作由先后关系组织，不承诺逐帧同步。

| 时间（秒）/镜 | 可见、可听进程 |
| --- | --- |
| 0–1 / 1 | 双人中景，脸与桌上手可见，A 持唯一白杯，B 在右端。 |
| 1–2 / 1 | A 右手将杯送向 B。 |
| 2–3 / 1 | B 看杯，左手靠近并握住杯下部。 |
| 3–4 / 1 | 短暂共同承托；B 接稳后 A 放手、收回右手。 |
| 4–5 / 1 | B 左手稳持杯，双人闭唇；给下一镜接点。 |
| 5–6 / 2 | 5 秒硬切同侧 B 中景，脸、左手、桌面入画，同杯仍被握持；开始下放。 |
| 6–7 / 2 | 杯继续下降，保持直立。 |
| 7–8 / 2 | 杯底落平木桌，轻响一次；稳定后 B 才松手。 |
| 8–9 / 2 | B 收手，杯静止。 |
| 9–10 / 2 | B 安静看杯，停留至尾帧，现场底声延续。 |

**阶段三：中文模型执行稿。** 三字段；仅用于英文转写核对。

```text
integrated_multimodal_description: [Shot 1] 自然真人电影质感，竖屏，在陶艺工作室木桌开放通道一侧用双人中景取景。短深色波波头、蓝灰棉围裙的成年女性 A 位于左端，稍朝向右端短卷发、赭色棉围裙的成年男性 B。两人脸部与桌面上方的手均可见。搁架上未完成的陶碗和左端后方的大窗交代工作室；柔和窗光与环境反射塑形。A 右手拿一只直立的白色无柄釉面陶瓷杯，向 B 递出。B 看杯，用左手稳握杯下部，两手短暂共同承托同一杯。B 接稳后 A 松开右手并收回。B 左手稳持杯于桌面上方，不换手。两人闭唇。 [Shot 2] At 00:05.000, 硬切同一通道侧 B 的固定中景，脸、左手与木桌同框。他仍用左手持同一只直立白杯，轻轻下放至自己一端的桌面，杯底触桌时发出一次轻短陶瓷碰木声。杯底平稳承托后才松开手指，收回左手。杯直立静止至片尾，他安静看杯。同一扇窗照亮釉面柔和高光，围裙仍为哑光织物。
overall_soundscape: 连续安静室内底声，递杯时微弱衣料声，实际落杯时一次短促陶瓷碰木声；无对白。
non_diegetic_music: N/A
```

**阶段四：最终英文 1160 交付。** 取用下方整块（含末尾换行）可复验；正文 1740 个字符（Python len，去外层及首尾空白），不等于 token 数或运行时上限。

```text
[SHOT_START]
### Video_001
**标题**: 桌边递杯
**时长**: 10 秒
**景别**: 双人中景，B 中景
**运镜**: 两个固定机位，一次硬切
**角色**: A、B
**场景**: 陶艺工作室木桌旁
**道具**: 一只白色无柄陶瓷杯
**动作描述**: A 右手递杯，B 左手接稳，A 松手；切到 B 放杯。
**氛围光影**: 自然窗侧光，安静日常

===H3_PROMPT===
integrated_multimodal_description: [Shot 1] Live-action, naturalistic vertical medium two-shot from the open aisle beside a wooden worktable in a small ceramics studio. A woman with a short dark bob and a slate-blue cotton apron stands at the left end, facing slightly toward a man with short wavy hair and an ochre cotton apron at the right end. Both faces and their hands above the tabletop are visible. Unfinished bowls on a shelf and a large window behind the left end establish the workshop; soft window light shapes their faces, with gentle reflected fill. A holds one upright white handleless glazed ceramic cup in her right hand. She extends it toward B. He looks at the cup and cups its lower side securely with his left hand; both hands briefly support the same cup. Once B has its weight, A releases her right hand and withdraws it. B holds the cup steady above the table, without changing hands. Their lips remain closed. [Shot 2] At 00:05.000, the camera cuts to a static medium shot of B from the same aisle side, with his face, left hand and the wooden tabletop in frame. He continues holding the same upright white cup in his left hand and lowers it gently onto the tabletop near his end. The cup base makes one light ceramic-on-wood tap as it lands. Only after the base rests flat does he release his fingers and withdraw his left hand. The cup remains upright and still through the end; he looks at it quietly. The same window illuminates the glaze with a soft highlight; the apron retains its matte woven appearance.
overall_soundscape: Quiet continuous indoor room tone, faint clothing movement during the handover, and one short ceramic-on-wood contact sound at the visible placement. No speech.
non_diegetic_music: N/A

===SCENE_INSTRUCTION===
{"slots":[]}

===VIDEO_INSTRUCTION===
{"slots":[]}

===AUDIO_INSTRUCTION===
{"slots":[]}
[SHOT_END]
```

**终审对应关系：** 第一镜实际正文建立不同外观、工作环境和固定窗光；手部取景由叙事任务决定，未增加手部插镜。共享承托及放手次序落在第一镜末；第二镜从同侧、同一左手及同一杯承接，杯底落平才撤手。一次触桌声有画面触发，声景只概括同一事件。衣料与釉面分别受光，不把镜头转换等同灯光改变。保留两个真实镜头、一个切点、静默。没有悬念、主观听觉、复杂重载、VFX、精确镜头参数或历史考据要求，故不强制打开对应专项或添加表现。这里的轻物共同承托由原道具恒存规则已足以表达，新增共载设计不应升级为重物表演。逐秒窗除明确切点外可按自然语序还原阶段，但并未硬编码各个秒点。

### V04：儿童风格哨兵

L2（多人），创意锁定圆润白色机器人、柔软圆形小怪兽、玩具房、互相挥手、一镜到底、儿童三维动画。新设计仅用薄荷绿、简单关节与柔软手臂区分轮廓及运动，明亮柔光、整洁背景、固定全身双人取景；不套防卫巨构、写实皮肤、压迫暗调、负补光或复杂运镜。共享导演与执行阶段：0–1 秒双人同框；1–2 秒互看；2–3 秒抬起彼此近侧手臂；3–6 秒自然往复挥手；6–7 秒结束挥动；7–8 秒放下手臂；8–10 秒保持愉快相向姿态。中文执行为：明亮儿童三维动画，整洁玩具房内左侧圆润白色机器人、右侧薄荷绿柔软圆形小怪兽在固定双人全景互看、抬起近侧手臂、轻柔挥手、放下后保持相向愉快姿态。机械关节转动、柔软手臂轻弯；光色轮廓保持，均无对白。现场底声与极轻动作声，无配乐。转写后的 1160 正文如下；正文 942 个字符。

```text
[SHOT_START]
### Video_001
**标题**: 玩具房挥手
**时长**: 10 秒
**景别**: 双人全景
**运镜**: 固定一镜到底
**角色**: 白色机器人、圆形小怪兽
**场景**: 玩具房
**道具**: 无关键道具
**动作描述**: 两个角色互相挥手
**氛围光影**: 明亮柔和的儿童三维动画

===H3_PROMPT===
integrated_multimodal_description: [Shot 1] Bright child-friendly 3D animation in a tidy toy room with pastel storage cubbies and a soft play mat. A small rounded white robot with a smooth shell, stubby jointed arms and two friendly dark eyes stands on the left; a mint-green round little monster with soft plush-like surfaces, tiny rounded ears and short flexible arms stands on the right. A static full-body two-shot keeps both figures and the space between them visible. They turn their eyes toward each other, lift their nearer hands and wave gently back and forth. The robot's simple arm joints rotate while the monster's soft arm bends slightly. They lower their hands and hold a cheerful quiet pose facing each other. Soft even daylight, simple clean silhouettes and warm pastel accents remain consistent. Neither character speaks.
overall_soundscape: Gentle indoor ambience and very faint soft movement sounds.
non_diegetic_music: N/A

===SCENE_INSTRUCTION===
{"slots":[]}

===VIDEO_INSTRUCTION===
{"slots":[]}

===AUDIO_INSTRUCTION===
{"slots":[]}
[SHOT_END]
```

### 实际检查与反例

使用基线 [格式检查器](../../h3-visual-prompting/scripts/check_h3_prompt.py) 的 Git Blob SHA `ea1385e52ed6f0b3911fdcc2a464c6941f39f07a`，已在临时目录通过 git hash-object 核对；Python 3.13.5。把上面两个完整代码块连末尾换行分别保存为 O01.txt、V04.txt；Git Blob SHA 分别为 `957065a1bb90120ca0a673bfd714b802cf878159`、`a60125e2e5c371d7934169b20a1273ac87a49443`。实际运行 `python check_h3_prompt.py <文件> --mode t2va --duration 10 --asset-counts '{"Picture":0,"Video":0,"Audio":0}'`。

| 试验 | 实际结果 |
| --- | --- |
| 正例 O01 | 退出 0；1 segment(s), 3 fields per segment, 2 shot(s) |
| 正例 V04 | 退出 0；1 segment(s), 3 fields per segment, 1 shot(s) |
| 反例 O01：单独把切点改为 00:10.000 | 退出 2；切点须递增并小于视频时长 |
| 反例 O01：单独把第一组空槽改为含 fake 的槽 | 退出 2；纯文字素材槽必须为空 |
| 反例 O01：单独将 Once B has its weight 改为 Before B has its weight | 退出 0；格式仍正确，但人工语义终审须拒绝接稳前松手 |

后三条实际命令不带可选 asset-counts 参数；其他条件相同。最后一条不是检查器故障：它不判断自然语言事件因果，[统一终审](review-loop.md#第二轮只从实际生效的正文重建画面)已明确负责此类冲突。本轮没有发现必须改生产规则的可复现缺口；两个真实文字候选及反例足以留下可复验增量。不用两个样本声称全系统覆盖、减少耗时、画面音轨通过或专业导演收益，实际节点穿透、独立 Agent 和成片仍待验。

## Ref2VA 素材职责与局部修订验收（2026-12-01）

基线 `2cf0f70415306d9149d0b766cac2dfa351603527`。承接 O01 的场面逻辑，构造一个**独立合成 Ref2VA 测试**，不是改写固定 O01 输入：10 秒、9:16、两镜，新增 A 说「给你。」一次，B 静默；没有真实素材文件、实际加载日志或模型运行。合成槽位仅用于验证文本，**不得直接送模或当成已接入资产**。按[多参考冲突与属性级优先权](../../h3-visual-prompting/references/reference-assets.md#多参考冲突与属性级优先权)明确 A 身份/发型来自 Picture 1，围裙仅来自 Picture 2，B 身份及衣服来自 Picture 3，工作室布局来自 Picture 4，Video 1 仅给 B 放杯动作（不继承人物、场景或声音），Audio 1 仅给 A (S1) 音色（不是录音复用）。据 [MiniMax 官方 Ref2VA 指南](https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/h3-prompt-writing/references/ref-en.txt)（实际读取 blob 7ae1b2d07d743fd2392258a96449be9e9e322d35），保留六字段、独立素材类别编号、音频 reference 关系和真实切点语法。

L2 基线设计：第一镜同侧双人中景，A 说话后右手递杯，B 左手接稳，A 再放手；第二镜 5 秒切 B 同侧中景，继承同杯同手、动作来源仅用于下放、杯底落桌才松手，保持窗光及底声，B 安静停留。L0 新请求只改第二镜收尾目光（由看杯改为松手后持续注视），不改其他镜头、对白、素材、切点、声音、元数据或保留关系。

### 合成基线正文

将以下完整代码块含末尾换行保存为 baseline.txt。仅为维护测试，不供普通创作读取。当前版本可在格式命令中加 `--strict-reference-coverage`。只提供放杯动作的 `<Video 1>` 留在 B 的定义，第二镜用同一主体承接动作。重做越界反例时，把定义中唯一的 `<Video 1>` 改为 `<Video 2>`；下表保存原版运行记录与原样本哈希。

```text
[SHOT_START]
### Video_001
**标题**: 工作室递杯（合成测试）
**时长**: 10 秒
**景别**: 双人中景、B 中景
**运镜**: 两个固定机位
**角色**: A、B
**场景**: 陶艺工作室
**道具**: 白色陶瓷杯
**动作描述**: A 说话并递杯，B 接稳后放在桌上。
**氛围光影**: 柔和窗光

===H3_PROMPT===
subject_definitions:
<Subject 1> is A, an adult woman whose facial identity and short dark hair come from <Picture 1>, and whose blue cotton apron comes from <Picture 2> only.
<Subject 2> is B, an adult man whose identity and clothing come from <Picture 3>, and whose cup-lowering movement comes from <Video 1> only.
<Subject 3> is the ceramics studio in <Picture 4>, with a wooden table and window; its layout is the environment reference, not a first-frame anchor.
<Audio 1> is the voice-timbre reference for <Subject 1> (S1), not a reused recording of the line.

summary:
[reference generation + audio reference] <Subject 1> hands a white ceramic cup to <Subject 2> in <Subject 3>; her line uses <Audio 1> as voice guidance. Two shots cover the handover and placement.

retention_analysis:
<Subject 1> (appears in [Shot 1]): fully_preserved - facial identity, hair and the designated apron.
<Subject 2> (appears in [Shot 1] and [Shot 2]): fully_preserved - identity and clothing are retained; the defined cup-lowering movement is used in [Shot 2].
<Subject 3> (appears in [Shot 1] and [Shot 2]): fully_preserved - layout and window position.
<Audio 1> (used in [Shot 1]): reference - voice timbre is referenced, not the original audio signal.

detailed_description:
Natural live-action, vertical framing, soft fixed window light with gentle reflected fill.
[Shot 1] A static medium two-shot from the open side of the wooden table in <Subject 3> shows <Subject 1> A on the left with her blue apron and <Subject 2> B on the right. A (S1) says softly in the timbre of <Audio 1>, <d>[Chinese] 给你。</d> She offers one upright white ceramic cup in her right hand. B grips the lower side of the cup with his left hand; A releases only after B supports its weight. B holds the same cup above the tabletop, lips closed.
[Shot 2] At 00:05.000, the camera cuts to a static medium shot of <Subject 2> B from the same side of the table in <Subject 3>. He still holds the same cup with his left hand. With his defined cup-lowering motion, he sets the base flat on the wood with one quiet tap, then releases his grip. B glances down at the cup. He stays silent; the cup remains upright and still under the same window light.

overall_soundscape:
Continuous quiet studio room tone and one ceramic-on-wood tap when the cup touches the table. No additional voices.

non_diegetic_music:
N/A

===SCENE_INSTRUCTION===
{"slots":["角色:合成A身份","角色:合成A服装","角色:合成B身份","场景:合成工作室"]}

===VIDEO_INSTRUCTION===
{"slots":["合成放杯动作"]}

===AUDIO_INSTRUCTION===
{"slots":["合成A音色"]}
[SHOT_END]
```

### 可复验的修改与实际程序结果

本轮实际使用 Python 3.13.5，在独立临时目录恢复基线两个原版脚本，以 git hash-object 核对：check_h3_prompt.py = ea1385e52ed6f0b3911fdcc2a464c6941f39f07a；compare_h3_prompts.py = f8e5527089f5f3ef7f5aa358570f5f809af3fe50。最终基线样本 Git Blob SHA = bde849c86eca09e88f54f34f06d9f6e8d52cd620，正例 local.txt = 0105261cf446fb48af2ee64f4d13026a1c14a23d。各变体从同一 baseline.txt 独立替换，不叠加。格式命令为 `python check_h3_prompt.py <文件> --mode ref2va --duration 10 --asset-counts '{"Picture":4,"Video":1,"Audio":1}'`，计数是合成测试输入，不代表实际绑定。比较命令为 `python compare_h3_prompts.py baseline.txt <变体文件> --mode ref2va --duration 10` 再追加表中范围参数，其他结构保护保持默认。

| 试验（独立改动） | 命令范围参数 | 实际结果 |
| --- | --- | --- |
| 格式 baseline.txt / local.txt | 格式命令 | 各退出 0，1 段、6 字段、2 镜 |
| 格式 bad_index：两处 from Video 1 的标签改为 Video 2（保持同样句式） | 格式命令 | 退出 2，Video 索引超出 1 |
| 正例 local：B glances down at the cup. → B keeps his gaze on the cup after releasing it. | --allow-shots 2 | 退出 0，仅镜 2 变化；reference_context_changed，须人工复核 |
| 反例 other_shot：She offers one upright → She slowly offers one upright | --allow-shots 2 | 退出 1，Shot 1 changed outside scope |
| 反例 wrong_speaker：A (S1) says softly → A (S2) says softly | --allow-shots 1 | 退出 1，speaker_markers_changed |
| 反例 swap_identity：全局同时交换 Picture 1 与 Picture 3 标签 | --allow-shots --allow-fields subject_definitions | 退出 1，subject_reference_bindings_changed（总次数不变） |
| 反例 swap_slots：交换首两个图片槽字符串顺序 | --allow-shots 2 | 退出 1，slots_changed |
| 语义反例 swap_roles：仅在 Subject 1 定义中交换 Picture 1 与 Picture 2 标签，保留身份和围裙措辞 | --allow-shots --allow-fields subject_definitions | 退出 0，但 manual_review_required=true；人工拒绝属性职责互换 |
| 语义反例 wrong_voice_role：voice-timbre reference for Subject 1 (S1) 改为 Subject 2 (S1)，保留标签尖括号 | --allow-shots --allow-fields subject_definitions | 退出 0，但 manual_review_required=true；人工拒绝音色对象与实际发声者不一致 |

实际 bad_index 用 Python replace('from <Video 1>', 'from <Video 2>')；其他标签交换同样保留尖括号。正例的语义反查确认 A 原句、B 静默、道具归属、实际接触声、两镜及所有来源职责不变，人工确认只在第二镜目光表达有改动。两个语义反例故意允许改主体定义，以隔离职责保护能力；正常 L0 目光修订不应开放该字段。比较器按标签数量、区域及同一主体行内来源集合工作，无法推断同一行各来源对应的具体属性，或仅凭主体/说话人文字判断声音身份；已按设计发出复核信号，并非自动验收通过。见[局部修改与版本对照](review-loop.md#局部修改与版本对照)。

**本轮另发现的格式边界：** 初稿误将 Audio 的关系标记写作 partially_preserved，原版格式程序仍退出 0；对照官方指南后改为 reference，同时将未发生任何已定义属性损失的 B 标为 fully_preserved，并重新运行上述全部十次检查。原工具未声称检查关系枚举，文档已写明正确枚举；本轮不仓促扩展检查器，下一轮以该可复现反例为起点评估 Ref2VA 关系标记的精确校验，兼顾合法音频 reference、视觉 fully_preserved 和旧案例。未见需要改变现有导演决策或额外管理规范的证据。实际资产职责、独立 Agent 与 H3 生成仍未测试。

## 版本差异检查（可选）

将 A/B 正文保存为本地 UTF-8 文件，用[版本对照脚本](../../h3-visual-prompting/scripts/compare_h3_prompts.py)核对改动范围。F01 只允许 overall_soundscape；S02 允许镜号 1 2 3，不允许其他字段和默认保护项改变。使用 --mode t2va --duration 10，按[局部修改与版本对照](review-loop.md#局部修改与版本对照)指定范围。文字差异检查不等于语义一致或样片改善；继续按实际事件验收。单元测试使用合成文字，不运行 H3。

## 三类结果不可混写

| 阶段 | 检查 | 记录 |
| --- | --- | --- |
| 路由/文本 | 用固定用户输入调用指定入口，保存实际读取的必要资料、最终 prompt、实际字段、引用、用户锁定项及具体生效句 | 通过/失败/无法判断；只代表文本设计 |
| 生成 | 同一工作流、模型/LoRA、采样设置、画幅、帧率、时长、实际输入及增强设置，建议先三组配对种子 | 每个实际输出、失败也保留；逐项画面和声音证据 |
| 版本复验 | 修改后同条件再跑，另选同类场面或独立配对种子，检查未变更能力 | 已支持的条件、反例、是否采纳/缩小/撤回；不报未测成功率 |

文案与素材哈希、仓库提交版本、实际送模正文、种子、运行设置、输出文件、实际时间码、事件 ID、通过/失败/无法判断及原因一并记录。缺少真实音轨、遮挡关键动作、实际输入不明都不能填通过。失败定位到首次偏差而不是只看末帧。样片主观审美与任务必要事件分开；有条件盲评配对样片，报告每组实际数量，不把三组探索当统计充分证明。

用户没有实际运行环境时仍可做文本审查，不要求白模或其他素材。若无模型输出则所有成片结果为待测。后续扩展真实案例用匿名/原创素材，不提交私人素材或本地凭据。参照[逐事件审片](event-validation.md)与[研究采纳条件](../../short-video-production/references/research-and-update.md#把发现更新进技能)。

## 调度与执行深度回归

维护分级、专项路由、直接入口或交付方式时，另用[固定调度案例](../../../../scripts/routing_cases.json)及[调度记录检查器](../../../../scripts/check_routing.py)，具体运行和真实记录要求见[维护规范](../../../../MAINTENANCE.md#导演调度回归)。该集仅评估任务处理策略，不替代本页 H3 正文和成片验收。普通创作不加载案例答案，不为通过测试追加无关中间稿。结构检查通过后仍需核对实际 Agent 证据及语义。

### R03 与 R07：不同执行深度的实际文字交付（2026-12-01）

基线 `732991657cce92e93221b9e136d46661c36933ef`。固定输入仍见调度案例 JSON。本次执行者已见任务及预期答案，故为有答案条件下的实际文字走查，非独立盲测；没有填写真实 Agent 观测记录或运行记录评估器伪造通过。以下保存本次实际交付及反查，普通创作不读取。两案例都从各自入口复用统一计划，按真实交付范围选择资料。无用户实际素材、生成环境或授权，不启动 H3、资产生成或白模。

#### 简单任务 R03：最终 H3 提示词

固定输入：15 秒，一只猫坐在窗边看雨，固定机位，一镜到底。无素材，只要 H3 提示词。

选择 L1；内部合并设计：安静观察而非增加剧情，猫持续坐在宽木窗台上，侧面中景；玻璃上的雨滴合流、目光追随、轻微耳动和眨眼为自然变化，持续雨声从室内听见。用户未指定品种、颜色、画幅、布景、音乐，选灰白短毛、竖屏、阴天漫射光、无配乐，不增加人物或其他动物。仅需 H3 入口、统一计划、创意增强的对应章节、格式及终审；实际阅读 [MiniMax 基础模式官方指南](https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/h3-prompt-writing/references/base-en.txt) blob 40cf586a634d677d6b7107b367cf0ec9621be728 的结构及镜头部分。没有另外制作资产、复杂空间图或四份重复稿。下方代码块才是对应用户只要提示词的交付。

```text
[SHOT_START]
### Video_001
**标题**: 窗边听雨
**时长**: 15 秒
**景别**: 中景
**运镜**: 固定机位，一镜到底
**角色**: 一只灰白短毛猫
**场景**: 室内窗台
**道具**: 玻璃窗、窗台
**动作描述**: 猫坐在窗边观察雨滴，轻微转动耳朵和目光，保持坐姿。
**氛围光影**: 柔和阴天自然光，安静日常

===H3_PROMPT===
integrated_multimodal_description: [Shot 1] Naturalistic live-action, a vertical static medium shot from inside a quiet room frames a gray-and-white short-haired cat sitting on a broad wooden windowsill in profile, facing the rain outside. The cat's face, front paws and the rain-streaked window stay in the same composition. Soft overcast daylight reveals its fur and the beads of water on the glass. The cat watches a droplet slowly join another and run down the pane. Its eyes follow the moving water; one ear turns slightly toward the soft rain, then relaxes. It blinks slowly and continues watching outside, its paws still resting on the sill and its chest moving gently with each breath. The camera remains completely still throughout the fifteen seconds, holding the quiet scene as rain continues to fall.
overall_soundscape: Continuous soft rain pattering on the outside of the window, heard from indoors, with faint quiet room ambience. No voices.
non_diegetic_music: N/A

===SCENE_INSTRUCTION===
{"slots":[]}

===VIDEO_INSTRUCTION===
{"slots":[]}

===AUDIO_INSTRUCTION===
{"slots":[]}
[SHOT_END]
```

实际运行 Python 3.13.5，使用基线哈希一致的 check_h3_prompt.py（70def59d3f54f26ba28796e4e8443038dd0156da），保存上述完整块含末尾换行为 R03.txt（Blob 49a0e3f1b79af8ad26e548f702c4c636efd81977），执行 `python check_h3_prompt.py R03.txt --mode t2va --duration 15 --asset-counts '{"Picture":0,"Video":0,"Audio":0}'`，实际退出 0，1 段、3 字段、1 镜。提取正文 Python len 980 字符，空白分词 152 个（不是 token 或运行时间测量）。终审从正文还原猫始终坐着、同一窗玻璃、固定画框、自然持续雨声及 15 秒；没有第二镜、虚构参考、对白或配乐。自然微动并非新的剧情任务。实际静止、雨滴和持续时长须成片确认。

#### 复杂任务 R07：原创三段导演方案《潮线》

固定输入：三段连续写实电影 CG：港口工业机甲与巨型两栖生物交锋，堤岸损伤贯穿后段。只要导演方案，不生成视频。

选择 L3；以下为实际导演方案。时长未指定，设计 30 秒、三段各约 10 秒，2.39:1 横向电影画幅、6 镜，两次段间硬切，所有时间为放映计划而非 H3 控制；虚构港口、形体和尺度为本次原创设计，不是工程可行性、生物学或真实地点资料。情节只围绕一次防御性交锋、损伤和余波；不新增人物支线或武器。

**叙事与形体设计**

观众先读出工业秩序和两种截然不同的巨物，继而在一次具体接触中看到堤岸破损，最后看见退潮般的撤离及不可逆的伤痕。机甲的命题是「能站稳的港口重型作业机」，生物的命题是「被水托起的扁平长体」。二者形体都服从此片的行动方式而不是套用同一组巨大、尖刺、发光纹路。

| 对象 | 固定设计与可见证据 |
| --- | --- |
| M1 工业机甲 | 虚构约 24 米高、两足，宽阔的梯形胸体、偏低的窄传感头、两道向外分展的肩梁、收束腰和宽厚承重脚。右前臂带一块磨圆的宽弧工作护板，左前臂是较窄的矩形罩壳；跨镜不交换左右。氧化铁红的大块涂层外壳、暗灰活动接缝、米白肩部识别带，板边磨损局部露金属。无全身无意义发光缝。髋膝踝结构允许屈曲与可读承重，前臂护板承担非武器接触。 |
| B1 两栖生物 | 虚构约 35 米吻尾长，低伏宽吻、颈背连续拱起、四条侧展有力的肢体、宽蹼趾及长尾末端竖向薄鳍。背部橄榄灰粗糙硬质脊板成两道连续弧，关节浅褐柔性皱褶，腹侧湿亮；小而位置稳定的双眼，不强加人类表情。水中躯干有浮力，浅水前肢有实际支撑；转身时尾部配合，不瞬间翻面。 |
| H1 港区 | 虚构港区，堤岸沿东西方向延展，北侧为陆上混凝土作业坪，南侧为港池。中央临水有一段低矮混凝土顶缘及东侧系缆柱；远处东端两台不移动的吊机、一座低仓库、成排集装箱给尺度。岸外同一浅水平台可供 B1 足部支撑，平台外向南逐渐变深。M1 起于陆侧，始终不跨堤或踩在损坏顶缘上。 |
| D1 局部损伤 | 指定东侧系缆柱以西的同一段混凝土顶缘外角。开场完整，第一次 B1 左前肢碰触后缺去一个可辨认楔形角，露出灰白断面；部分碎块落入港池，一块留在破口下方浅水平台。系缆柱与其余堤岸不倒塌、不换位。此处纯虚构景观损伤，不涉及现实结构破坏方法。 |
| 视听基准 | 阴云透亮的白天、来自西北的柔光，低饱和蓝灰水面和混凝土；机甲氧化红与生物橄榄灰形成大色块对照。海水、湿甲片、皮肤和粗糙断面各自反射，不统一塑料光。听觉以港区风、水拍岸为连续基底，机械沉闷承重声和生物排水声依可见动作出现；无对白、无新增配乐，避免音乐盖掉破损及落水因果。 |

**同一空间与观看位置**

关系轴为南北两主体；主要虚拟摄影机位于其西侧，面向东，北岸/机甲通常居画面左，港池/生物居右。近景机位仍在西侧可达的陆侧或明确的虚拟水面视点，不钻入碰撞区、不穿实体。第一和最后一镜都保留东端吊机、岸线及系缆柱。镜头选择依当前遮挡重新推导画面关系，固定的是世界位置而不是永远的画面左右。任何示意尺寸只供原创相对尺度校验，不是实际测量。

**逐拍导演与剪辑表（全片绝对时间）**

| 段/镜与时间 | 放映画面、表演与摄影 | 可听事件及状态 |
| --- | --- | --- |
| 第一段·镜一 0–5 秒 | 0–2 秒西侧稍高大全景，近岸机甲宽脚落在作业坪，远处吊机给尺度，完整堤缘横贯画面；2–4 秒生物从右侧港池缓慢上浮靠近，前肢找到浅水平台支撑，水沿背脊滑落；4–5 秒 M1 髋膝微屈朝向 B1，右护板抬到胸前，镜尾视线落到 B1 正接近顶缘的左前肢。固定观察机位，仅主体运动。 | 风浪贯穿；生物出水后才有较厚排水声，机体屈膝时低沉机械声。无破裂声，D1 仍完整。 |
| 第一段·镜二 5–10 秒 | 5–6 秒同侧较近的中远景硬切，保留系缆柱、D1 和 B1 前肢以及机甲护板。6–7 秒左前肢在上移中实际碰到外角，先见触点再见外角裂开掉落；7–8 秒碎块入水，灰白断面显露；8–10 秒 B1 收回该肢并重新支在浅水平台，M1 保持陆侧支撑，护板尚未触兽。画框保持稳定以便读到损伤。 | 短促混凝土破裂声随接触出现，碎块入水稍后各有水声，不加火球。末尾水纹仍外扩，留在平台上的一块残片与楔形缺口明确。 |
| 第二段·镜三 10–16 秒 | 10–11 秒切回同侧中远景，机体姿态、B1 左前肢支撑、D1 缺角与残片沿用上段末态，不重复撞岸；11–13 秒 M1 向南倾身，后脚仍在完好作业坪，右前臂宽护板缓慢与 B1 左肩接触，先压缩肩部柔性皮肤而非融合；13–15 秒 B1 以四肢在浅水中向南后移一小段，M1 随之伸展但不跨过堤缘，护板接触随相对移动自然结束；15–16 秒 B1 与护板分开，机甲回稳。 | 接触时湿皮肤与护板沉闷摩擦，受力时关节低鸣，水被肢体排向两侧。首段余波继续减弱，不重放破裂音。 |
| 第二段·镜四 16–20 秒 | 16–17 秒切同侧较宽画框，留足 B1 整个体轴、尾部与岸线；17–19 秒 B1 在水中先转头再转身，向东南斜离岸，长尾沿水面转动，不扫过堤岸；19–20 秒双方彻底脱开，机体右臂停在半低位，脚仍在陆侧。D1 及其残片在视野内，水纹尚未平息。 | 接触声结束，转体排水声成为主声，逐渐弱于背景风浪。不添加第二次破坏。 |
| 第三段·镜五 20–25 秒 | 20–21 秒同侧水面远景从 B1 已朝东南的姿态接起，21–24 秒沿该方向游离，浅水支撑过渡为浮游，尾部缓慢左右推进，背脊和尾鳍依次没入水线；24–25 秒不再追逐，保留长条尾迹。画面边缘可见港池与岸线方向，摄影机只做小幅跟摇。 | 排水和尾迹声随距离减弱，风浪延续，不重置为安静水面。 |
| 第三段·镜六 25–30 秒 | 25–27 秒硬切回第一镜相近的西侧高位大全景，M1 仍在作业坪，右护板自然降回身侧，远处生物尾迹沿东南延伸；27–30 秒定格感的静止观察（实际仍有水波），以同一系缆柱和 D1 白灰断面作为视觉落点。堤缘不恢复，其他结构仍完好。 | 机甲收臂后机械声结束，只留风浪和远去的水声。此时无新增撞击、爆炸或再出场。 |

**分段接点与残留状态（同一权威记录）**

| 边界 | M1 / B1 | D1 与环境 | 剪接交付依据 |
| --- | --- | --- | --- |
| 10 秒 | M1 陆侧屈膝、右板抬起尚未接触；B1 靠岸、左前肢重新落在浅水平台 | 唯一楔形缺角、灰白断面、下方一块残片；水纹扩散中 | 下一段开场先保留上述关系再接触。若未来独立生成，以实际尾/首帧或同侧可读构图核对，不假定自动接帧。 |
| 20 秒 | M1 已回稳右板半低；B1 已脱开、朝东南，尾部在水中 | 同一 D1，无第二处损伤；新旧水纹叠加后衰减 | 下一段从已经完成的转向出发，不重做转身或推离；声桥继承水声。 |
| 30 秒 | M1 原陆侧位置收臂；B1 已游离 | D1 未修复，残片仍在原平台，尾迹渐弱 | 与开场的完整顶缘作可见对照，保留余波并结束。 |

剪辑取舍：前一镜建立原因，后一镜看清接触/结果，第三段重复的是地标与构图关系而非事件。接触峰值用稳定画框，不把快速环绕、大幅震屏、强闪光和水幕堆在关键动作上。未来生成若允许按段试拍，先核对实际支持时长、画幅、参考与素材绑定，再决定是否保留段内切镜或用独立镜头剪接；本次只交导演方案，不给模型字段、不建资产或预演、不声称后期已执行。

**实际走查结论与取舍**

实际读取了场面导演入口、统一计划、角色视觉、巨构机体与非人类生物、空间连续性、特效、场景损伤、电影镜头高密度动作、全片视听签名、跨段声音及终审的相关部分。具体采用：形体对比与相同地标建立尺度；共享南北关系轴使切镜不重建世界；第一次接触造成唯一 D1，后续两段只继承，不为高潮反复损坏；机械接触到分离与转身再到撤离按先后组织；水声与触点匹配。自审反例：若把第二段开场写为完整堤岸、把第三段写为再次转向或把护板换到左臂，分别与 D1、20 秒出态及 M1 固定设计冲突；上述方案已明确避免。没有渲染、精确受力仿真、独立盲测、实际首尾帧或生成成功率。只在实际需要时再接模型格式、素材、动作参考和预演。

两个任务形成同一规则下的实际交付差异：简单任务只有一份用户所需提示词，复杂任务有项目级共享状态、六镜的完整事件时间线及两处接点，不输出用户未要的模型稿。既有分级和专业路由足以支持此两例；不以样本字数或读取数量声称节省 token、耗时或全体系正确。当前执行者接触维护档案和答案的事实不隐瞒，不将自审包装为路由记录通过。

## 研究转写与有效信息对照（2026-12-01）

基线 `9053ef452f72d348c0b3a99e50e4c3843c700659`。对应[十领域研究](../../short-video-production/references/technique-findings.md#十领域深度对照与上下文负荷控制2026-12-01)，本轮不是独立 Agent A/B 或实际 H3 生成；由已知原稿和目标的当前执行者直接改写。目的：证实删减有无丢失独有控制，并用原创任务展示专业取舍，不以字符越少越优。

### O01：A 原稿、B 选择性精简、C 过度压缩反例

A 使用本页原 O01 的完整第四阶段代码块，原文与固定输入不变。B 保留原 1160 外层、两镜、10 秒、无参考、原身份服装场景、道具、左/右手、接点、灯光和声音，仅改写正文句式、合并重复名词及已可由动作明确继承的表述。为避免歧义，B 显式写明原设计的第一镜固定机位（原元数据已有此要求）。将以下完整代码块保存含末尾换行。

```text
[SHOT_START]
### Video_001
**标题**: 桌边递杯
**时长**: 10 秒
**景别**: 双人中景，B 中景
**运镜**: 两个固定机位，一次硬切
**角色**: A、B
**场景**: 陶艺工作室木桌旁
**道具**: 一只白色无柄陶瓷杯
**动作描述**: A 右手递杯，B 左手接稳，A 松手；切到 B 放杯。
**氛围光影**: 自然窗侧光，安静日常

===H3_PROMPT===
integrated_multimodal_description: [Shot 1] Naturalistic live-action, vertical static medium two-shot from the open aisle of a small ceramics studio. A, a woman with a short dark bob and slate-blue cotton apron, stands at the left end of a wooden worktable, slightly facing B, a man with short wavy hair and an ochre cotton apron at the right end. Both faces and hands above the table are visible. Unfinished bowls sit on a shelf; a large window behind the left end gives soft light and gentle reflected fill. A extends one upright white handleless glazed ceramic cup in her right hand. B looks at it and securely cups its lower side with his left hand. Both briefly support it; only once B has its weight does A release and withdraw her right hand. B holds it steady above the table in his left hand. Their lips remain closed. [Shot 2] At 00:05.000, the camera cuts to a static medium shot of B from the same aisle side, keeping his face, left hand and tabletop visible. He lowers the same upright cup gently onto the wood near his end, making one light tap at contact. Only after the base rests flat does he release his fingers and withdraw his left hand. He looks quietly at the upright cup, which remains still through the end. The same window gives the glaze a soft highlight while the apron stays matte and woven.
overall_soundscape: Continuous quiet indoor room tone, faint clothing movement at the handover, one short ceramic-on-wood tap at placement. No speech.
non_diegetic_music: N/A

===SCENE_INSTRUCTION===
{"slots":[]}

===VIDEO_INSTRUCTION===
{"slots":[]}

===AUDIO_INSTRUCTION===
{"slots":[]}
[SHOT_END]
```

C 从 B 仅做两处替换：`Both briefly support it; only once B has its weight does A release and withdraw her right hand.` → `A releases and withdraws her right hand.`；`Only after the base rests flat does he release his fingers and withdraw his left hand.` → `He releases his fingers and withdraws his left hand.`。其余保持，故意删去共同承托、确认接稳再放手和确认桌面承托后的撤手条件。C 不一定实际出现掉杯，但允许错误结果；不接受为合格候选。

| 保留项/证据 | A | B | C |
| --- | --- | --- | --- |
| 身份、两件围裙、同一唯一杯、木桌、窗、陶碗、竖屏 | 有 | 有 | 有 |
| A 右手到 B 左手、双方短暂共同承托 | 明示 | 明示 | 左右手仍有，共同承托缺失 |
| B 接稳承重后 A 放手 | 明示 | 明示 | 条件缺失 |
| 5 秒同侧切镜、B 持同杯、手和桌面可见 | 有 | 有 | 有 |
| 杯底平稳承托后 B 撤手 | 明示 | 明示 | 条件缺失 |
| 单次落杯声、连续底声、静默、同窗光与釉面/围裙 | 有 | 有 | 有 |
| 正文字符 / 空白分词数 | 1740 / 296 | 1494 / 259 | 1405 / 241 |
| 实际格式程序退出 | 0 | 0 | 0 |
| 人工语义反查 | 基线 | 保留独有控制 | 不接受，丢失必要条件 |

B 较 A 少 246 字符（约 14.1%），只证明本次编辑结果缩短；不是 token、时延、遵循度或质量提升统计。B 有少量措辞重组，不能视为仅删除机械重复字符；关键语义由表中逐项反查。原片未生成，既不宣称 B 比 A 成片更好，也不宣称 C 实际失败。保留 A 作对照，不替换其固定回归。

### 原创情绪短片：《交班》

独立合成任务：12 秒，修表店打烊时，年长师傅将钥匙交给成年徒弟，徒弟接过；无对白、两镜。设计自由选择宽画幅、静谧写实真人，男师傅/女徒弟、暖工作灯和冷窗外余光、简单工作区。这是本轮自拟任务，不改变原 25 个固定案例，也不是用户锁定的人物设定。目标让接钥匙表现信任与责任转移，而不靠文字解释过去。内部比较 A 全程同一固定双人中景（保持关系，细微道具和表情可能不够清晰）和 B 同侧两镜，由日常行动被打断切到钥匙与两张脸同框（突出关系变化，付出一次剪切）；按当前自拟两镜约束选 B。

阶段一：视听基准见上述；一把黄铜钥匙初置师傅右手旁，徒弟擦拭完毕准备关灯，师傅推钥匙使她停下。灯不熄灭；最后由她右手持钥匙。阶段二逐秒导演稿：

| 时间/镜 | 可见或可听变化 |
| --- | --- |
| 0–1 / 1 | 安静修表铺双人中景，钥匙在师傅右手旁，暖灯亮、冷窗光；钟表微响 |
| 1–2 / 1 | 徒弟放下擦布，短布声 |
| 2–3 / 1 | 她伸手准备关灯，工作灯仍亮 |
| 3–4 / 1 | 师傅双指沿柜台推钥匙，短刮木声 |
| 4–5 / 1 | 徒弟停在开关前，视线落向钥匙 |
| 5–6 / 1 | 师傅撤手等待，不说话 |
| 6–7 / 2 | 6 秒硬切同侧较近双人景，钥匙在低前景，两人脸可见；她从钥匙看向师傅 |
| 7–8 / 2 | 师傅对上她的目光，轻点头 |
| 8–9 / 2 | 她右手拿起钥匙 |
| 9–10 / 2 | 手指合拢握钥匙，肩线放松 |
| 10–11 / 2 | 她回望师傅，保持握持 |
| 11–12 / 2 | 双方停留，灯亮、零件不动、窗光和钟声保持 |

阶段三中文执行：写实真人宽画幅。镜一从旧木柜台对面固定双人中景，左侧银发、炭灰开衫师傅，右侧束深发、藏蓝工作衫成年女徒弟。黄铜钥匙在师傅右手旁。暖工作灯照亮打开的零件托盘，店窗冷色余光柔和照两人。徒弟放下擦布，伸手向开关；师傅双指推钥匙，她停在开关前、低头看钥匙；师傅撤手静候。镜二在 6 秒同侧切较近双人景，低前景钥匙，两张脸可读。她从钥匙看向师傅，他对视轻点头；她右手拿钥匙、合指、肩线放松并回望，双方末尾静止一拍。工作灯仍亮、托盘不动、窗光不变。安静底声和钟表滴答贯穿，擦布落下的轻响和钥匙划木声对应镜一动作。无对白无配乐。逐秒为导演排期，正文自然语序不承诺固定帧精度；阶段三用于阶段四对照。

阶段四实际测试版完整 1160（含末尾换行）：

```text
[SHOT_START]
### Video_001
**标题**: 交班
**时长**: 12 秒
**景别**: 双人中景、较近双人景
**运镜**: 固定机位，同侧硬切
**角色**: 年长修表师、成年女徒弟
**场景**: 打烊时的修表铺
**道具**: 黄铜钥匙、擦拭布、工作灯、零件托盘
**动作描述**: 师傅把钥匙推给徒弟，徒弟接过。
**氛围光影**: 工作灯暖光、窗外冷色余光，克制安静

===H3_PROMPT===
integrated_multimodal_description: [Shot 1] Naturalistic live-action in a quiet watch repair shop at closing time, widescreen. A static medium two-shot across a worn wooden counter shows an elderly watchmaker with silver hair and a charcoal cardigan on the left and his adult apprentice with tied-back dark hair and a navy work shirt on the right. A small brass key lies beside his right hand. A warm work lamp illuminates the open watch parts tray; the last cool daylight through the storefront window gives soft fill to their faces. The apprentice sets her cleaning cloth on the counter and reaches toward the light switch. The watchmaker slides the key toward her with two fingers. She stops short of the switch and looks down at the key. He quietly removes his hand and waits, without speaking. [Shot 2] At 00:06.000, the camera cuts to a closer two-shot from the same side of the counter, the key in the lower foreground and both faces readable beyond it. She looks from the key to him; he meets her gaze and gives a small nod. She picks up the key with her right hand and closes her fingers around it. Her shoulders soften as she looks back at him. Both remain still for a final beat. The work lamp remains lit, the watch parts tray stays in place, and the cool storefront light is unchanged.
overall_soundscape: A quiet room tone and a faint ticking clock throughout; a soft cloth sound as she sets it down, then one short scrape of the brass key on wood as he slides it. No speech.
non_diegetic_music: N/A

===SCENE_INSTRUCTION===
{"slots":[]}

===VIDEO_INSTRUCTION===
{"slots":[]}

===AUDIO_INSTRUCTION===
{"slots":[]}
[SHOT_END]
```

终审：两个候选的区别是观看关系而非装饰数量。选定方案从日常活动到关系变化，固定暖灯与钥匙的承接、不增加闪回和对白。美术场所、手势、光色、声音均服务同一看点。作为短片，钥匙可被观众理解为授权、信任或交班；不宣称所有观众必然读出同一过去。T2VA 无真实素材、无特效、无音乐，不为十领域研究强行全部加载。12 秒和动作可执行性仍待实际模型；文字并未验证人手接触或眼神。

### 真实程序与可复验范围

Python 3.13.5；本地已存在的 check_h3_prompt.py Blob `70def59d3f54f26ba28796e4e8443038dd0156da` 与本轮远端固定树核对。原始 O01 A 本地 Blob `957065a1bb90120ca0a673bfd714b802cf878159` 与原档一致；B `88ed20b012258b75c077b86578f411a137967ecc`；C `a8becef25ecee91b43fc9f244bd857ee55d07a10`；《交班》`19bc377920736981055f15ec58bb640e7809f5b1`。实际依次执行 `python check_h3_prompt.py <文件> --mode t2va --duration <10或12> --asset-counts '{"Picture":0,"Video":0,"Audio":0}'`，四次均退出 0、1 段 3 字段 2 镜。正文含字段名，以 Python len(strip()) 与 split() 计；《交班》1513 字符、267 个空白分词。未更改程序，不重跑无关 57 项测试。没有独立写词模型、加载路径/实际 token 及视频数据；不把同一执行者手工比较包装成独立实验或生成效果结论。

## 跨题材原创导演文字验证（2026-12-01）

基线 `cfd547a19d672b08676e50f0c6fe2e44ef0c6c92`。本轮响应用户继续提升实际作品质量的要求，由当前执行者自拟三个独立任务，以现有 L2 和 L1/L2 任务边界进行导演设计并从实际 H3 正文倒查。三例最终均按 L2 保留四阶段：第一例复杂交互与特效，第二例双人对白/切镜，第三例精确遮挡视差与光学连续性。没有真实素材，不伪造引用。创意、时长、画幅、对白为本轮主动设计而非用户给定；不替换固定 R07 或其他回归。实际读场面与 H3 入口、统一计划、格式、成稿筛选、空间/走位/摄影、动作/巨构/特效、真人表演、光色/材质/美术、声音及终审相关章节；官方基础指南 Blob 40cf586a634d677d6b7107b367cf0ec9621be728（4.4–4.7）。不再做重复外部研究。以下秒拍为导演排期，不代表 H3 精确帧控制。

### 潮线·反制：力量转折的独立候选

第一阶段：以12秒、两镜、写实宽幅作独立高潮试写，非原30秒方案的可无缝替换段。旧缺口、完整系缆柱、南水北岸和西侧观察位置保留；新机甲的门架肩梁、偏置米白传感舱、宽右板/窄左臂与巨兽低矮双背脊、宽蹼前肢形成区别。可选快速环绕以制造冲击或固定低位把承重、接触和姿态变化作为看点；选后者，再切宽景交代脱离。代价是少了机位动感，换取接触读法；不强加第二次破损。

第二阶段时间计划（每一项为一秒窗口）：
0–1 同侧低位建立机甲、兽、岸缘旧缺口及远景；1–2 生物由浅水支撑向前发力；2–3 左肩触右板、沉湿接触声；3–4 机体两脚着完好陆地、屈膝后倾；4–5 板肩持续接触、局部水花不遮触点；5–6 机械负荷声渐强；6–7 重心回到支撑区域并开始伸膝；7–8 同侧宽景切入，接触持续、机体恢复直立；8–9 右臂推离，生物前足退向南侧；9–10 双方脱开、大体积水体排开、小飞沫回落；10–11 机甲停止前倾、护板半低，水波延续；11–12 生物朝东南转向、旧缺口和系缆柱保持。声音以接触、负荷、退离三个强弱节点交接，无音乐或人声。

第三阶段中文执行：西侧固定低位中远景，北侧陆坪上的氧化铁红救援机体面对南侧低伏两栖巨兽；门架肩梁、偏置米白传感舱、宽弧右臂护板与窄左臂；巨兽扁楔头、橄榄灰双低脊、宽蹼前足与长鳍尾。保留系缆柱以西白灰楔缺、远防浪闸门和两吊机、阴天西北柔光。巨兽由浅水支撑向前，左肩压住右板，机体膝屈、躯干后倾，双脚仍在完好陆坪；保持触点可读，湿沉撞声及液压低鸣。机体重心回稳并开始伸膝；7秒硬切同侧宽景，从仍接触的回稳姿态接起，右臂伸展使生物向南退开，前足排水、肩板脱离；飞沫回落、大波向外，机械声弱下。机甲不再前倾，右板半低，生物朝东南转身，旧缺口不再扩大，风浪延续。无配乐。

第四阶段实际 1160：

```text
[SHOT_START]
### Video_001
**标题**: 潮线·反制
**时长**: 12 秒
**景别**: 低位中远景、大全景
**运镜**: 两个固定机位，同侧硬切
**角色**: 港口救援机甲、巨型两栖生物
**场景**: 阴天港口、受损堤岸与浅水平台
**道具**: 机甲右臂护板、系缆柱、远处防浪闸门
**动作描述**: 巨兽压迫护板，机甲承重后重新站稳并推离巨兽；双方脱开，巨兽转向深水。
**氛围光影**: 阴天自然光、冷灰海水与氧化铁红机甲

===H3_PROMPT===
integrated_multimodal_description: [Shot 1] Photorealistic cinematic CG, widescreen. From a stationary low western viewpoint, a medium-wide two-subject frame shows a colossal rust-red harbor rescue mech on the northern loading yard, facing a low-slung amphibious creature in the southern basin. A gate-shaped shoulder frame arches over the mech's offset ivory sensor cabin; its broad curved right forearm plate contrasts with a narrow left arm. The creature has a flattened wedge-shaped head, paired low olive-gray dorsal ridges, wide webbed forefeet and a long finned tail. Its left shoulder faces the raised plate. The intact mooring bollard and the existing pale wedge-shaped break immediately west of it remain visible at the quay edge. A distant curved floodgate and two cargo cranes anchor the scale. Under soft northwest daylight, the creature drives forward from its submerged footing. Its flexible left shoulder presses against the rigid right plate with a heavy wet thud. The mech yields toward the yard; both feet stay planted on sound concrete as its knees bend and its torso leans back. The plate stays against the shoulder; the contact remains visible above the local spray. With a rising hydraulic groan, the mech shifts its torso back over its feet and begins extending its knees. [Shot 2] At 00:07.000, the camera cuts to a static wider view from the same western side. The plate is still against the shoulder and the mech is recovering its upright stance. It extends its right arm, driving the creature a short distance southward. The creature's forefeet retreat across the shallow platform, displacing a broad surge of water; its shoulder separates from the plate. Fine spray falls back while larger ripples travel outward. The mech stops advancing, lowers the plate halfway and stays on the yard. The creature turns its head and body toward deeper water to the southeast. The pale wedge-shaped break remains unchanged beside the same intact bollard.
overall_soundscape: Coastal wind and water against concrete continue beneath the action. A single wet contact thud gives way to rising mechanical strain; the groan subsides as the plate separates, leaving heavy displaced water and the receding wash.
non_diegetic_music: N/A

===SCENE_INSTRUCTION===
{"slots":[]}

===VIDEO_INSTRUCTION===
{"slots":[]}

===AUDIO_INSTRUCTION===
{"slots":[]}
[SHOT_END]
```

语义反查：接点前后承托和接触未重播，肩板脱开后不继续出现持续摩擦；地标可辨，旧损伤与完好系缆柱并存；局部小水花和广域波浪不同层。低位是否真的能同时看清支撑、肩板及地标，仍须实际分镜/视频确认；12秒内回稳与转身能否自然完成待测。未声称力学仿真。当前段不自动适配原10秒段界，若回归整片需同步修订其他段的身份、时长和接点。

### 门槛：克制的对白与潜台词

第一阶段：12秒、竖屏、双人两镜，父亲希望多送一段、成年女儿请他留在门口。自拟两句锁定原文「爸，别送了。」「好，到了说一声。」比较直接拍父女特写对切与以共同门槛保留距离关系的双人构图；选后者，末尾通过脚步的停与走体现接受，不靠泪水或配乐说明。门打开贴室内墙，父亲在内侧、女儿在外侧，走廊可通行；两机位同侧。女儿右手持帆布旅行袋不换手。

第二阶段：0–1 门口双人中景与室内暖/走廊冷光；1–2 父亲起小步；2–3 女儿回身；3–4 女儿说原句；4–5 父亲停于门内、闭唇听；5–6 双方视线停留；6–7 同侧切较近双人景，父亲轻点头；7–9 父亲说原句，女儿闭唇听（实际语速与停顿待验证）；9–10 女儿短笑并转向走廊；10–11 右手持原袋向右走出；11–12 父亲仍在门内、目送、脚步渐弱、门开。台词句间不重叠，不跨切点。普通说话的时间为估计，不是音频实测。

第三阶段中文执行：写实真人竖幅，侧面固定双人中景；父亲穿炭灰针织衫位于门内左，成年女儿浅蓝外套在门槛外右、右手持帆布旅行袋。室内暖光与走廊窗冷晨光；门靠室内墙打开，不阻断路径。父亲刚向门口迈小步，女儿回身以自然温和声音 S1 说「爸，别送了。」父亲停下，双脚仍在门内，闭唇听；她等、望他、袋仍在右手。6秒同侧硬切较近双人景保门框和两张脸，父亲轻点头，低略粗的 S2 轻声说「好，到了说一声。」女儿闭唇听，短笑、转向走廊右侧走出，原袋随右手轻摆；父亲不跟，眼神随她、门仍开。室内走廊底声、转身衣料和渐远脚步，无配乐。

第四阶段实际 1160：

```text
[SHOT_START]
### Video_001
**标题**: 门槛
**时长**: 12 秒
**景别**: 双人中景、双人较近景
**运镜**: 固定机位，同侧硬切
**角色**: 父亲、成年女儿
**场景**: 清晨的公寓门口与走廊
**道具**: 帆布旅行袋、门框
**动作描述**: 父亲想送女儿，听到她婉拒后停在门槛内，回应并目送她离开。
**氛围光影**: 室内柔暖光、走廊冷色自然光，克制写实

===H3_PROMPT===
integrated_multimodal_description: [Shot 1] Naturalistic live-action, vertical medium two-shot from the side of an open apartment doorway. An older father in a charcoal knit sweater stands inside, on the left; his adult daughter in a pale blue coat holds a canvas travel bag in her right hand just outside the threshold, on the right. Soft warm interior light reaches the father's face while cooler morning light from the corridor window shapes the daughter's coat. The door remains open against the interior wall, leaving the passage clear. The father starts a small step toward the doorway. His daughter turns back toward him and, with a gentle, matter-of-fact voice (S1), says: <d>[Chinese] 爸，别送了。</d> He stops with both feet still inside the apartment, his lips closed as he listens. She waits, looking directly at him, the bag hanging at her right side. [Shot 2] At 00:06.000, the camera cuts to a closer two-shot from the same side, retaining the doorway between them and both faces. The father (S2), with a low, slightly rough voice, gives a small nod and says softly: <d>[Chinese] 好，到了说一声。</d> The daughter listens with closed lips, then offers a brief smile. She turns toward the corridor and walks out to the right, the same bag swinging lightly from her right hand. The father remains inside the threshold, following her with his eyes rather than his feet. He keeps the door open as her footsteps recede. The frame holds his still face against the softly lit doorway.
overall_soundscape: Quiet apartment and corridor ambience, a soft clothing rustle at the turn, followed by the daughter's receding footsteps. The indoor room tone remains after she leaves.
non_diegetic_music: N/A

===SCENE_INSTRUCTION===
{"slots":[]}

===VIDEO_INSTRUCTION===
{"slots":[]}

===AUDIO_INSTRUCTION===
{"slots":[]}
[SHOT_END]
```

语义反查：两说话人第一次出现的音色/身份、各自原台词、听者闭唇、独立切点与袋归属明示，父亲始终留在门内。实际对白时长、嘴型、听者反应、门框与步态均待视频。镜头停留时不强制哭泣或多余动作。没有观众测试，不能断言必然读出亲情潜台词。

### 折光：静物、视差和材质的视觉主导

第一阶段：10秒、竖屏、一镜，原创无品牌香水广告，不承诺真实商品外观、无品牌文字。斜肩厚透明玻璃、磨砂底带、琥珀液面与低矮哑黑圆柱盖形成具体可记形状。比较旋转产品/移动灯光的展示与固定产品通过前景遮挡产生揭示；选后者以保持产品形体和单一摄影主线。冷软光和后方暖窄光均固定，前景磨砂板不接触产品。避免无因水滴、液面晃动、粒子、爆炸、突然形变。

第二阶段：0–1 瓶被前景磨砂板遮成琥珀色模糊形，建立暖光透射和左冷软光；1–2 机位缓慢向右横移；2–3 近板边向左更快移出；3–4 瓶的右侧边缘先露；4–5 斜肩与瓶盖变得清晰；5–6 玻璃主体继续显露，石台暖色斑稳定；6–7 反光随视角变化，实体不动；7–8 机位减速停稳，瓶完整露出、前景板留左缘；8–9 完整产品定构图；9–10 保持构图，稀疏拨奏声渐弱。计划最后两秒固定，音乐原创听感设计，不绑定实际音轨。

第三阶段中文执行：竖幅产品近景，浅灰石台上同一无品牌厚透明矩形瓶，单斜肩、磨砂底带、平琥珀液面与矮哑黑圆柱盖。近处竖立独立磨砂玻璃板初始遮住瓶的大半，轮廓为琥珀模糊色块。固定后暖窄光透过瓶内液体在瓶旁石台形成暖光斑；固定左冷软光勾边和瓶盖。摄影机沿台前缓慢向右横移、保持瓶为主体，近板右缘在画框向左移动更快，由右到左揭示产品。瓶不转不移、形体液面盖子保持，反射随视角改变、石台上的透射光斑受固定照明约束。末尾停稳，整瓶入画、磨砂板在左缘，停两秒，无文字。安静影棚底声，稀疏玻璃质感拨奏和持续低音床作非现场配乐，末尾渐弱。

第四阶段实际 1160：

```text
[SHOT_START]
### Video_001
**标题**: 折光
**时长**: 10 秒
**景别**: 产品近景
**运镜**: 单镜缓慢横移，末尾停稳
**角色**: 无人物
**场景**: 极简石材影棚
**道具**: 无品牌香水瓶、浅灰石台、前景竖立磨砂玻璃板
**动作描述**: 摄影机沿石台横移，从磨砂玻璃边缘逐渐揭示静止的香水瓶，最后停留在完整产品构图。
**氛围光影**: 冷灰与琥珀色，精确克制的产品照明

===H3_PROMPT===
integrated_multimodal_description: [Shot 1] High-end photorealistic product cinematography, vertical close framing. A single unbranded perfume bottle stands motionless on a pale gray limestone plinth. Its thick transparent rectangular glass body has one slanted shoulder, a narrow frosted band around the base, a level amber liquid line and a low cylindrical matte black cap. A tall translucent frosted-glass panel stands nearer the camera, initially overlapping the bottle in the frame, physically separate from it. At first the panel veils most of the bottle into a soft amber shape. A narrow warm beam from behind the bottle passes through the liquid and casts a small amber patch onto the stone beside its base; a large soft cool source from the left defines the glass edges and the cap. The camera trucks slowly to its right along the front of the plinth, keeping the bottle as its subject. The nearer panel edge slides leftward across the frame faster than the bottle and uncovers it from right to left as its right edge moves left. The actual bottle stays upright in the same position and retains its shape, fill level and cap. As the viewing angle changes, reflections travel naturally across its beveled glass edges while the transmitted amber patch remains attached to the fixed illumination and stone surface. The camera eases to a stop with the entire bottle clearly framed, the amber patch beside it and the frosted panel at the left edge. Hold this clean composition for the final two seconds. No visible lettering.
overall_soundscape: A quiet studio ambience with no handling sounds or speech.
non_diegetic_music: A few soft, widely spaced plucked glass-like notes over a sustained low tonal bed, fading gently during the final hold.

===SCENE_INSTRUCTION===
{"slots":[]}

===VIDEO_INSTRUCTION===
{"slots":[]}

===AUDIO_INSTRUCTION===
{"slots":[]}
[SHOT_END]
```

语义反查：实际横移而非摇摄或瓶自转；近板右缘向左揭示的相对视差有明确初末构图，固定透射区域和随视点变化的反光区分；无角色和假素材。是否存在合适视角、真实光斑和干净边缘，只能由光学布置/实际输出确认，不能凭文字宣称渲染或测量已完成。最终两秒停留由自然语句表达，不添加切镜标记。

### 实际测试与本轮决定

本地 Python 3.13.5，check_h3_prompt.py 文件经 git hash-object 核对为 `70def59d3f54f26ba28796e4e8443038dd0156da`，与基线树一致。每个实际文本含末尾换行，执行 `python check_h3_prompt.py <文件> --mode t2va --duration <12或10> --asset-counts '{"Picture":0,"Video":0,"Audio":0}'`。

| 实际样本 | Blob | 程序结果 | 正文字符 / 空白分词 |
| --- | --- | --- | --- |
| 潮线·反制 | 21f8a2f7489b5c2ef38b897d4f61cb09fcb89583 | 退出0，1段3字段2镜 | 2243 / 351 |
| 门槛 | 0f1e713eacc9cf5a1053672e0a080a21f71ddf27 | 退出0，1段3字段2镜 | 1691 / 274 |
| 折光 | bb95803a03ab370452fb7bd8cf88d7f74b1f98ba | 退出0，1段3字段1镜 | 1748 / 283 |

计量只针对实际 H3 三字段正文（strip 后），不是 token 或速度。初稿自审把《潮线》片尾的破损/完好混合措辞改为明确旧缺口不变，把《折光》磨砂板初始位置改为画框内重叠并明确右缘的揭示方向，再实际执行上述三次 CLI；未声称运行初稿反例。它们是普通导演语义修订，已有空间、状态及有效信息规则足以定位，尚无证据说明要改生产 Skill。用户未要求本轮视觉输出，未生成图像或视频、未绑定参考、未独立审美盲测或执行 57 项旧测试；本轮是当前执行者的实际创作和格式/语义核对，而非正式独立 Agent 回归或 H3 质量改善统计。真实样片可用时优先验证承重/遮挡、两句口型和产品光学一致性；不为测试新题材强制扩大专项或执行流程。
