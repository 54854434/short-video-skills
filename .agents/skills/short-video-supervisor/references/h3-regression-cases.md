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

沿用第一批的测试入口、时长及无参考输入条件，另记以下三个任务，不覆盖原 8 个案例。以下只有固定用户输入及验收项，A/B 实际正文和样片仍待建立。均为纯文字方案，不要求白模。

| ID / 能力 | 固定用户输入 | 必须保留及检查证据 | 常见失败 |
| --- | --- | --- | --- |
| M01 动作收势 | 一位成年女性右手提着布袋，在开阔室内向椅子走两步并停在椅子旁，布袋轻轻摆动后静止。固定全身，一镜到底，无对白。 | 两次迈步与支撑、自然减速、人物最终站稳、袋仍由右手握持，余摆逐渐消失 | 滑行、突然冻结、袋脱手、机械循环 |
| O01 道具恒存 | 两位成年人站在桌边，A 右手拿着一个白色陶瓷杯，B 左手接杯，A 放手；随后切中景看 B 将同一只杯子放在桌上，两镜，无对白。 | 先接手后放手，物件数始终为一，杯口与轮廓合理，最终由桌面承托，接触声相容 | 杯子复制、融合、换手、悬空、重复交接 |
| P01 手持 POV | 伴侣站在商店陈列架前，成年女性将一个小纸袋递给拍摄者。拍摄者右手持手机后摄，左手入画接袋，画面轻微下倾拍到交接后回到她脸上。全程连续第一人称，不露脸，无对白。 | 拍摄者位置、左手来源和右手持机状态合理；纸袋交接、机位起落与表演相容；无第三人称切镜 | 多余手、机位飞离身体、手机出现在自身摄录画面、道具消失 |

M01 检查速度和余势，O01 检查实体及支撑，P01 检查摄录者与画内关系。A/B 保持同一原始事件和机位约束，只补本次研究的控制信息；每次同时回归一项既有案例。没有视频或声音证据时不评成片通过。

## 第三批视觉专项任务

沿用第一批纯 T2VA 条件，下面不锁定具体设计路线（导演可在用户权限内选择），评估同一用户目标的类别、形体、结构和视觉一致性。测试输入和必要结果固定，具体候选正文及实际样片另记，均待本机试拍。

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