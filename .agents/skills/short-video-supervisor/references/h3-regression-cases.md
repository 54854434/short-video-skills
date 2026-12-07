# H3 固定回归任务与验收 v1

仅在维护技能、用户要求测试、反复偏差或比较版本时读取。不进入每次普通创作上下文，不发送给视频模型。以下为原创合成测试任务，不是已生成的样片或性能报告。目的：先验证技能路由及最终文字，再以相同本机条件验证成片。不得把格式通过、人工读稿通过或案例清单存在等同于模型质量提升。

| 板块 | 内容与跳转 |
| --- | --- |
| 25 项固定回归矩阵（`S01`–`T04`） | [第一批](#第一批优先回归任务) · [第二批](#第二批专项任务) · [第三批](#第三批视觉专项任务) · [第四批](#第四批生产美术与构图专项) · [第五批](#第五批材质与特效专项) |
| 基线与 2026-12-06 新回归 | [两组可试拍 T2VA 对照](#两组可直接试拍的-t2va-对照正文) · [单镜细节覆盖](#单镜细节覆盖) · [原生关键帧与 1160 槽位](#原生关键帧交付与-1160-槽位绑定回归) · [T2VA 质感升级对比](#t2va-提示词质感与声画密度升级回归2026-12-06) |
| 纵向与多题材完整样例档案 | 已拆出至[2026-12 纵向回归档案](h3-regression-archive-2026-12.md)（`O01/V04`、`Ref2VA` 合成修订、`R03/R07`、`研究转写`、《潮线》《门槛》《折光》） |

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

## 原生关键帧交付与 1160 槽位绑定回归

以下只用于维护回归测试（E3 文字与结构检查，无真实模型生成，不替代 E4 成片；P01 纸袋交接设置与记录卡保持不变）。

### 同输入对照：原生首尾帧 FL2VA 撑伞过渡

固定输入（原生首尾帧工作流，8 秒，竖屏）：我有首帧图（主角右手握着闭合黑伞站在银色单车旁）和尾帧图（撑开黑伞站在车旁），要可直接交给原生首尾帧工作流的 H3 正文。写清松开车把 → 举伞 → 向上推开伞柄，伞面弹开同时响起一次金属咔嗒声与伞布张开声，水珠滚落、听到雨打伞面，最后落到尾帧姿态。无对白、无配乐。

**改前问题稿（按旧文档直觉产物）：** 因旧文档称常规生成默认套 1160 分段块、未在仓内列出 FL2VA 固定对齐句且将声画同步规则留在外页，容易产出如下无法直接交给原生 FL2VA 节点、声响未落入动作句的稿件；同时旧版检查器也因不支持 `--mode fl2va` 而无法校验：

```text
[SHOT_START]
### Video_001
**标题**: 雨中撑伞
**时长**: 8 秒
**景别**: 中景
**运镜**: 缓慢后拉
**角色**: 骑行女子
**场景**: 雨中街边
**道具**: 黑伞、银色自行车
**动作描述**: 女子举伞并撑开至尾帧姿态。
**氛围光影**: 阴雨自然光

===H3_PROMPT===
How the reference pictures align with the target video — <Picture 1> (from [Shot 1]) aligns with the 0.00-second mark of the target video; <Picture 2> (from [Shot 1]) aligns with the 8-second mark of the target video.
integrated_multimodal_description: [Shot 1] Live-action, cinematic, starting from Picture 1 beside a silver bicycle, a rain-soaked cyclist releases the handle, lifts the closed black umbrella, pushes the runner up to open the canopy, and settles into Picture 2 at the end.
overall_soundscape: Rain falls steadily on the pavement, with a sharp metallic click and soft canopy snap during the opening.
non_diegetic_music: N/A

===SCENE_INSTRUCTION===
{"slots":["角色:首帧","角色:尾帧"]}

===VIDEO_INSTRUCTION===
{"slots":[]}

===AUDIO_INSTRUCTION===
{"slots":[]}
[SHOT_END]
```

**改后可执行稿（按新入口与 `h3-formats.md` 交付）：** 去掉 1160 `[SHOT_START]` 外层直接输出原生正文；首行严格按官方 FL2VA 句式（`Picture 1/2` 无尖括号、`Shot 1` 无方括号、两位小数 `8.00`）并空一行；在 `[Shot 1]` 动作句内紧跟推滑套与伞面张开锚定同步拟音：

```text
How the reference pictures align with the target video — Picture 1 (from Shot 1) aligns with the 0.00-second mark of the target video; Picture 2 (from Shot 1) aligns with the 8.00-second mark of the target video.

integrated_multimodal_description: [Shot 1] Live-action, cinematic vertical medium shot, a rain-soaked cyclist begins in the pose, clothing, and framing established by Picture 1, holding a closed black umbrella beside a silver bicycle. The camera pulls out with small amplitude at slow speed as she releases the handlebar, lifts the umbrella above her shoulder, and pushes the runner upward until the lock engages with a sharp metallic click and the canopy snaps open with a taut cloth pop. Raindrops roll off the stretched fabric with steady pattering on the canopy as she steps beneath it, rotates the handle into the final angle, and settles into the exact stance, spacing, and composition established by Picture 2 at the end of the shot.

overall_soundscape: Rain falls steadily on the pavement and patters onto the opened umbrella canopy, with one sharp metallic click and soft fabric snap when the umbrella opens, plus faint water drips from the bicycle frame.

non_diegetic_music: N/A
```

| 检查项 | 改前稿 | 改后稿 |
| --- | --- | --- |
| 工作流封装 | 误套 1160 `[SHOT_START]`（1160 遇到图片会按 Ref2VA 编码，不执行原生首尾帧） | 直接输出原生对齐首行 + 空行 + 三字段正文；`--mode fl2va` 拒绝 1160 包装 |
| FL2VA 首行语法 | 误用 `<Picture 1>`、`[Shot 1]` 与 `8-second`，且缺首行后空行 | `Picture 1 (from Shot 1)` / `8.00-second` 完全对齐官方 `base-en.txt` 模板且空一行 |
| 声画同步触发 | 卡扣金属声与伞布张开声只写在 `overall_soundscape`，动作句无声音落点 | `[Shot 1]` 推开动作句内明确 `with a sharp metallic click`、`with a taut cloth pop` 与雨落伞面声 |
| 格式检查结果 | 旧检查器报 `invalid choice: 'fl2va'`；新检查器拦截其 1160 包装、括号与时长格式 | `check_h3_prompt.py --mode fl2va --duration 8 --asset-counts '{"Picture":2,"Video":0,"Audio":0}'` 退出 0 |

### 1160 Ref2VA 槽位错位与声景 `<d>` 反例

- **正例**：将 `h3-formats.md` 六字段 1160 样例的 `===SCENE_INSTRUCTION===` 保持为 `["角色:角色A","道具:道具A"]`（2 槽对应 `<Picture 1>`、`<Picture 2>`），`check_h3_prompt.py --mode ref2va --duration 10 --strict-reference-coverage` 退出 0。
- **反例（槽位错位）**：仅将 `===SCENE_INSTRUCTION===` 改为 `["角色:角色A"]`（少 1 个图槽而正文仍用 `<Picture 2>`），或正文使用 `<Video 1>`/`<Audio 1>` 而 `VIDEO_INSTRUCTION`/`AUDIO_INSTRUCTION` 为 `[]`，或向 `SCENE_INSTRUCTION` 填入 `视频:...`；改前退出 0 假通过，改后退出 2 拦截。
- **反例（声景误放 `<d>`）**：`overall_soundscape` 写入 `<d>...</d>` 或正文 `<d>` 缺少 `[Language]` 前缀；改前退出 0 漏报，改后退出 2 拦截。

## T2VA 提示词质感与声画密度升级回归（2026-12-06）

以下对比同输入下「结构合法但质地平庸」与「按新入口和 `shot-enhancement.md` 升级光影材质、副运动、物理表演、官方运镜与三层声画」的差值（E3 文字与格式检查，无真实模型生成，不替代 E4 成片；P01 设置与记录卡不变）。

固定输入（10 秒，横屏 16:9，纯文字 T2VA 交付本机 1160）：雨夜老茶室木门外屋檐下，穿深蓝羊毛大衣的女人收伞站在台阶边缘，从口袋摸出折叠便条看一眼后犹豫停住，轻敲木门两下，把手垂回衣袋等待开门。无对白，要克制的冷暖雨夜光影和极简配乐。

**改前平庸稿（语法能过检查，但画面和声音发干）：** 用空泛质量词代替具体光位与材质对比、未区分物理推近与焦距缩放、情绪停在抽象形容词、缺副运动、把敲门声只丢进 `overall_soundscape`，且配乐写成抽象情绪标签：

```text
[SHOT_START]
### Video_001
**标题**: 雨夜敲门
**时长**: 10 秒
**景别**: 中景
**运镜**: 缓慢推进
**角色**: 女子
**场景**: 雨夜老茶室门口
**道具**: 折叠便条、雨伞、木门
**动作描述**: 女子收伞看便条后犹豫敲门。
**氛围光影**: 电影感雨夜冷暖光对比，气氛压抑克制

===H3_PROMPT===
integrated_multimodal_description: [Shot 1] Live-action, cinematic, dramatic atmosphere, a medium shot of a woman in a navy wool coat holding a folded umbrella outside an old wooden tea-house door at night in the rain. Slow zoom in as she takes a folded note from her pocket, reads it looking tense and hesitant, gently knocks on the door twice, then drops her hand back down and waits nervously.
overall_soundscape: Rain sounds, footsteps, and two soft knocks on the wooden door.
non_diegetic_music: Melancholic and tense cinematic soundtrack matching the quiet night.

===SCENE_INSTRUCTION===
{"slots":[]}

===VIDEO_INSTRUCTION===
{"slots":[]}

===AUDIO_INSTRUCTION===
{"slots":[]}
[SHOT_END]
```

**改后高质感可执行稿（按优化后 `SKILL.md` 与 `shot-enhancement.md` 生成）：** 以冷天雨夜斜光 vs 室内透窗暖光和三种可辨材质取代空词，用官方 `Push In + small amplitude + slow speed` 结合前景檐柱纵深视差，将犹豫写成呼吸、拇指压折痕、指节悬停，加衣袖抖落水滴与伞布贴腿的副运动，把两声干燥木门敲击写回 `[Shot 1]` 触发点，配乐改写为具体乐器奏法/速度/动态弧：

```text
[SHOT_START]
### Video_001
**标题**: 雨夜敲门
**时长**: 10 秒
**景别**: 中近景
**运镜**: 穿过前景檐柱缓慢小幅物理推近
**角色**: 女子
**场景**: 雨夜老茶室门廊
**道具**: 折叠便条、收拢黑伞、老旧木门
**动作描述**: 女子在檐下定神查看潮湿便条，犹豫片刻后轻敲两下木门并收手等待。
**氛围光影**: 雨夜街灯冷蓝天光勾出湿石阶与大衣暗部轮廓，门楣磨砂窗透出微弱暖黄光落在前胸与手指

===H3_PROMPT===
integrated_multimodal_description: [Shot 1] Live-action medium shot in a horizontal frame under cold blue wet-night streetlight from the alley behind, balanced by dim warm amber light seeping through frosted glass panels in the weathered dark-timber tea-house door. A woman in a matte navy wool coat stands just inside the dry porch edge, rain beading along her collar and sleeves while wet stone glistening at her boots separates foreground shadow from the doorway. The camera starts slightly past a rain-streaked wooden porch post in soft foreground blur and pushes in with small amplitude at slow speed toward her upper body as depth of field narrows cleanly onto her hands and face.

She shakes droplets from her sleeve, lets the closed black umbrella rest steadily against her calf, and pulls a damp folded paper note from her coat pocket. Faint breath mist fades in front of her as her thumb presses along the crease once, eyes dropping to the paper then lifting toward the timber door while her jaw tightens slightly. Her right hand rises, hovers an inch from the wood for a quiet beat, and delivers two dry, hollow knocks on the door. Her hand slips cleanly back into her pocket as she keeps her lips closed, blinks once, and waits while the warm amber spill behind the frosted glass holds steady over the worn wood grain.

overall_soundscape: Steady night rain patters on clay awning tiles and splashes softly against the wet stone step just outside the porch, accompanied by low quiet night air underneath. When she settles her coat and knocks, faint wool fabric rustle precedes two crisp dry knocks on solid wood followed by stillness.

non_diegetic_music: Sparse low-register piano notes at a slow tempo enter softly as she opens the note, joined by one quiet sustained muted cello tone after her hand returns to her pocket before fading cleanly.

===SCENE_INSTRUCTION===
{"slots":[]}

===VIDEO_INSTRUCTION===
{"slots":[]}

===AUDIO_INSTRUCTION===
{"slots":[]}
[SHOT_END]
```

| 提示词维度 | 改前平庸稿 | 改后可执行稿 |
| --- | --- | --- |
| 空词清理 vs 光影材质 | 依赖 `cinematic`、`dramatic atmosphere`，无光向与材质反差 | 明确街灯冷蓝逆侧光 vs 门楣磨砂暖光；写清 `matte navy wool`、`wet stone`、`weathered dark-timber` 三类反光与吸光响应 |
| 运镜与景深纵深 | 写 `Slow zoom in`（与中文 `缓慢推进` 物理移动打架且无视差） | 改用官方 `pushes in with small amplitude at slow speed`，并加入前景虚化雨痕木柱穿出与焦点收缩到手指及面部 |
| 物理表演与副运动 | `looks tense and hesitant`、`waits nervously` 抽象情绪形容词 | 化为水珠从衣袖抖落、伞布贴稳小腿、呼吸微雾、拇指压折痕、指节悬停一拍、闭唇轻眨眼 |
| 声画与配乐具体化 | 敲门仅在 `overall_soundscape`，配乐写空词 `Melancholic and tense soundtrack` | `[Shot 1]` 动作句明确 `two dry, hollow knocks on the wood`；`overall_soundscape` 为 2 句雨檐/石阶空间分层；`non_diegetic_music` 写明钢琴低音区节奏、哑音大提琴落点与渐弱，且不含情绪标签 |
| 静态格式校验 | `check_h3_prompt.py --mode t2va --duration 10` 退出 0（仅证明语法外壳合规；`integrated_multimodal_description` 仅 65 空白分词、三字段合计 88 词） | `check_h3_prompt.py --mode t2va --duration 10 --asset-counts '{"Picture":0,"Video":0,"Audio":0}'` 退出 0；`integrated_multimodal_description` 为 224 空白分词（三字段合计 309 词），落入基础模式 150–300 词细腻区间（E4 实拍观感未测） |

