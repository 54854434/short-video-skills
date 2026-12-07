# 视频技法研究记录

按问题和适用的工作流查找。记录使用「公开证据」「待本机复验」「已采用」「已撤回」。公开证据可来自官方规范、作者公开实验或成片观察，具体注明来源和看过的范围。方法在本机得到一次可比结果时，把依赖条件和结果补入原条目。转成默认写法时按[采纳条件](research-and-update.md#把发现更新进技能)补复验和实际更新位置。

新增记录写下日期、问题、适用入口和设置、来源及定位、看见或听见了什么、本机试法和通过条件、当前状态。能对照时记样片标识、时间码、原本通过的项目及新结果。看不到关键画面或听不到音轨的项目记「无法判断」。模型或本机工作流更新时，优先复查依赖该版本的结论。

## 快速导航索引（按主题跳转）

| 主题域 | 收录条目（按需读对应锚点，勿全文扫读） |
| --- | --- |
| H3 格式、直达写词与生产调度 | [H3 提示词编译、素材预检与语义终审](#h3-提示词编译素材预检与语义终审) · [WenWu 镜头观察、表演肌理、全片视听与生产调度](#wenwu-镜头观察表演肌理全片视听与生产调度) · [Prompt Standardizer](#prompt-standardizer低歧义微事件与视频逆向重建) · [2026-12-06 直达写词质感与运镜声画](#h3-直达写词质感官方运镜词表与三层立体声对齐2026-12-06) |
| 角色、美术、材质与空间 | [通用角色造型与视觉审美](#通用角色造型巨构生物与视觉审美) · [生产美术、动态构图与色彩脚本](#生产美术动态构图服装与色彩脚本) · [材质、毛发、天气及特效](#材质表面毛发织物天气及特效融合) · [衣发饰品重叠运动](#衣发饰品与服饰附属物的重叠运动及接触2026-12-02) · [场景纵深分层与焦点交接](#场景纵深分层摄影路径与焦点交接2026-12-02) · [空间连续性与摄影调度](#文生视频空间连续性与摄影因果调度) |
| 动作、表演与摄影试法 | [动作速度、物件恒存与摄录](#动作速度物件恒存与真实摄录行为) · [单次冲击、反作用与受力链](#单次冲击反作用与受力链2026-12-02) · [表演主姿态与节奏层次](#角色表演的主姿态节奏层次与可读性2026-12-02) · [甩镜 / 环绕 / 微表情 / 分段接点排查](#甩镜停在原对象或运动太小) |
| 声音、配乐与故障定位 | [Foley 视听因果](#prompt-workbench-属性覆盖与-foley-视听因果) · [听觉视点与声音叙事](#听觉视点与声音叙事2026-12-01) · [配乐主题发展](#电影配乐主题发展声画同步与无参考音频2026-12-02) · [配音表演与 ADR](#配音表演声音身份与-adr2026-12-02) · [声音透视、音效与角色声音](#声音透视原创音效与混音2026-12-02) |
| 大型历史对照档案（2026-12-01..02） | [六专业与十领域上下文负荷研究](#六专业综合导演表现力研究2026-12-01) · [无参考布景 / 多人 / 复杂部件对照](#无参考图的布景重建与反向机位对照2026-12-02) |

## H3 提示词编译、素材预检与语义终审

- **来源核对，2026-12-01。** 阅读 [minimax-h3-opencode-skills 的总导演](https://github.com/unknowlei/minimax-h3-opencode-skills/blob/main/skills/minimax-h3-creative-director/SKILL.md)、[多镜规划器](https://github.com/unknowlei/minimax-h3-opencode-skills/blob/main/skills/minimax-h3-multishot-planner/SKILL.md)、[审查清单](https://github.com/unknowlei/minimax-h3-opencode-skills/blob/main/skills/minimax-h3-prompt-reviewer/references/validation-checklist.md)、[参考规则](https://github.com/unknowlei/minimax-h3-opencode-skills/blob/main/skills/minimax-h3-reference-video-prompt/references/reference-rules.md) 和 [验证脚本](https://github.com/unknowlei/minimax-h3-opencode-skills/blob/main/tests/validate-skills.ps1)，并与 [MiniMax 官方全参考格式](https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/h3-prompt-writing/references/ref-en.txt) 对照。对方的核心贡献是流程门槛、镜头状态交接、模式及语义清单。其 PowerShell 脚本检查文件结构、字符串约束与 JSON 测试样本，并未运行 AI 路由或视频生成，不能证明其提示词提升成片质量。
- **已采用的工作流程，非成片效果结论。** 本仓库继续用自动导演、四阶段成稿和一轮终审；吸收内部状态记录、有效信息筛选、明确素材职责及语义冲突审查。落点：[提示词转换](../../video-scene-direction/references/prompt-enhancement.md)、[摄影调度](../../video-scene-direction/references/camera-and-cutting.md)、[H3 格式](../../h3-visual-prompting/references/h3-formats.md)、[终审规则](../../short-video-supervisor/references/review-loop.md)。不移植强制五选项、十秒即询问多镜、逐镜六问、强制双语，也不移植仅凭图像用途判定纯首尾帧模式的绝对规则。在线产品限制不直接适用于 1160。
- **已通过的确定性测试。** 保持检查器原有默认行为，新增可选的实际素材计数与正文长度检查；使用与仓库原始检查器 blob 一致的本地副本修改并运行 10 项 Python unittest，全部通过。提交前核对候选代码和测试文件的 Git blob SHA 与本地测试一致。测试文件位于 h3-visual-prompting/scripts/test_check_h3_prompt.py，未测试模型推理、真实工作流接线或 AI 路由。
- **待本机复验。** 去冗余可能减少冲突，但也可能弱化少数需要重复强调的要求；弧移加跟摇与固定的前后景证据可能改善运镜可读性，也可能增加指令负荷。语义审查能找出文字矛盾，不保证模型执行。测试时分别改变一个变量，不同时压缩正文、换音乐、加视频参考和重编舞蹈。

| 候选 | 可行性与限制 | 配对复验 |
| --- | --- | --- |
| 去冗余与自然时序 | 文本可直接执行；不得删独有动作、原字、字段必需信息或跨镜继承 | A 为原正文，B 仅移除重复附录、合并同义句；锁定相同事件与所有生成设置 |
| 弧移与跟摇 | 摄影物理上可行，H3 幅度遵循未证实 | A/B 保持动作与构图，B 只补实际相机路径、跟摇和近远地标；看首中末帧，排除演员转身 |
| 独立动作与音乐参考 | 需要真实可用输入和对应工作流；文字不能代替运动引导 | 固定身份图和正文，分别测试加入动作视频、再单测音频输入；按实际接线确认音轨及编号 |
| 语义审查与格式回归 | 可在生成前定位冲突，自动化仅处理确定性边界 | 先用已知冲突例测试修订有无丢失锁定项；再生成必要的同参数对照样片 |

先选择舞蹈、对话、道具交接各一类原创短片；每类 A/B 至少用三组相同配对种子作为建议起点，记录完整正文、工作流、模型/LoRA、步数、分辨率、时长、素材与音轨。逐项记录通过/失败/无法判断、可见证据和时间码，分别统计必要事件通过率、首次偏差、镜头运动和声画同步。只有在配对结果和另一场同类镜头或独立配对种子复验中保留原有通过项并显示改善时，才将经验性写法提升为默认生成策略。没有样片时保持候选状态；不设臆测的提升百分比。

## WenWu 镜头观察、表演肌理、全片视听与生产调度

- **公开源码证据，2026-12-01。** 阅读 TFboy1/oh-my-minimaxh3-director 的 [WenWu 导演规则](https://github.com/TFboy1/oh-my-minimaxh3-director/blob/911266137075a0b9fabf6268dc1c91ae05138ad9/references/wenwu-director.md)、[分镜结构](https://github.com/TFboy1/oh-my-minimaxh3-director/blob/911266137075a0b9fabf6268dc1c91ae05138ad9/references/storyboard-schema.md)、[hybrid 示例](https://github.com/TFboy1/oh-my-minimaxh3-director/blob/911266137075a0b9fabf6268dc1c91ae05138ad9/references/hybrid-example.md)、[工作流路由](https://github.com/TFboy1/oh-my-minimaxh3-director/blob/911266137075a0b9fabf6268dc1c91ae05138ad9/references/workflow-routing.md)、构建/提交/监控/拼合源码和 [evals](https://github.com/TFboy1/oh-my-minimaxh3-director/blob/911266137075a0b9fabf6268dc1c91ae05138ad9/evals/evals.json)。核对的是写法、源代码与预期任务，不是实际运行结果或成片效果。
- **已采用导演设计流程，成片待复验。** 镜头观察任务与交接、按题材选择的表演动作链、全片视听签名及关键声音事件，分别融入[电影镜头](../../video-scene-direction/references/cinematic-shot-plan.md)、[真人表演](../../video-scene-direction/references/live-action-performance.md)、[美术](../../video-scene-direction/references/look-design.md)、[声音](../../video-scene-direction/references/music-and-sound.md)和[终审](../../short-video-supervisor/references/review-loop.md)。原有四阶段成稿、去冗余、用户明确的镜头结构、素材职责及官方格式优先。八条通道按题材选择，不额外展开；AU 只作为内部注释及试验候选。
- **不采纳的规则。** 上游 hybrid 增加 constraints:，无参考示例仍用六字段，第二独立 10 秒段出现全片累计 12.5/16.5 秒切点；retention_analysis 示例与官方保留关系职责不一致，并禁止上一段尾帧续接。这些规则不移植。固定镜头密度、高潮百分比、12 个声音槽、固定色数、ASL 标准差阈值仅属启发式，不作为艺术验收门槛。
- **工程接入方案已记录，调度器未实现。** 上游构建按 class_type 批量覆盖，参考图不足时重复末图；提交按段状态跳过，不足以证明改稿后任务正确重跑；剪映默认 0.3 秒叠化不适合所有接点。新增[批量生产接入与验收](h3-batch-production.md)，明确只读预检、实际绑定、单段验证、版本与恢复、真实剪辑时间线。未访问用户本机 1160、未执行外部脚本，不宣称兼容、幂等、出片或自动剪辑已验证。

| 待复验项 | 控制条件与 A/B 试法 | 判据 |
| --- | --- | --- |
| 观察任务驱动机位 | 固定人物、素材、时长、动作，B 只调整观察目标及相应机位/切点；若故事或舞步也改动则记新版基线 | 必要动作、揭示及反应读得清；关键肢体不出框，切后不重置 |
| 克制和余波 | 同一近景、触发和原台词，B 只补明确的克制/泄露或余波 | 刺激先于反应，表情自然，原台词和身份保留 |
| AU 注释 | A 为同一自然语言面部动作，B 仅附对应 AU，不改动作或强度 | 可见部位更准确且不生硬，身份、口型与连续性不退化；不推断内在情绪 |
| 视听签名 | 固定两段或更多相邻段的素材及动作，B 仅补必要的共同媒介/光色或声音基准，视觉和声音分别试 | 身份、材质、地标、光色或声轨连续，有意变化保留 |
| 声音与静默 | 固定画面、台词和音轨条件，B 仅改一项声音进入、停留或退出规则 | 实际试听可分辨目标声层、静默和声桥；时间以实片和剪辑核对 |

建议从三组配对种子开始，记录原始正文、素材、工作流、参数及实际时间码。必要事件逐项记录通过/失败/无法判断，主观审美另记；不可为新增技法牺牲原有通过项。按[采用条件](research-and-update.md#把发现更新进技能)复验后才能认定效果提升。生产自动化的模拟与真实 API 测试另见接入方案。

## Prompt Standardizer：低歧义、微事件与视频逆向重建

- **来源核对，2026-12-01。** 读取 [sengseng123/minimax-h3-prompt-standardizer](https://github.com/sengseng123/minimax-h3-prompt-standardizer) 的 README、SKILL.md（文件 blob 18aa5177d805cbf680a46b8e20a1f5b6e812dbce）和目录。公开技能明确支持可观察动作、低负荷、合理拆段、冲突主参考及原文对白保护；没有完整视频分析算法、测试脚本或 A/B 成片数据。作者介绍的参考视频拆解和 A/B 实测不能仅凭介绍认定效果；飞书资料、夸克附件及实际教学视频样片未核实。
- **采用与改造。** 借鉴完整微事件、低歧义与参考优先原则，分别写入[提示词转换](../../video-scene-direction/references/prompt-enhancement.md)、[H3 段边界](../../h3-visual-prompting/references/h3-formats.md)、[参考素材](../../h3-visual-prompting/references/reference-assets.md)和[终审](../../short-video-supervisor/references/review-loop.md)。新增[参考视频逆向导演](../../video-scene-direction/references/video-to-prompt.md)是本仓库独立设计，并非上游已实现的分析程序。区分观察、推断、不可判断和新设计；只绑定实际送模素材。保留现有四阶段、官方三/六字段、英文默认及 1160 封装，不移植通用中文输出模板、独立防错附录、绝对禁止未完成动作拆段或统一时长上限。
- **建设性原则。** 避免因外部技能增多而扩大每次任务的默认加载范围；按任务读取专长，已有规则优先链接，不为每个来源建立重复导演或审核角色。新增经验必须能指向实际模型正文中的控制信息、可观察验收项和可复验条件；文本设计通过与成片通过分开记录。暂不新增自动视频分析脚本，先确认实际媒体工具、文件类型和工作流输入，避免将场景检测候选当作切镜真值。

### 分离变量的对照设计（待本机执行）

| 实验 | A/B 唯一主要变化 | 其余控制及验收 |
| --- | --- | --- |
| 结构 | 原自然语言 vs 合规字段组织，同一语义 | 仅在入口允许两种输入且真实送模内容可核对时比较；不使用错格式制造优势。固定语言、事件、素材与参数 |
| 控制信息 | 模糊动作/机位 vs 明确方向、承重、触发与结果 | 固定目标事件、结构、语言、素材和设置；新增信息不改变原动作任务 |
| 语言 | 同一语义的中文 vs 英文 | 原对白及画内字不译；格式、引用和事件完全对齐 |
| 冗余 | 重复附录 vs 合并同义控制 | 不删独有信息、字段职责或跨镜必要状态 |
| 参考 | 文字动作 vs 实际接入的动作参考 | 保持其他输入和设置可比；若节点或模式也变化，只能归为组合方案而非纯参考变量 |
| 拆段 | 未完成接触处拆段 vs 自然稳定接点 | 保持目标总时长、动作和接剪预算；实测接点漂移、动作完整度及重复生成成本 |

每项先登记假设、原提示词、实际送模文本、输入资产和工作流版本/哈希、模型/LoRA、生成设置、后期及验收事件。建议从三组配对种子试验，比较随机顺序匿名样片（条件允许时），记录每次输出而非只选最好一条；统计关键事件通过/失败/无法判断、首次偏差、人工选片耗时或尝试数。小样本只作方向判断，不发布无定义的遵循率或提升百分比。仅当一个变化独立且同类复验成立时归因于该技法；多因素改动标为整套方案比较。参照[采用条件](research-and-update.md#把发现更新进技能)记录证据。

## Prompt Workbench 属性覆盖与 Foley 视听因果

- **来源核对，2026-12-01。** [Prompt Workbench v1.5.3](https://github.com/Overstar66/prompt-workbench/releases/tag/v1.5.3)（2026-11-12）及 [gen_mod.py](https://github.com/Overstar66/prompt-workbench/blob/v1.5.3/gen_mod.py)，blob 194a2908a56d209b8d3b9cac2e1cb1a6e744eb7c。_own_kinds 识别角色及全局已选外观类别以阻止旧默认值补全，但不保证显式的同类冲突标签互相消解。其多模型输出适配、WD14 置信阈值和属性锁定值得借鉴，不导入整套动漫标签、成人词库或安装脚本。
- **拟音与参考音轨依据。** [Sound Design and Foley Direction](https://github.com/calesthio/generative-media-skills/blob/main/skills/production/audio-craft/sound-design-foley/SKILL.md)（blob 390889a9e9a977639409baf0c4c5a4995c7af63a）支持按脚部/鞋履、地面、步态和声音优先级做 spotting；[Video-to-Audio Foley](https://github.com/calesthio/generative-media-skills/blob/main/skills/production/audio-craft/video-to-audio-foley/SKILL.md)（blob 988502db49097275279d64b2a0d5096896e9767b）支持视频音效候选、关键瞬态单独对帧及局部修复。MiniMax 官方 [Ref2VA 全参考格式](https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/h3-prompt-writing/references/ref-en.txt)（blob 7ae1b2d07d743fd2392258a96449be9e9e322d35，§2.4–2.5、§4.2）明确区分 *fully_copy*、*partially_copy*、*reference*、*weak_reference*，且视频文件含声音本身不会自动创建 Audio；只有实际使用的音轨才应绑定。已读取规则，未执行外部音频工具。
- **已采用设计流程，效果待复验。** [当前状态覆盖](../../h3-visual-prompting/references/reference-assets.md#当前状态覆盖与依赖更新)按角色/属性/时段避免旧设定回填，重新检查视觉接触、材质反馈和声音；[拟音与声学设计](../../video-scene-direction/references/foley-and-acoustic-design.md)包含声源、接触、声学、视点、混音及成片验收；在现有终审和逐事件审片中区分画面与声音，原有 H3 字段和 1160 封装不变。接触材质表为专业设计假设，并非测得的固定音色或声学参数。
- **用户报告的具体故障。** 玉足写真中人物赤足走在石板地上，却听到类似穿鞋的脚步声。当前仍无源片、实际音轨、完整送模文本、节点接线或参考音频，不能判断听到的是硬鞋跟、硬鞋底、旧音轨复用还是其他声层，也不能直接判定为 H3 模型故障。已在[拟音专项](../../video-scene-direction/references/foley-and-acoustic-design.md#赤足与石板脚步防止鞋声回填)补入石板正向声型、当前赤足状态、短促针对性排除项及音频引用检查。
- **候选后期。** [生产接入](h3-batch-production.md#可选的原生声音修复与独立拟音)记录画面锁定、局部音频替换及独立 V2A 预检。未安装音频模型，未验证显存、节点接线、时长、模型许可及分离质量。暂不创建结构化材质库程序，先用可复验事件积累数据。

| 试验 | 对照变化 | 主要判定 |
| --- | --- | --- |
| A/B1：石板声源明确化 | 同一赤足走石板画面任务，A 仅写泛称 footsteps on stone；B 明确当前赤足、干燥石板、skin-on-stone 轻拍/闷响及自然承重；固定视觉动作、机位、音乐和实际音频输入 | 是否仍出现鞋跟/鞋底声；正确足音是否保留，接触时序与次数是否相符 |
| A/B2：针对性排除 | 在 B 正文上只增加一句排除无来源硬鞋跟、硬鞋底咔嗒及橡胶吱声；不改其他内容 | 鞋声是否减少，是否错误地把正确足音一并消除 |
| A/B3：属性覆盖 | 同一身份参考，当前镜头明确赤足；A 保留确实存在的旧鞋属性，B 只修正该主体/时段的鞋袜状态及直接依赖声响。若旧稿无冲突，不人为制造错误 | 当前外观、接触及声音是否一致；其他角色和时间段不受影响 |
| A/B4：参考音轨继承 | 固定同一画面和正文，核对并分别比较未接入原音轨、实际 fully_copy，以及仅在确有需要时使用 reference 的条件；逐项记录真实节点接线 | 是否由复制/引用的旧鞋声造成；正文修改能否影响实际生成声，避免把音轨继承误判为提示词问题 |
| 泛化 | 分别测试赤脚/袜子/鞋与硬地/软地，另测试杯子落桌、衣料或门声；各任务单独建立配对基线 | 声音材质、时序、距离和数量；保留原有通过项 |
| 后期修复 | 固定同一实际已通过画面，比较原声与修复声；必要时保留同一对白和音乐 | 鞋声残留、接触瞬态、底声接缝、对白/音乐损伤及编辑成本 |

先用同一段可辨认的赤足石板步行画面建立配对样本，至少三组配对种子；A/B1、A/B2 分别只改变声源描述或排除句，A/B3 只修正确有的旧鞋状态，A/B4 只改变实际音轨接入方式。记录真实送模文本、参考素材、Audio 绑定/节点接线、模型/LoRA、设置和每次输出；标注每个落脚的画面接触帧、声响次数、瞬态及是否仍被听成鞋跟/鞋底。原生音频生成与后期替换分开测试。当前无源片和音轨，以上仍是可复验方案，不报告成功率或提升幅度。

## 文生视频空间连续性与摄影因果调度

- **公开来源，2026-12-01。** 阅读 snowfrost/skill-movie 的 [Screen-Geometry Contract 与 Shot-Pair Expectation Transaction](https://github.com/snowfrost/skill-movie/blob/main/cinematic-audiovisual-language/references/continuity-space-editing.md)（blob c8fd683feae62269fb0a37f0171f68f365fb450d）、[主镜反推](https://github.com/snowfrost/skill-movie/blob/main/master-shot-camera-planning/SKILL.md)（816ac5bf2badd64b321553f8dedaf81a5c5622cc）、[摄影跟随对象与固定场景](https://github.com/snowfrost/skill-movie/blob/main/cinematic-audiovisual-language/SKILL.md)（84cba40227e9769c51e8a870c489b0022d9c27e2）、[镜头信息递进](https://github.com/snowfrost/skill-movie/blob/main/shot-information-progression/SKILL.md)（e78d95a8c3a7e688d8ba6bc2474e239e0b16c572）及 [Editing and Montage](https://github.com/calesthio/generative-media-skills/blob/main/skills/production/post-production/editing-montage/SKILL.md)（eaaa3ffd5409d9ee2c2e37f4b57063f3d62fcf89）。来源提供导演及剪辑方法，不是 H3 对照实验。
- **用户反馈与采用。** 文生视频站位不合理、运镜不符合场景、切镜僵硬、场景突变；用户不熟悉白模。无故障样片及实际送模正文，根因未确认。新增[纯文字空间推演](../../video-scene-direction/references/spatial-continuity.md)，接入现有走位、摄影、主镜、四阶段成稿、终审与逐事件验收。导演内部完成同一场景记录、可达性推演、摄影跟随对象及线索回应。白模保留可选，不是默认交付前提。未采用固定主镜数、强制命名风格、固定机位属性变化数量、强制运镜或非官方字段。
- **待验证。** 固定场景契约可减少文字矛盾，但 H3 文本并不等于持久三维控制。通过相同模式、素材、语言、时长及生成设置测试下表；每项建议先用三组配对种子，记录全部输出及首个失败时间，不只挑最好样片。

| 实验 | A/B 主要变化 | 验收 |
| --- | --- | --- |
| 场景关系 | 原有场景描述 vs 同一地标、实位、通路及必要跨镜状态 | 人物可达、实位、家具与门窗重入画时是否一致；区分透视变化 |
| 运镜动机 | 原有路径 vs 相同目标动作下补跟随对象、触发及相容相对速度 | 是否出现预期视差和落幅，动作没有被相机遮挡；若改变完整路径则记导演方案比较 |
| 切镜交接 | 原有切点 vs 明确同一动作/视线及后镜回应 | 原动作、状态和方向连续，观众可理解下一镜；如果同时改镜数/结构，另记组合方案 |
| 空间复杂度 | 原多动作并发 vs 保住目标事件的简化站位/调度 | 必要事件完成率、首次位置漂移与重生成成本 |
| 重入画 | 固定地标一次描述 vs 仅在风险切点重申必要关系 | 场景结构和动态状态保留、无多余约束 |

对白、声音与外观均保持原任务；对比方案不人为制造矛盾作为基线。若另加实际参考图、尾帧或白模，须另开实验并核对模式及输入变化，不归因于纯文字策略。按[逐事件验收](../../short-video-supervisor/references/event-validation.md)记录通过/失败/无法判断，并在同类场面复验后按[采纳条件](research-and-update.md#把发现更新进技能)升级效果经验。

## 动作速度、物件恒存与真实摄录行为

- **来源阅读，2026-12-01。** [Action Prompt Grammar From Motion](https://github.com/snowfrost/skill-movie/blob/main/action-choreography-reference/references/action-prompt-grammar-from-motion.md)（blob d8b1a153065b8630f0d4251e47822d971154a375）提出起势、路线、速度、峰值、余势、制动及可衔接末态；[Seedance Motion](https://github.com/Emily2040/seedance-2.0/blob/main/skills/seedance-motion/SKILL.md)（4e2aadddffe85273bf622b499e8130634302da75）强调实际动作后果与未完成阶段继承；[Animator's Survival Kit Skill](https://github.com/sumyunq/custom_skills/blob/master/skills/animatorsSurvivalKit/SKILL.md)（268cff8de27266db38e4a035f50148340f082034）区分 timing 与 spacing、预备、弧线和跟随运动。后者是动画制作指导，不能据此声称 H3 可执行骨骼、关键帧或固定帧数控制。
- **物件与镜头。** [DirectorSKILL continuity bible](https://github.com/wuwangzhang1216/DirectorSKILL/blob/main/references/continuity-bible.md)（14657fb6052049154e0b0a6811a1ce305ef5992d）以物件识别、持有者、手、朝向、状态轨迹记录交接风险；[Scenario Seedance Storyboard](https://github.com/scenario-labs/skills/blob/main/skills/scenario-seedance-storyboard/SKILL.md)（76cd43839685b58adc542b50ceecd5fee6682e56）用相邻姿态和图像锚点衔接动作；[Performance Direction](https://github.com/calesthio/generative-media-skills/blob/main/skills/production/creative-direction/performance-direction/SKILL.md)（a865954eed5210609dbe263e16c26087aa888fdb）强调每个手势有表演功能、调整从可见事件发生，与本仓库现有表演肌理方法相容，不另建规则。
- **真实拍摄。** [Realistic Video Prompting](https://github.com/HiAPIAI/realistic-video-prompting/blob/main/SKILL.md)（0131e982df4d1899b852a9cc2f97adf61a3e8ba7）及[设备特征](https://github.com/HiAPIAI/realistic-video-prompting/blob/main/references/camera-aesthetics.md)（166626eb5d7907b15736bf27ba991e029d9ce93b）先确认记录者、设备与摄录物理；[Reference Video Director](https://github.com/sgyno09-source/reference-video-director/blob/main/SKILL.md)（0dc52fb28b73b0af6ddbf75cd02dafe4a479b44a）区分伴侣视角、入画手臂与镜面反射。仅在需要真实 POV 或摄录风格时调用，不将真实感等同于抖动、失焦和噪声。
- **H3 作者经验，非本机结论。** [AI Video Movie Production](https://github.com/jlacroix82/ai-video-movie-production/blob/main/SKILL.md)（044d5089f8c9d70a287981a6a324a3f264960dc2）报告接触道具融合以及多角色描述被误带入单人段的现象，建议稳定物件轮廓并按当前角色数更新文字；[Comfy H3 MCP](https://github.com/jonpojonpo/comfy-h3-mcp/blob/main/skills/minimax-h3-prompting/SKILL.md)（040b71160ea5563b8f619fa4f939d64aa3ec6795）报告其参考视频可能引入原声并影响目标音频。仅阅读公开说明，未复现其输出、硬件、节点或测试结果；不移植固定动作数、禁用视频参考、固定对白字数、分辨率和采样设置。
- **采用范围。** 将可观察的速度变化与余势加入[动作编排](../../video-scene-direction/references/action-direction.md#动作时间速度曲线与惯性)，物件支撑和归属加入[人物走位](../../video-scene-direction/references/performance-and-blocking.md#关键道具的恒存支撑与归属)，设备和操作者关系加入[摄影调度](../../video-scene-direction/references/camera-and-cutting.md#第一人称视角与真实摄录行为)。补充现有入口和终审表，保持四阶段、纯文字优先、H3 官方字段及 1160 封装。道具或人体真实材质不因追求稳定性而被擅自简化。未运行外部脚本或安装依赖。

| 待复验项 | 对照方式 | 主要证据 |
| --- | --- | --- |
| M01 运动收势 | 同动作、同路径和镜头，B 仅明确减速、支撑与实际次级余摆 | 停点、支撑、脚滑、物件回稳；不牺牲原本动作速度 |
| O01 道具交接 | 同一杯子、人物和交接事件，B 只补有效握持、共同接触、放手及归属 | 物件数量、边界、交接先后、重入画一致 |
| P01 手持视角 | 同一事件、同一视角意图和轨迹，B 补拍摄者实位、握持手和必要取景响应 | 视点、手的来源、接触可达性、无意第三人称切换 |
| 参考原声干扰 | 仅在实际工作流允许独立控制时比较保留与不保留参考原声；若模式也变则作为组合比较 | 声源正确、对白/音乐保留与动作同步 |
| 角色数量继承 | 固定实际任务、参考与参数，清理旧多人描述中与当前单人段冲突的内容 | 目标角色保留、无无因重复人物 |

优先用[固定回归任务](../../short-video-supervisor/references/h3-regression-cases.md#第二批专项任务)做文本审查及三组配对种子的探索性试拍；保存实际送模正文、版本、设置、输出和首个偏差证据。成片改善未验证，不报告成功率。

## 通用角色造型、巨构生物与视觉审美

- **公开方法，2026-12-01。** [Game Character Design](https://github.com/jeremylongworth-source/AgentSkills/blob/main/skills/game-character-design/SKILL.md)（blob 7141bf84a6b5b1ec8f08b423ac755c998484e065）及其[可读性清单](https://github.com/jeremylongworth-source/AgentSkills/blob/main/skills/game-character-design/references/character-readability-checklist.md)提出先整体轮廓、视觉焦点、形状和材质，再看运动与用途；[Concept Art & Character Design](https://github.com/fenre/skills/blob/main/game-graphics/concept-art-reference.md)（d4a59c181f1195d189ef5e83dd6752fa32ea6da5）提供从大形到转面、按职责参考的工作流程；[Concept Art Brief](https://github.com/jeffreytse/grimoire-core/blob/main/skills/art/illustration/skills/design-concept-art-brief/SKILL.md)（fa6613c7603d1ec4ededea1e76469d53696cdf2f）提出按用途、情绪、形状和生产约束确定设计范围。不将形状与人格关联当定律，不移植游戏多边形预算、固定缩略图数量或未经核实的迭代效率数字。
- **身份与资产。** [Character Design Continuity](https://github.com/calesthio/generative-media-skills/blob/main/skills/production/creative-direction/character-design-continuity/SKILL.md)（fda0167a6833f34c6d9947a501bd6b29cee956cc）区分身份不变量、灵活变化和剧情状态；[Character Design Runtime](https://github.com/khanhhuyenngo985-sys/character-scene-design-skills/blob/main/skills/character-design/SKILL.md)（990620f6397677d6897e56d5bca3745d93015431）强调比例、造型和永久道具先于整合角色表，按实际题材选择资源。不强制其全字段角色卡、剧情关系槽、指定服装阶梯或制作设定图的前置流程；用户已有身份参考和指定版式优先。
- **专项造型。** [巨构机体和巨型生物](https://github.com/62656456/ai-film-skills/blob/main/experimental/hard-sci-fi-visual-director/references/mecha-and-megafauna.md)（35b48429dcf2a99f56b00a3daf9c99ec65ff29b1）、[机甲形体](https://github.com/62656456/ai-film-skills/blob/main/experimental/hard-sci-fi-visual-director/references/combat-mecha-form-direction.md)（a8ac863a6c01642486b2e32f904d60609b59d3f6）、[生物与生态](https://github.com/62656456/ai-film-skills/blob/main/experimental/hard-sci-fi-visual-director/references/organism-and-ecology.md)（2a1fd4e22c1d8c73cda08fa514a32eae8b26bb65）将视觉命题与轮廓置于局部结构之前，分开科幻假设、尺度证据、质量支撑、形体与表面组织。只吸收美术、支撑与尺度的方法，不将巨型虚构主体视为已验证科学，不引入工程制造或武器技术，也不把军事美术强加于所有机器人。
- **灯光及审美。** [Visual Style Aesthetic Direction](https://github.com/snowfrost/skill-movie/blob/main/visual-style-aesthetic-direction/SKILL.md)（25c01cca4825da3d20727b59d55bbd21a1ffaf62）提出基调色、光比、光型、逻辑光源与材料响应；[Lighting Direction](https://github.com/calesthio/generative-media-skills/blob/main/skills/production/creative-direction/lighting-direction/SKILL.md)（830cd5ab4533c835f8cbb6f91424b32b134eb646）与[Production Design Direction](https://github.com/calesthio/generative-media-skills/blob/main/skills/production/creative-direction/production-design-direction/SKILL.md)（c30b99a5891f912537626bc7535c13a22084a238）将光源、材质、文化、空间和角色功能连接。用按场面选择的美术变量，不要求每镜同光比、同色或所有主体同亮度。
- **用户反馈与采用。** 用户报告类似环太平洋的 CG 出现圆润白色人形机器人和肉团式动画怪兽，并希望角色设计通用。未获得故障视频、真实送模文本或输入日志，不能确定是类别歧义、媒介、参考、模型偏差或其他因素。新增[通用角色视觉设计](../../video-scene-direction/references/character-visual-design.md)、[巨构机体与非人类生物](../../video-scene-direction/references/mecha-and-creature-design.md)，接入[画面美术](../../video-scene-direction/references/look-design.md)、[素材职责](../../h3-visual-prompting/references/reference-assets.md)、入口与终审。纯文字先明确形体、比例、材料、功能、尺度及媒介；已批准身份和风格不重设计，避免将正向造型退化成全面负向词。可爱圆润作为正确目标的反例需保留。未运行外部项目、未验证作者宣称的效果，未执行 H3。
- **本机待复验。** 先用[第三批视觉专项](../../short-video-supervisor/references/h3-regression-cases.md#第三批视觉专项任务)对照同一用户任务、媒介、场景、动作、工作流、模型/LoRA、时长与配对种子。V01/V02 先比较类别式描述和具体形体/材质方案；如同时改动轮廓、光线、尺度，记为组合设计对照，分开试材质或尺度才能归因。V03 检查群像与跨角度身份，V04 是非目标风格保护哨兵，V05 区分实际光源移动、视点变化与材质漂移。记录首个失败及所有输出；不把局部高光、阴影或合理表情变化当身份错误，不报未测成功率。

## 生产美术、动态构图、服装与色彩脚本

- **公开方法，2026-12-01。** 阅读 [Production Design Worldbuilding](https://github.com/snowfrost/skill-movie/blob/main/production-design-worldbuilding/SKILL.md)（blob 52f3738367adf50dcd93d094ea8af77681e0fdf1）及 [Location, Prop, and Costume](https://github.com/snowfrost/skill-movie/blob/main/production-design-worldbuilding/references/location-prop-costume.md)（dd1a5d5734696673d3a37486d8db0c443df96083）：将地点用途、材料工艺、色彩归属、服装和道具实际使用转换为可见证据。读取 [Scene Design](https://github.com/khanhhuyenngo985-sys/character-scene-design-skills/blob/main/.agents/skills/scene-design/SKILL.md)（45b81d1b8c7cec414ff0ce9c24dc6b499f8a53b1），区分场景基底、当前状态、活动区域和摄影视点。与现有空间推演互补，未移植绝对本机路径、强制场景卡、固定短剧剧情阶梯或新素材要求。
- **构图与注意力。** [Composition Tension](https://github.com/snowfrost/skill-movie/blob/main/high-tension-shot-design/references/composition-tension.md)（fb8f8bc8a7bbfa8f6fa40e6c383148cb0c735083）、[Composition to Prompt](https://github.com/khanhhuyenngo985-sys/character-scene-design-skills/blob/main/skills/composition-to-prompt/SKILL.md)（48bafde94b007d7643378f0072f7ec91e19732e4）提供负空间、框中框、引导线、对称、前景遮挡等可选画面手段。改为实际主体位置、空间关系与动态视线流；不采用固定留白比例、强制偏心、禁止居中、固定焦点数或其他模型效果断言。
- **美术与色彩。** [Game Art Director](https://github.com/roohe/agentic-super-skills/blob/master/skills_library/game-art-director/SKILL.md)（c655d5567b34e6ebaa0fd4ad6eba695085cfe7cc）提供按形状、材料、颜色、用途统一美术的思路；[Sloth ComicSmith](https://github.com/wangguobao0215/Sloth-ComicSmith-Den/blob/main/SKILL.md)（6e4b0609f0c940c0d19a055d5e3c2dffcc0c5010）的 Stage 2/3 提供逐场色彩及灯光安排、镜头间 eye trace。仅吸收任务所需的美术关系和时间线，不移植固定配色方案数、生成数、字数、色彩文化符号定律或未经验证的固定种子效果。
- **本仓库采用设计方法，成片待测。** 新增[生产美术](../../video-scene-direction/references/production-design.md)，在既有[角色设计](../../video-scene-direction/references/character-visual-design.md#服装设计与文化逻辑)增加服装结构及文化逻辑，在[电影镜头设计](../../video-scene-direction/references/cinematic-shot-plan.md#动态构图与视线流)增加动态画框和注意力接点，在[画面美术](../../video-scene-direction/references/look-design.md#色彩脚本与视觉情绪变化)增加按事件变化的色彩脚本。沿用实际 H3 字段、纯文字优先和已有身份/构图保护机制。日常题材不默认扩展复杂世界观。
- **待复验。** [第四批专项](../../short-video-supervisor/references/h3-regression-cases.md#第四批生产美术与构图专项)包含 A01–A05。固定工作流、模式、素材、模型、参数、时长及配对种子，比较同一任务的泛化描述与具体设计；记录世界设计、可达空间、服装身份、动态构图及光色证据，另保留对称/可爱风格哨兵。此轮没有执行外部代码或 H3 试拍，不报告改善率。

## 材质表面、毛发织物、天气及特效融合

- **来源阅读，2026-12-01。** [Scenario Blender Texturing & Shading](https://github.com/scenario-labs/skills/blob/main/skills/dcc/blender/scenario-blender-texturing-shading/SKILL.md)（blob 38b5fcaa7b2908a82740584b2c71a6656d71e153）强调区域表面参数、皮肤组织及在适当光线下检查；[PBR Texturing](https://github.com/matty/agent-skills/blob/main/skills/pbr-texturing/SKILL.md)（afb4fb6931e17556a20d77affeaf304bf3fa5477）区分底色、表面响应、局部磨损与纹理尺度。仅提取可见现象，不移植具体 PBR 参数、颜色数值、贴图规范或渲染器限制；H3 不视为 PBR 渲染器。
- **动态材质。** [Scenario Blender Hair](https://github.com/scenario-labs/skills/blob/main/skills/dcc/blender/scenario-blender-hair/SKILL.md)（a78ebd24b1f92938fb09124b1a2c607011e1373f）强调先发束方向与轮廓，再局部变化、在实际姿态中检查；[Blender Clothing](https://github.com/EL4CTEO/blender-skills/blob/main/skills/blender-clothing/SKILL.md)（7586cb15333631da24663ded7734a2d151e6a76b）强调衣物层次、身体适配及动态穿插检测；[Maya FX](https://github.com/scenario-labs/skills/blob/main/skills/dcc/maya/scenario-maya-fx/SKILL.md)（6ab123e3d849f0ad4700dbd4ea0b1ea1d9b91283）强调尺度、输入、单变量迭代及实际渲染视点验证，其文档明确区分离线测试与未运行 Maya 调用。吸收状态、接触、尺度及动态验收，不引入骨骼、模拟缓存或安装依赖。
- **天气与融合。** [Blender Weather FX](https://github.com/EL4CTEO/blender-skills/blob/main/skills/blender-weather-fx/SKILL.md)（b8e4dc097a694832e16a887baf81bffde0e39631）将天气置于世界空间，并按材质区分受雨、湿润、积水和遮挡；[VFX Compositing](https://github.com/calesthio/generative-media-skills/blob/main/skills/production/post-production/vfx-compositing/SKILL.md)（1bd38e7db3a3eff951c0ff3041500775598f8aa3）以透视、尺度、接触、光色、边缘及光学融合评估合成。保留明确风格化、图形叠加等创作选择；不移植固定雨速、反射数值、真实工具接线或保证 AI 可模拟。
- **采用设计，效果待测。** 在原有生产美术、角色、构图和色彩脚本之上新增[材质与动态表面](../../video-scene-direction/references/material-and-surface-behavior.md)，补充[特效融合](../../video-scene-direction/references/vfx-design.md#特效与镜头的融合检查)和按需路由、终审。表面附着与视点高光分开，衣发固定点与自由边分开，天气与场景空间及状态相容。原有 1160/H3 字段、白模可选原则不变。
- **复验计划。** [第五批专项](../../short-video-supervisor/references/h3-regression-cases.md#第五批材质与特效专项)覆盖 T01–T04。先验证最终正文及实际输入，再做同一模式、工作流、设置、任务和配对种子的对照；记录真实画面或音轨及首次偏差，区分形体、材质、光照、纹理、状态与融合。保留 V04 等非写实哨兵。此次仅阅读外部规则及相关技术说明，未运行外部脚本、未执行 H3 生成或测量提升率。

## 甩镜停在原对象或运动太小

- **待本机复验，2026-11-28。** 适用本机 H3 Ref2VA 的视觉揭晓镜头。国外作者在双主体 Ref2VA 案例中报告，给甩镜指定清晰的第二主体落点后，测到的画面位移明显增加。本轮读到了作者公开的写法、测量与局限，样片与本机结果待核对。其测试设置及位移数值仅用于定位原实验。[作者的甩镜实验与提示词](https://github.com/loopforge0/minimaxh3-shots-skills/blob/main/.claude/skills/h3-camera-shots/shots/whip-pan.md)
- **本机试法。** A、B 保持相同起幅、第二主体、两张身份图、运镜方向和其他设置，B 只增加「落在第二主体及具体动作，并保持足够辨认的时长」。判断摇摄是否到达第二主体、落幅能否读出动作和是否回摆。比较近景边缘变化，避免把人物横向移动算成摄影机运动。试法归[运镜控制](../../h3-visual-prompting/references/camera-control.md)。

## 环绕只转了小半圈，或演员原地转身

- **待本机复验，2026-11-28。** YouTube 原作者在简介里报告两个种子只产生了部分弧线，并在章节标记 1:21 处指向失败样例。本轮仅核实了简介和章节。另有社区公开实验报告，额外场景底图可能减小位移，背景参考是否是原因需要独立测试。[YouTube 作者原帖](https://www.youtube.com/watch?v=iVJ484g9yrw) · [作者的参考条件实验说明](https://github.com/loopforge0/minimaxh3-shots-skills/blob/main/.claude/skills/h3-camera-shots/SKILL.md)
- **本机试法。** 首轮固定演员朝向和近远地标，只改环绕句，把方向与终点改成能看到的侧面和背景建筑。若仍不足，下一轮固定已选的正文，测试可选的场景参考图对幅度、布景稳定和主体身份的影响。用同一组配对种子检查起幅、中途和落幅。用户明确要求保留的素材继续按实际职责使用。

## 从参考作品提炼写法时，提示词长度与输入变化混在一起

- **公开证据，2026-11-28。** B 站创作者文章公开了多种简版、长版提示词的结果标签，其中一些同时更换了模型、首尾帧或提示词内容。本轮阅读了原文、配图说明与作者复盘。对照可用于找叙事及动作问题，单凭这些组别无法确认 H3 的最适合长度。[B 站作者的跨模型创作记录](https://www.bilibili.com/opus/1133522494599200769)
- **本机试法。** 先固定同一批可验收事件、素材和入口，A 用简洁时序，B 只把动作或环境因果逐拍写开。检查哪条必要事件在何时清楚出现，原有镜头变化、角色辨识和声画是否保住。组别共用同一配对种子，合并更换提示词和素材的成片另列新版基线。方法见[一句话增强对照](../../short-video-supervisor/references/sample-review.md#比较一句话增强的收益)。

## 微表情的锚定词和部位顺序

- **待本机复验，2026-11-28。** 用户提供了 B 站视频 BV1GbyxzsENz 的直链和笔记。其技巧是把 `micro expressions` 接在英文情绪词后，再按眼神、口唇、低头、擦泪、抬眼和发声的实际顺序描述。直链未能加载原片，本条依据用户笔记整理。另一份创作者公开教程也建议从触发词和首个可见部位入手安排听者的反应。确切短语对本机 H3 的增益仍待测。[用户提供的 B 站教程](https://www.bilibili.com/video/BV1GbyxzsENz/) · [创作者的文戏示例](https://github.com/AICoderTudou/tudou-single-h3)
- **本机试法。** 选一条脸部和视线可辨认的原创近景，固定工作流、参考素材、景别、时长、对白和配对种子。第一轮保留同样的动作正文与情绪词，B 只在情绪词后加 `micro expressions`，比较表情幅度和可读性。第二轮固定选定的措辞，只比较并列描述与明确触发顺序，核对是否先发生视线或唇部变化、需要时手是否先落下、台词是否随后起音。两轮各自检查身份、台词原文和口型是否保住。实际写法见[H3 微表情](../../video-scene-direction/references/live-action-performance.md#h3-微表情的英文写法)。

## 走位图到底能控制什么

- **待本机复验，2026-11-28。** 用户提供的《走位》包中，Higgsfield 3.40.0 的 `staging-reference.md` 记录了机位视角站位图的测试。作者在镜像布置对照中报告 12 个结果里 6 个跟随图示朝向。测试的模型、入口和日期未完整记载。外观污染与位置遵循使用不同样本计数。记录支持分别验收两项，不能据此推定 H3 的站位准确率。
- **已采用的制作方法。** 用俯视图排路线、机位视角稿核对占位，需准确起幅时再制作干净的实际首帧。是否接入额外示意图由当前入口和本机样片决定。见[从平面走位到可生成首帧](../../video-scene-direction/references/performance-and-blocking.md#从平面走位到可生成首帧)。
- **本机试法。** 在支持多图参考的同一入口中，用同一组可识别角色、布景和配对种子，对照有无机位示意图。另用左右相反的布置抵消常见的构图倾向。核对人物实际落脚点、位置保持到触发时的表现，以及图示颜色或线条是否进入服装和场景。记录实际图片编号与参考职责。

## 分段生成后的剪接与首帧延续

- **已核实格式与接入方式，2026-11-28。** MiniMax 官方区分原生首帧、首尾帧和普通参考。以本机实际入口决定图像是否锚在指定帧。原生引导有画面帧索引，是否可用按 ComfyUI 版本与接线查证。 [MiniMax 官方提示词 Skill](https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/h3-prompt-writing/SKILL.md) · [ComfyUI 原生工作流](https://docs.comfy.org/tutorials/video/minimax/minimax-h3-native)
- **已采用制作方法，本机出片待复验。** ComfyTV 的作者把段间连续性审查和单变量修复纳入导演流程。Comfy-H3-Director 给出轴线、持物状态与动作阶段共同对齐的写法，其指定的固定秒数、动作百分比与多镜生成效果依案例判断。comfy-h3-mcp 的作者报告了独立切分与连续底声的本机实践，适用其测试环境。吸收可复用的流程，按本机工作流容量和样片验证决定每次生成镜数。 [ComfyTV 制作审查](https://github.com/jtydhr88/ComfyTV/blob/main/skills/h3-cinematic-director/SKILL.md#8-audit-before-delivery) · [Comfy-H3-Director 连续性](https://github.com/MIKA6941/Comfy-H3-Director/blob/main/.agents/skills/ai-video-continuity-director/SKILL.md) · [comfy-h3-mcp 剪接实践](https://github.com/jonpojonpo/comfy-h3-mcp/blob/main/skills/minimax-h3-prompting/SKILL.md#6-assembling-clips-into-a-cut)
- **本机试法。** 对相邻段保留同一故事事件和资产，分别核对硬切与实际首帧续接这两种交付路径。模式与输入不同的结果各按自身目的验收。对硬切按关键帧检查方向、持物手、接触和现场变化。对同机位续接看实际接点两侧的构图、光比、地标、运动方向和是否有重复帧。两组都试听底声和一次性声响是否接得上。方法归[段间剪接](../../video-scene-direction/references/camera-and-cutting.md#让独立生成的片段能接起来)。

## 镜头可生成性与重剪后的接点复查

- **已采用审查方法，2026-11-28。** Director Agent 分别评估镜头叙事价值和单次生成负荷。Diffusers MiniMax H3 项目报告了 15 次提示词生成对照，时间分配是此样本中可检测的主要错误，其中一部分来自原台词本来就超出给定镜头时长。实验评估的是提示词助手，视频质量需另验。把并发动作和台词可用窗口写进[生成前审查](../../short-video-supervisor/references/event-validation.md#生成前检查提示词)。 [Director Agent 可生成性](https://github.com/SHIFT-R/director-agent/blob/main/references/generation-feasibility.md) · [Diffusers MiniMax H3 技术报告](https://github.com/animede/Diffusers_minimax-h3/blob/main/docs/internal/TECHNICAL_REPORT.en.md#10-llm-prompt-enhancement-and-its-quality-assurance)
- **已采用接点版本核对，2026-11-28。** InkToFilm 的公开成片案例展示了从上一个已选片段截帧续拍，以及把审查结论指到具体画面。Film Production Skills 将选用片段与实际素材和源区间对应。把可复用的做法缩成[换片后的接点复查](../../short-video-supervisor/references/sample-review.md#拿到样片后)。公开样片采用 H3 Max，作为审片与素材追踪方法的参考。 [InkToFilm 提示词](https://github.com/yingwang/inktofilm/blob/main/examples/great-havoc-in-heaven/prompts.md) · [InkToFilm 审片报告](https://github.com/yingwang/inktofilm/blob/main/examples/great-havoc-in-heaven/report/index.html) · [Film Production Skills](https://github.com/zhangzhangco/film-production-skills/blob/main/README.md#7-review-and-assemble)

## 对照提示词增强规则与保留可复验版本

- **已采用对照与记录方法，2026-11-28。** Prompt Optimizer 仓库的对照 Skill 用已配置的模型测试文本候选，固定共用输入并保存原始结果和个别失败。产品的收藏还能保留变量、示例与来源。迁移到[增强对照](../../short-video-supervisor/references/sample-review.md#比较一句话增强的收益)时，分别检查写词结果和实际 H3 样片，保留能复跑的正文、素材和版本。仓库页面另列视频工作区，具体视频入口及模型接入能力按对应工作流验证。 [对照 Skill](https://github.com/linshenkx/prompt-optimizer/blob/develop/.agents/skills/prompt-optimizer-compare/SKILL.md) · [新版 MCP 操作与请求字段](https://github.com/linshenkx/prompt-optimizer/blob/develop/docs/user/desktop-mcp.md#优化测试评估与比较) · [变量与示例保存](https://github.com/linshenkx/prompt-optimizer/blob/develop/releases/v2.9.6.en.md)

## 观众知情差与信息节奏（2026-12-01）

- **E1 外部 Skill。** [Film and Video Editor](https://github.com/wonsukchoi/domain-experts/blob/main/roles/film-video-editor/SKILL.md)（blob 3bd2bd9801797092bcb47559ec41c111ff620858，仓库 MIT，文件标注 draft）区分内容、顺序、停留时长问题，保留有意义的停顿，压缩时优先删除低价值重复；[Video by Reference 的 Story, concept and pacing](https://github.com/ishuagrawal/skills/blob/main/skills/video-by-reference/references/story-and-pacing.md)（blob 550bd9e5f454481b893fb0401cc55682d5389e2a，仓库 MIT）强调理解时间、结果可读性和参考方法迁移。已读取原文，未运行外部工具；不采用固定剪辑比例、文字阅读秒数、模板镜数、强制慢动作或每个动作配音。来源自述观众反馈未独立复验。
- **E2 专业原则。** Walter Murch 的剪辑取舍重视情感、叙事、节奏与视线连续性，参见[加州大学伯克利分校课程摘录](https://blogs.ischool.berkeley.edu/i290-viznarr-s12/the-rule-of-six-walter-murch/)。不把排序或百分比机械用于 H3，也不以情绪为由破坏用户锁定的空间、事件或身份。观众与角色知情先后的设计是本仓库独立的叙事应用。
- **采用。** 在[电影镜头设计](../../video-scene-direction/references/cinematic-shot-plan.md#观众知情差与揭示节奏)补足观众知情、角色知情与场景事实的区分，以及证据、反应、节奏的取舍；摄影切镜链接此责任章节。已有视线流、空间连续性、声音桥和表演触发规则不重复建设。原路由与官方字段不变。
- **验证范围与后续试法。** 本轮静态设计反例沿用 E01（手机先响、视线后切、触达才停）、D01（原话一次且听者闭唇反应）、V04（儿童动画无需悬念）。另以本章钥匙示意比较同一事件的两种知情顺序。真正 A/B 时在允许两种拍法的同一任务固定实际素材、事件、时长、工作流和配对种子，只改变证据何时可读及相应机位/剪辑；分别记录首次可辨认时间、意外泄露、动作与反应、空间和身份保真。观众感受另由未看导演稿的人评估；没有实际样片，不宣称效果提高。

## 听觉视点与声音叙事（2026-12-01）

- **E1 外部 Skill。** [film-sound-design v1.1.0](https://github.com/YGSWGJR/film-sound-design/blob/main/SKILL.md)（blob 6286274c3d0e3f13d84612520c3b32258dc6126f，MIT）以叙事作用决定音效选择，建立主要听觉焦点、空间粗混及相对静默，支持通过删减无作用声层和手机/单声道试听判断。另读 [Story-Film-Skills / Sound Design](https://github.com/badgids/Story-Film-Skills/blob/main/skills/sound-design/SKILL.md)（blob 45d7d7655afa8d5e4d227f89ab1e6bfa440643dc，Apache-2.0），区分场景原生声与后期孤立声；这一职责已有，不移植 JSONL cue、生成工具或固定流程。不采用无条件提前同步音、强制先静音看或机械限制声层数。未执行外部 Skill。
- **E2 专业实践。** Andreas Halskov 2018 年对 Walter Murch 的[访谈](https://16-9.dk/2018/09/interview-with-walter-murch/)中，Murch 说明相对静默、主观声音及 worldizing（通过真实空间的声学特征使声音融入环境，并调整近远感与注意力）的具体电影经验。迁移时区分实际声源、角色听觉和观众混音，允许不移动机位而改变注意焦点；不把心理声处理当成真实空间变化或 H3 已验证接口。
- **采用。** 在[声音设计](../../video-scene-direction/references/music-and-sound.md#听觉视点与声音叙事)增加客观场面、随人物听觉、注意力、心理隐喻和相对静默的选择依据及一组同画面声景示例，统一计划仅补一个条件专项入口。保留接触拟音、声音桥、锁定对白和素材职责，不新增字段、音频工作流或管理工具。
- **验证与待测。** 人工反查 E01（铃声起止与手触达）、F01（三次裸足真实接触）、D01（原话一次与闭唇听者）、R02（局部修改范围）及 V04（非目标儿童动画）。本章咖啡店例仅做文字对照。真实测试固定同画面、动作、声源、无对白无配乐和工作流，A 为客观声场、B 为视线触发的主观焦点，记录声音前景变化、源事件和画面是否意外改变；若分别在后期对同一音视频修改，单独记录为混音对照，不当作 H3 原生能力实测。另让不知意图的听者判断何时注意力转移。未执行生成或试听，不宣称成片提升。

## 多人共载与受力反馈（2026-12-01）

- **E1 外部 Skill。** [Summer Engine / Procedural Animation](https://github.com/SummerEngine/summer/blob/main/library/skills/procedural-animation/SKILL.md)（blob 0997345aeeef436ba5074683c7b60e042a253376，MIT）按目标位置维持手与物件的联系，并明确其简单局部 IK 不解决全身重量再分配；[2D Character Rig Animation](https://github.com/calesthio/generative-media-skills/blob/main/skills/production/creative-direction/2d-character-rig-animation/SKILL.md)（blob bfdfefd631f8df393292dd11f1b923663d7d61a2，MIT）区分自由肢体运动与固定接触点，关注可达范围、身体中心及物件附着权威。只迁移接触几何与整体协调原则，不采用引擎代码、固定骨骼角度、IK 参数或必需绑定资产；未运行外部项目。
- **E2 专业设计。** Animation Mentor 课程文字摘要：[Weight and Force: Lifting a Heavy Object](https://www.animationmentor.com/blog/how-to-animate-weight-and-force-lifting-heavy-object/)（2025-11-14）说明姿势、预备、重量转移及恢复的可读性；[Animating Pushing and Pulling Motions](https://www.animationmentor.com/blog/tutorial-animating-pushing-and-pulling-motions/)（2026-01-05）讨论表面阻力、物体与手保持联系、躯干和支撑姿势。读取文章文字，未观看完整课程视频。多人共载的单一物体轨迹与各方响应是本仓库独立设计应用，不把动画师工作流当成 H3 功能证明。
- **采用。** 在[动作编排](../../video-scene-direction/references/action-direction.md#多人共载接触约束与受力反馈)新增共载、持续接触、受阻、承重转移及主动/被动响应，统一计划仅补对应条件路由。已有单人速度、惯性、归属和材质规则继续有效。普通轻物、同步舞蹈、指定机械或动画运动不强制夸张用力或失衡。
- **验证范围及候选试法。** 人工推演同一硬木箱双人搬运的承托→共同握持→移动调整→新承托→松手，核对 O01 单杯交接、M01 单人收势、F02 先接触后松手、A04 对称同步舞台和 V04 儿童风格保护。实际 A/B 候选：两人将同一硬木箱由低台搬至相邻低台，允许一人缩步时另一人协调，固定角色、起终态、镜头、工作流和配对种子，A 为简洁动作描述，B 只增加共享接触/支撑与协调信息；记录共同握点、箱体恒存、承托、步伐反馈、落稳及原风格，不把文字推演当成生成质量。未执行实际模型或媒体测试。

## 空间叙事与生活痕迹（2026-12-01）

- **E1 外部 Skill。** [Audit Environmental Storytelling](https://github.com/Stanestane/narrative-design-skills/blob/main/skills/audit-environmental-storytelling/SKILL.md)（blob ceb6b32c8fa879ec7d3c0e380b6375949dc9921f，仓库许可未标注）从可见证据、可能推断和竞争解释审视空间叙事；特别注意重要信息不应依赖微小、可错过的细节。仅参考公开方法并独立改写，不复制原文、结构化报告或代码，不执行外部项目。
- **E2 专业依据。** [Sarah Greenwood 的生产美术访谈](https://www.pushing-pixels.org/2012/11/15/the-art-and-craft-of-production-design-conversation-with-sarah-greenwood.html)（2012-11-15）以《傲慢与偏见》两处家庭布景为例，说明家具年代、维护程度和使用历史如何表现人物处境，而非把场景做成单一时代的样板间。[Matthias Worch 与 Harvey Smith 的 GDC 2010 环境叙事讲座作者摘要](https://www.worch.com/2010/03/11/gdc-2010/)强调由环境线索推断隐含历史及事件。已读访谈和讲座作者网页摘要，未观看完整讲座或下载讲义；电影观众没有游戏玩家的自由探索权，因此按实际画框与停留时间安排证据。
- **采用。** 在既有[生产美术](../../video-scene-direction/references/production-design.md#空间叙事与生活痕迹)增加使用习惯、时间层次、物件归属、近期变化，以及可见证据与角色推断的区分。避免重复已有材质、色彩及空间推演；已有生产美术路由可达，无需新增路由、检查表或字段。整洁空间、产品展示和简洁动画不默认做旧。
- **验证范围及候选试法。** 人工推演裁缝工作室案例，检查工作区、取物可达性、不同年代物件共存、镜头中可辨线索；反查 A01 维护站不堆无用管线，A03 书店保留柜台与揭示路径，S02 保持场景与道具，A04/V04 保持简洁、对称或可爱风格。实际 A/B 候选：同一原创工作室任务固定动作、机位、光色、时长、模型、工作流和配对种子，A 用通用环境描述，B 仅替换成与角色活动相容的陈设和使用痕迹；比较场所用途、角色关联、主体可读性、物件连续性和风格保真。未运行实际模型或独立观众测试。

## 摄影距离与人物关系（2026-12-01）

- **E1 外部 Skill。** [fal Cinematography](https://github.com/fal-ai-community/skills/blob/main/skills/cinematography/SKILL.md)（blob 6fdbf93ce99ee89233421626804f51bf246bea0c，MIT）强调机位、景别、视场、焦点与具体可见设计，而非泛化电影感；[CineFoundry Cinematography and Art Direction](https://github.com/hojiahao/cinefoundry/blob/main/.agents/skills/cinematography-and-art-direction/SKILL.md)（blob a87b9dc955e365ac7b98060ac8b05d8faad194c8，文件声明 BUSL-1.1，仓库 API 许可 NOASSERTION）以实际画面关系描述镜头意图。后者只作为公开阅读资料，不复制原文或代码，不采用其广告专用人数、机位、道具、色彩限制或禁止数值规则；未执行外部工作流、上传素材或更换模型。
- **E2 专业依据。** [Roger Deakins 官方论坛：Distance and Position of camera](https://www.rogerdeakins.com/forums/topic/distance-and-position-of-camera/)（2026-06-22 发帖及其后回复）讨论近景的表达意义和相同景别下拍摄距离、前景的差别；[Cambridge in Colour：广角镜头](https://www.cambridgeincolour.com/tutorials/wide-angle-lenses.htm)、[远摄镜头](https://cdn.cambridgeincolour.com/tutorials/telephoto-lenses.htm)说明视点距离与透视的关系。已核对论坛正文、教程检索摘要，未观看所提电影片段；不把其他论坛参与者的例子归于 Deakins 本人，不把某种焦距当作情绪定律。摄影距离和景别的组合是本仓库独立应用。
- **采用。** 在既有[摄影与切镜](../../video-scene-direction/references/camera-and-cutting.md#摄影距离与人物关系)增加同景别不同视点、人物关系、环境比例和清晰面的表达选择，从原电影镜头设计的构图段链接到责任章节。既有视场、位移、轴线、听觉视点与光色规则保持；不增加参数控制、术语表或路由。
- **验证范围与候选试法。** 人工对照同一桌边胸上取景的近/远视点，确认改变的是投影和画框，不是实位、人物或故事。核对 S02 同场三镜、C02 环绕视差、V03 多角色辨识、P01 手持 POV 与 A04/V04 风格反例。实际 A/B 候选：固定同一布景、人物、动作、光线、音频、时长、模型和配对种子，A/B 仅改变机位距离与相应视场以保持近似景别（组合摄影变量，不可单独归因焦距），核对前后景相对尺度、人物身份、地标、清晰面及未改动的事件；另由不知意图的观众评估观看距离。未运行 H3 或观众实验，不报告成片收益。

## 光质、明暗组织与表演（2026-12-01）

- **E1 外部 Skill。** 延续上一轮已读的 fal Cinematography，本轮定向读取此前未单独研究的[Lighting, lens, and color reference](https://github.com/fal-ai-community/skills/blob/main/skills/cinematography/references/lighting-lens-color.md)（blob 5be613649a93d73b9f784b68b31ffe0530ef90ac，MIT），确认其按光型、动机、轮廓与画面明暗提供选择。该表的光型/情绪关联仅为创作提示，不当作必然关系；焦段、色调等已有覆盖，不重复引入。未执行外部代码或工作流。
- **E2 专业依据。** [Darius Khondji ASC/AFC 访谈](https://theasc.com/post/the-film-book/visit-with-darius-khondji-sources-exposure/)（American Cinematographer，2019-02-22）具体说明大面积柔光与强反差可以共存；[Vancouver Film School 灯光教学文章](https://vfs.edu/news/vfs-professional-lighting-film-animation)说明相对光源大小、反射补光、负补光和主体分离；[Lighting people for motion 课程](https://www.hsmuniversity.org/us/course/cine-220-lighting-for-the-moving-image-i/lesson-9-lighting-people-for-motion)提供移动表演与多机位覆盖的布光思路。已阅读上述正文相关章节；不移植实拍器材、固定光比、曝光档位或对肤色的模板化判断。光质/反差区分属于专业设计，H3 可控性仍须本机验证。
- **采用。** 在既有[画面美术](../../video-scene-direction/references/look-design.md#光质明暗组织与表演)补充独立选择光质、暗面反射、轮廓分离和表演路径；在同一世界光位下重算正反打。已有光色路由可达，不增路由、字段或检查器。
- **验证范围与候选试法。** 人工推演同窗柔光的两个暗部反差版本，反查 V05 固定窗光与杯釉反射、A05 跨光区与原衣色、S02/D01 接触和对白表演、V03 人物身份及 A04/V04 简洁动画风格。实际 A/B 候选：同一窗边表演、机位、光源方向与软硬、素材、音轨、工作流和配对种子，B 仅增加暗侧反射变化与关键眼神保留描述；核对影边、暗部反差、背景、身份、动作、原有受光侧及不期望的全局曝光变化。若 H3 同时改变其他变量，记录为组合输出，不能归因于单一控制。未运行成片或独立观众测试。

## 关键创意择优与分镜静态证据（2026-12-01）

- **E1 外部 Skill 源码。** 定向实际读取 [director-agent 入口](https://github.com/62656456/ai-film-skills/blob/main/skills/director-agent/SKILL.md)（Blob 1c17278089500960509f20dc1af3cbc5e30d35c3）与 [Director Thinking Spine](https://github.com/62656456/ai-film-skills/blob/main/skills/director-agent/references/director-thinking-spine.md)（Blob 7849317b4d1849c9b644d4f1047ffe39fd3b0e22，仓库 Apache-2.0），核对只在有影响的开放决策比较画面、保持未采纳方案独立、先定观众体验再定摄影机制；实际读取 [Cinematic Director](https://github.com/cajias/agentic-video-skills/blob/master/plugins/cinematic-director/skills/cinematic-director/SKILL.md)（Blob 35c47ff3ba2e135bc11ef8adedf10a6cae20a59f，文件声明 MIT，v1.2.0）及 [Keyframe Prompt Template](https://github.com/cajias/agentic-video-skills/blob/master/plugins/cinematic-director/skills/cinematic-director/assets/keyframe-prompt-template.md)（Blob e123f819af930dcf9f946e7eef3546ffdd28a077），核对静帧用途与姿态/故事线索。只提炼方法，不复制源码、固定秒数、单一动作上限、负向词、外部审批或额外工作台；未运行外部 Skill。
- **E2 专业经验。** [Guillermo del Toro 的《环太平洋》访谈](https://www.denofgeek.com/movies/guillermo-del-toro-interview-pacific-rim-monsters-and-more/)（2013）说明先探索易读轮廓，再进入表面细节；[ILM 制作介绍](https://www.ilm.com/vfx/pacific-rim/)与[预演主管 Aaron Weintraub、Craig Calvert 访谈](https://www.artofvfx.com/4733/)说明巨物尺度需要在摄影与场景关系中解决；[Disney 视觉开发](https://www.disneyanimation.com/process/visual-development/)、[Pixar in a Box 视觉语言](https://en.khanacademy.org/computing/pixar/storytelling/visual-language)及[分镜反馈课程](https://www.khanacademy.org/partner-content/pixar/storytelling)说明造型/色彩/构图服务故事，以及先用粗分镜接受反馈再完善的创作方法。核对公开检索可见内容及上述 GitHub 原文相关章节，未观看完整课程/影片或取得真实制作工程；不将具体影片造型、固定雨雾或真实物理仿真能力引入通用规则。
- **本仓库观察（会话内实际生成的静态分镜，不是 H3 样片）。** 《潮线》V1 图板把原定 16 秒切点标成 15 秒，最后画面出现偏暖天空；V2 图板标注恢复为 16 秒，但把第一镜计划的横移写成推进、第三镜稳定接触观察写成约 30 度环绕；巨兽仍呈常见高背刺轮廓，与 V2 希望低矮双列脊板的辨识方向有差距。标注与画面分别判断：可直接读出文字冲突及静帧外形，不从单张图断言实际运镜或音画执行。图板未作为真实资产上传/绑定，也不宣称独立审美评测；V2 导演与图板不替换固定 R07 输入。
- **采用与不采用。** 已有角色大形探索、动作攻守、尺度、环境反馈和摄影选择规则足以覆盖专业资料的大部分方法，不再次横向扩写。仅在[创意增强](../../video-scene-direction/references/prompt-enhancement.md#关键创意选择的画面对照)具体化开放决策对照和选定方案生效，在[统一终审](../../short-video-supervisor/references/review-loop.md#已有分镜图的视觉反查)补已有静态分镜的用途、视觉证据边界及差异归因；保持单次终审、纯文字优先和真实绑定，不新增路由、生成步骤或检查器。
- **文字反查与候选验证。** R07 同一片尾 A 全景展示分离/B 前景缺口、中景机甲、远景尾迹，以代价为落点时选 B，保留 25–30 秒及原事件，明确不生成额外破损；若用户已锁定全景则 A。R03 固定猫镜不引入新事件或候选流程，V04 儿童动画不以巨兽写实高反差为审美基准，L0 局部修订不重开选定设计。对实际图板的错误标注、背脊及光色偏差仅记录静态可证项，不把错误带入正文；真实运镜、动作顺序和声音均待视频。下一轮若实际授权图像试验，优先分别生成少量未带标注的粗构图/身份探索和同镜关键状态图，对照相同设计输入；再单独添加经核对的镜号时间与机位标注。该候选尚未执行，不报告图像或 H3 质量提升。

## 六专业综合导演表现力研究（2026-12-01）

本轮同一基线覆盖概念设计、摄影、动作、VFX、剪辑、声音六方向，比较原规则后只改有补充价值的责任章节，不为每一学科新增流程。资料按主张分别记录 E1/E2；下列采用为设计原则，不代表 H3 实测收益。

| 领域与专业来源（本轮读取范围） | 可迁移经验与决策 |
| --- | --- |
| 概念设计：[Disney Visual Development](https://www.disneyanimation.com/process/visual-development/)、[Pixar RenderMan Stylization](https://renderman.pixar.com/stories/stylization-at-pixar)、[Deanna Marsigliese 的 Luca 访谈](https://animatedviews.com/2021/pixar-character-art-director-deanna-marsigliese-plunges-into-the-art-of-luca/)（2021，全文相关段） | E2 设计、造型比例和实际动作共同服务角色；访谈中角色的形体语言及鳍尾的运动不同，并由美术与动画协同保持。原规则已有整体比例、剪影及功能设计；补[运动中的辨识度](../../video-scene-direction/references/character-visual-design.md#在运动中保住角色的辨识度)，不要求对称角色一律不对称或真人都夸张化。 |
| 摄影：[Roger Deakins 谈 Sicario](https://theasc.com/post/the-film-book/sicario-interview-with-roger-deakins-asc-bsc/)（ASC，2015，第 12 节 Melville） | E2 由角色走位和简单摄影配合实现观看关系变化；不是禁止表现性运镜。原规则已有观距、动态构图及主镜反推；补[场面调度先于新增运镜](../../video-scene-direction/references/cinematic-shot-plan.md#场面调度先于新增运镜)，把表演带来的画内交接与机位变化作为真实可选方案。 |
| 动作：[Anthony Wong 讲姿态](https://www.animationmentor.com/blog/tutorial-building-appealing-character-poses-for-animation/)、[Why Your Animation Needs Contrast, Part 1](https://www.animationmentor.com/blog/why-your-animation-needs-contrast-part-1-posing/)、[What's the best workflow for animating a shot?](https://www.animationmentor.com/blog/whats-the-best-workflow-for-animating-a-shot/)（Animation Mentor，相关正文） | E2 关键姿态的意义、剪影、动作线和承重；重要动作间错开附属动作；以姿态与时间变化产生反差。原规则已有攻守升级、接触、时间惯性与景别；补[动作读法](../../video-scene-direction/references/action-direction.md#动作读法与镜头配合)的姿态反差及错峰，不照搬动画夸张、绝对禁止对称或取消必需反馈。 |
| VFX：[ILM Pacific Rim](https://www.ilm.com/vfx/pacific-rim/)、[fxguide: Monster mayhem](https://www.fxguide.com/fxfeatured/monster-mayhem-pacific-rim/)（Ian Failes，2013-07-18，巨构、流体及尺度段，实际读取 John Knoll、Hal Hickel、Lindy DeQuattro 的访谈） | E2 巨物的速度、规模、运动性及环境模拟需协调；水体可能遮挡关键角色动作。原规则已写效果因果、介质、遮挡、光学与残留；补[尺度与时间层次](../../video-scene-direction/references/vfx-design.md#尺度参照与效果的时间层次)，把同一动作在多个尺度上的相容响应与画面清晰性一并判断。不移植实拍/CG 软件流程、固定物理数值、影片角色或破坏方式。The Art of VFX 的相关访谈正文访问返回 403，仅作搜索线索，实际依据以已读 fxguide/ILM 为准。 |
| 剪辑：[Art of the Cut: Walter Murch](https://www.provideocoalition.com/aotc-murch-books/amp/)（实际阅读 brevity、preview、continuity 相关段） | E2 优先情绪、故事、节奏；观众反馈可暴露创作者盲区，数值权重不是算法。原[观众知情差与揭示节奏](../../video-scene-direction/references/cinematic-shot-plan.md#观众知情差与揭示节奏)、切镜及已有分镜反查已经覆盖本轮发现；不新增剪辑规则，不以情绪为由违反用户锁定连续性。 |
| 声音：[Ben Burtt 访谈](https://thefilmstage.com/ben-burtt-on-how-modern-hollywood-has-lost-a-sensitivity-for-sound-lightsabers-and-the-wilhelm-scream/)、[CineMontage: Sound Trek](https://cinemontage.org/sound-trek-ben-burtt/)、[Northwestern: Gary Rydstrom on Ad Astra](https://sound.northwestern.edu/gary-rydstrom-offers-an-inside-look-at-the-sound-design-for-oscar-nominated-ad-astra/)（2020，听觉视点与叙事段） | E2 虚构声源可由音色差异辨认；相对动态、留白及主观声场服务情绪和叙事。原有声音视点、拟音优先级、跨段静默已有覆盖；补[可识别声源的声音身份](../../video-scene-direction/references/music-and-sound.md#可识别声源的声音身份)的稳定线索及状态变体，不仿制具体影视音效、参数或自动生成音频。 |

**E1 开源 Skill 对照。** 本轮重新获取并实际阅读相关段：[director-thinking-spine](https://github.com/62656456/ai-film-skills/blob/main/skills/director-agent/references/director-thinking-spine.md)（Apache-2.0，7849317b4d1849c9b644d4f1047ffe39fd3b0e22）、[fal Cinematography](https://github.com/fal-ai-community/skills/blob/main/skills/cinematography/SKILL.md)（MIT，6fdbf93ce99ee89233421626804f51bf246bea0c）、[Editing and Montage](https://github.com/calesthio/generative-media-skills/blob/main/skills/production/post-production/editing-montage/SKILL.md)（eaaa3ffd5409d9ee2c2e37f4b57063f3d62fcf89，许可本轮未复核，仅作阅读对照）、[Film Sound Design](https://github.com/YGSWGJR/film-sound-design/blob/main/SKILL.md)（MIT，6286274c3d0e3f13d84612520c3b32258dc6126f）、[Story-Film-Skills sound-design](https://github.com/badgids/Story-Film-Skills/blob/main/skills/sound-design/SKILL.md)（Apache-2.0，45d7d7655afa8d5e4d227f89ab1e6bfa440643dc）。已有视听基准、分派与模型格式约定保留，参考只支持方法和取舍，未安装、执行、复制外部源码或采用外部模型默认数值。

**联合文字反查（不是独立 Agent 或成片实验）。** R07 的固定三段事件及原导演方案均保留。另以《潮线》创意升级方向做局部候选：同一护板/肩部接触事件，原方案只写接触后分离；艺术候选以机体承重姿态可读、原本次要水花不遮住护板、相同两侧身份与空间、分离时水体扩开及关节低鸣衰减形成一条视听链。示意执行句：`From the established shore-side view, the machine's rigid right forearm plate stays against the creature's flexible shoulder; its supporting legs compress visibly as the torso yields, then straightens back into balance as the creature moves away. Water driven aside by the creature spreads from its limbs; the smaller spray falls back without hiding their point of contact. The mechanical strain fades as the bodies separate, leaving the coastal wind and the receding water.` 此为重新设计的局部文字候选，不是固定 R07 正文替换、可直接提交的完整 H3 prompt 或已运行模型。若用户只允许改摄影，承重和动作修改不进入正文；如果改变叙事动作，必须重新核对 10/20 秒段界及原锁定事件。候选不增加第二次堤岸破坏或新武器，固定镜头可让原主体动作交接视线；切点和背景状态不被额外音效改变。非目标反查：R03 猫窗边固定镜仍保安静，不加姿态夸张或配乐；V04 圆润角色的不同手臂运动可辨但不强加写实肌肉或不对称；O01 保留接稳再松手的共享接触及唯一落杯声，不增加无关错峰动作；L0 仅按许可范围修订。未实际生成图像、视频或音频，未盲测审美；真实 A/B 只在取得环境/授权后，以同一任务、素材、设置和配对种子比较目标可读性及锁定行为，不以文字更长等同艺术改善。

## 十领域深度对照与上下文负荷控制（2026-12-01）

本轮目标不是将十个学科的全部教材变成指令，而是对已有方法做第二层分析：专业原作者为何做出取舍、对应什么观看效果、移植到生成式导演时有哪些反例、现有 Skill 是否已具备该能力、能否由实际文本体现。覆盖十领域是本轮研究范围，不是穷尽电影史、教材或声画实测。本轮实际打开下列专业文章相关正文；课程主页若无可读正文仅作目录。用户当前无法运行 H3，未观看完整电影片段，不把访谈中的制作说明冒充逐帧拆解。

### 1. 创意与导演：由人物策略而非概念词推导可见结果

[Judith Weston: Top 10 Ideas from Directing Actors](https://judithweston.com/web/archive/top-10-ideas-directing-actors) 条目 1–7 强调表演过程、相互关系、可执行动作、准备多个解释，以及不要微观控制所有反应。[Pixar in a Box](https://www.khanacademy.org/partner-content/pixar/before-the-story/storytelling) 搜索可见目录包含人物需要与欲望、结构及视觉语言，页面打开无正文，未观看课程。新读 [screenplay-writing-core](https://github.com/62656456/ai-film-skills/blob/main/skills/director-agent/references/screenplay-writing-core.md)（Blob 66b7259762c875c6f0b4df70d0ffb35613d4aa0a，Apache-2.0）前两章：先建立因果和人物选择，再校准显而易见的替代行动，禁止凭方便的后设事件解决问题。也重读 [director-thinking-spine](https://github.com/62656456/ai-film-skills/blob/main/skills/director-agent/references/director-thinking-spine.md)（7849317b4d1849c9b644d4f1047ffe39fd3b0e22）关于关键画面及观看关系择优。

迁移分析：短片角色的一次有后果的选择往往比增加剧情数量更有意义；有相反方向的选择时用具体行为与对象显出关系，结尾的物件状态可以承担主题。不要把所有视频强制变成冲突戏，观察性、广告、舞蹈和纯氛围作品可由感知、形式或动作节奏主导。现有创意择优及真人表演策略已经覆盖核心，不移植长剧本的固定开场长度、完整人物弧光、强制反方选项表。用于《交班》：原可直接交钥匙，选由徒弟准备关灯而师傅打断这一日常行动；末尾掌心里的钥匙、保持亮着的灯和双方视线承接关系变化。不增对白、回忆或明确交代未给出的过去。

### 2. 概念设计：来源、功能、角色气质与可读性之间的取舍

[Disney: Luca 角色和美术](https://news.disney.com/luca-characters-art) 的 Into The Deep 与 Inside The Transformation 部分，制作方借古地图、雕塑和动物寻找不同形体，但舍弃过于吸睛、与友谊主题不相容的装饰。[Disney: Luca 动画与特效](https://news.disney.com/luca-animation) 说明从海鬣蜥横向尾部推进获得非人运动及鳍的方向参考，并选择插画化而非物理写实的水。两篇均为制作方 2021 年公开资料。与既有角色运动辨识相互补充：设计价值由类型、运动与故事共同决定，差异化不等于增加尖刺、关节或装饰，造型复杂度与片中停留时间要相容。R07 的巨兽可探索宽低大形与推进方式，而 V04 的友善机器人/软怪兽维持简洁；在锁定外观的 L0 不能重设计轮廓。现有角色形体、运动辨识及视觉反查已有覆盖；不另加设计卡或硬性形状规则。

### 3. 场景美术：空间既是生活证据，也是叙事条件

[Architectural Digest 对《寄生虫》美术指导 Lee Ha Jun 的访谈](https://www.architecturaldigest.com/story/bong-joon-ho-parasite-movie-set-design-interview)（2019）可见建筑可实现不同生活状态，也需真实解决楼梯、桌边视线和谁能看见谁等拍摄条件。制作方以真实观察、虚构住户习惯和可行的建筑关系设计空间。提炼两个不同功能：观众对人物的理解来自实际生活证据；事件的发生条件来自通路、遮挡和可见关系。二者不等同于统一的旧物、凌乱或高低贵贱模板。移植到修表铺，只保留工作灯、零件托盘、柜台和开关这些既表明用途又参与事件的物件；不把完整陈设清单送模。高端新产品广告可以用干净几何和留白而非生活痕迹。原空间叙事与生活痕迹、空间推演已足够。

### 4. 摄影：比较“观看什么”和“如何观看”

[ASC 对 Roger Deakins 的 Sicario 访谈](https://theasc.com/post/the-film-book/sicario-interview-with-roger-deakins-asc-bsc/) 第 12 节以 Melville 的场面调度解释同镜内观看对象如何随人物及摄影变化；[No Country for Old Men 访谈](https://editorial.rottentomatoes.com/article/rt-interview-roger-deakins-on-no-country-for-old-men) 说明拍法服务于冷静直接的叙事态度及事先规划的空间，而非渲染技巧。前一轮新增的场面调度选择与原摄影距离已覆盖。可选 A 同一固定双人框保住两个人的互动全过程，优点是不切断关系，缺点是钥匙及眼神可能太小；B 同侧切较近双人景，让物件与双方脸部同时有证据，代价是一次剪切和少量背景空间。以交接关系而非钥匙孤立细节为主，选 B，保留两人及物件的可读性；不强制推轨或切到纯手部特写。不能据访谈推断同一运镜的 H3 遵循率。另一个 Deakins masterclass 页面返回 403，未用作正文依据。

### 5. 灯光：控制视觉重点，不让灯光替代表演

[ASC 对 Darius Khondji 的访谈](https://theasc.com/post/the-film-book/visit-with-darius-khondji-sources-exposure/) 第 3 节例示大面积反射光仍能产生很深的暗部，也谈及自然感与设计痕迹的矛盾。对照原光质、反差、照明范围与表演条目：已明确这四个不同决策，不追加灯具和曝光参数。修表铺的灯光可以仅由固定暖工作灯和冷色窗口塑造视觉对比；表演转折由钥匙与停下关灯的行为承担，而不是在接钥匙时突然提高亮度或改色。若实际物理关灯是锁定事件则必须呈现变化，不借导演意图删改；品牌白底或儿童动画也不默认暗部深重。颜色关系由实际光源与物件决定，文字不保证精确色温或光比。

### 6. 表演与动作：保住关键策略和最小自然反应

[Weston 条目 1–4](https://judithweston.com/web/archive/top-10-ideas-directing-actors) 对过度微观表演指导的警告，以及 Animation Mentor 的 [Anticipation](https://www.animationmentor.com/blog/anticipation-the-12-basic-principles-of-animation/) 与 [Secondary Action](https://www.animationmentor.com/blog/secondary-action-the-12-basic-principles--of-animation/) 正文（2017），说明预备动作大小需与后继动作相容，次要动作应服务主要行为。给人类演员的过程型方法不能等同于生成模型内部理解；本仓库只翻译成可见的事件、接触、目标和回应。修表师的发起动作是推钥匙，徒弟先中止关灯、再看物件、看人并接过，肩部变化作为末态，眨眼和呼吸等自然微动不逐帧指定。O01 必须锁定双方共同承托、接稳再放手及落桌再撤手；它们不是可以自由省略的微动作。原真人表演、动作时间与错峰规则均已覆盖；不以自然表演为由取消用户明确动作。

### 7. 视觉特效：先判断主形和相互作用，再提高细节密度

[DNEG《沙丘2》制作介绍](https://www.dneg.com/news/return-to-arrakis-for-a-closer-look-at-our-work-on-dune-part-two) Sandworm Riding 段讲述先用较粗粒度视觉化进行廉价迭代，检查巨大运动、尺度和尾迹，再细化模拟；实拍足迹与沙体反应是后续扩展的起点。[Digital Trends 对 Paul Lambert 的访谈](https://www.digitaltrends.com/movies/dune-visual-effects-paul-lambert-vfx-interview/)（2022）说明动物参考不等于最终美术决定，效果与人物、环境的真实互动、参考和迭代相互制约；[TheWrap 访谈](https://www.thewrap.com/dune-visual-effects-interview-paul-lambert-sand-worm/)（2022）强调粒度、速度与尺度的联合校正。与 Luca 刻意简化写实水体对照：特效的目标风格由作品确定，科学细节多不是充分条件。R07 首先验证机甲护板、接触轮廓、位移方向及同一缺口，再增近处飞沫与远处水波；概念图可检查静态构图但不证明流体时间正确。《交班》无需特效，不加入空气粒子或灯光魔法。原多尺度效果时间层次与静态反查已覆盖；不移植模拟软件、粒子尺寸、特定镜头或成本数字。

### 8. 剪辑：画内节奏与镜间节奏相互作用

[Yale Film Analysis: Editing](https://filmanalysis.yale.edu/editing/) Rhythm 部分用不同夫妻关系场景说明动作、构图、声音与剪辑共同构成感知速度；本轮读正文，未播放嵌入电影片段。重读 [Editing and Montage](https://github.com/calesthio/generative-media-skills/blob/main/skills/production/post-production/editing-montage/SKILL.md)（Blob eaaa3ffd5409d9ee2c2e37f4b57063f3d62fcf89，许可未复核、仅阅读）相关前文区分电影分析原理与生成素材的经验假设。不能用镜头数量独立判断节奏，也不能把所有迟滞归因于切点。原观察任务、知情差和切镜规则已覆盖。修表案例前镜给突然中止的日常动作与钥匙，切后用两张脸及物件读出接纳；没有必要新增反打、转场或蒙太奇。若实际生成未达到落点，才能凭成片决定后期剪短还是重生成。

### 9. 声音：密度与清晰性是互相配合的，而不是层数越少越好

[Walter Murch: Making Visual Music](https://cinemontage.org/visual-music-walter-murch/)（CineMontage，2004）关于 dense clarity 的问答以具体电影场景解释声音既可整理密集视觉，也可给简洁画面增加心理压力，不必用所有声层解释所有画面。Weston 的表演过程与 Yale 的跨感官节奏构成互补：优先保住关键视听触发，再判断是否需要额外音色、静默和声画对位，而不是为每一项理论新增一个声音。《交班》在安静底声中保留可识别的钟表滴答、布料和一次钥匙刮木声；无对白无配乐，声音密度服务关系，不能靠独立音效制造额外剧情。若用户要音乐广告，配乐与品牌节奏可成为主导层。原听觉视点、声源身份、声音层次及拟音已涵盖。实际听感仍待音轨，不从文字推断响度或混音成功。

### 10. AI 适配和知识负荷：丰富知识与当前输入是不同问题

[Agent Skills Specification](https://agentskills.io/specification)、[Anthropic Agent Skills](https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills)、[Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) 说明分级披露、按任务发现相关文件及上下文信息相关性。[Liu 等 Lost in the Middle (TACL 2024)](https://aclanthology.org/2024.tacl-1.9/) 摘要及研究范围是长上下文多文档问答和键值检索，相关信息位置变化可使性能降低；它不是 H3 视频提示词长度实验，不给出通用安全 token 上限。再次实际读取 [MiniMax 官方基础模式](https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/h3-prompt-writing/references/base-en.txt)（Blob 40cf586a634d677d6b7107b367cf0ec9621be728）第 1–4 节，三字段、时间线和可见可听结果与本仓库现有编译方式相容。

这里要分离四个量：仓库所有资料体积、实际导演读取内容、模型实际正文长度和生成结果质量。第一项可以增加而第二项不一定增加；第三项更短也不一定更好。L0–L3、按需阅读、[有效信息筛选](../../video-scene-direction/references/prompt-enhancement.md#从导演稿到最终正文有效信息筛选) 的删除判据、一次终审已足够。没有独立 Agent trace、token 计数、实际耗时和模型输出，不能报告负荷改善。用真实格式程序及语义对照验证样本，不把自审等同独立盲测。

### 综合取舍与实际文字证据

以上为 E1/E2 专业经验、源码和有限理论推断；没有发现新的生产规则缺口。本轮实质增量是维护档案内的[正文精简与原创场景对照](../../short-video-supervisor/references/h3-regression-archive-2026-12.md#研究转写与有效信息对照2026-12-01)：O01 原 A、保留独有信息的 B、故意删掉因果控制的 C，以及独立新原创《交班》。原版格式检查器在临时目录实际对四份完整 1160 文件全部退出 0；A/B/C 仅可比正文字符/空白分词，不是 token 计数。人工检查发现 C 虽更短且通过程序却丢失关键共享承托和先承托后撤手条件；B 保留动作、身份、光声、切点与结果。B 是编辑者明确设计的选择性改写，并非两个不同版本 Skill 独立生成的 A/B，不能将长度差归因为新增 Skill。原创《交班》完成完整候选和两种构图思路比较；导演选择属于假设，不是观众实测。实际 H3 运行、独立 Agent 加载负担、审美盲评仍缺失。只增加维护资料，运行时生产入口、专项文件、路由、代码和原固定案例全部保持字节不变；普通创作不读取整份研究档案。后续在有独立执行条件时固定写词模型/设置与输入，记录实际加载路径及输出，再决定是否合并、缩减或改写生产规则；无新证据不继续扩大。

## 无参考图的布景重建与反向机位对照（2026-12-02）

用户明确要求研究纯文生场景一致性。来源：[MiniMax 官方基础模式指南](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md) 第 4.1–4.3 节、T2VA 条件（E2，实际读正文）；[Runway Gen-4.5 T2V 指南](https://help.runwayml.com/hc/en-us/articles/47313737321107-Text-to-Video-Prompting-Guide) Core prompt elements、FAQ（E1，实际读正文，非 H3 实验）；[NVIDIA Video Storyboarding](https://research.nvidia.com/labs/par/projects/video_storyboarding/) 项目页摘要和架构（E1，实际读正文，主要针对跨镜角色身份，采用特征共享，不是文字场景锁或 H3 接入验证）。用户提供的非公开资料只用于阅读对照，不公开原文、名称或完整案例。已有空间推演、生产美术和状态覆盖规则保留；新增[可辨地标重建](../../video-scene-direction/references/spatial-continuity.md#无参考时用可辨地标重建同一布景)细化独立输入的自足性、反向投影、重新入画和不必要的细节。不是固定地标数量、统一方位术语或全量复述。

原创文字候选《雨后修理铺》：两独立 10 秒 T2VA 段，每段 2 镜，段内 5 秒切点，外部 10 秒切换机位；全部素材槽空。A/B 均为同一自拟剧情、年龄服装、场景物件、基础风格、声音、镜数及时间：人物关红门一次、走到桌旁，用右手放下一把黄铜钥匙、手撤回、看窗；后段从已关闭的门和已落桌的钥匙状态开始，人物走向绿柜并停下。A 仅用物件清单及同场、同侧/反向的概括语言；B 另明确平面布局、固定台钳端点、光源位置、人物路线、当前物件状态及取景投影。不是严格单变量实验（多项相关的控制语义一起变化）。

| 核对点 | A | B |
| --- | --- | --- |
| 房间结构及锚点 | 物件清单，缺相对位置 | 矩形房间；红门东墙南端、三格窗北墙中部、绿柜西墙、中央东西向桌、台钳西端 |
| 反向观察 | 只要求反向机位 | 北侧朝南，红门画面左、台钳右；南侧朝北时相反 |
| 光源及出框 | 柔和日光，来源不明 | 北窗固定，反拍窗在相机后，日光仍延续 |
| 状态 | 关门、钥匙落桌，后段继续 | 同样事件，钥匙固定在东南桌角，门保持闭合 |
| 可独立读取 | 复述物件但仍需补全布局及机位 | 后段开头重建必要同场关系和当前状态 |
| 实际正文字符 | 1206+1154=2360 | 1691+1854=3545 |
| 现有 H3 检查器 | 通过 | 通过 |

B 核心可执行句示例（原创，不是完整 H3 正文）：`A freestanding rectangular oak worktable runs east-west in the center of the room, with a dark square metal vise fixed to its west end and clear floor around it.` 后段明确 `The red door is now closed, and one brass key lies flat near the southeast corner of the worktable.`；反向机位按北侧朝南取景，门左、台钳右，人物在桌南侧。返回南侧广景可对照同一门、窗、台钳与钥匙，未重新关门或放钥匙。

E3：从远端取得原检查器，手工恢复文件并实际用 git hash-object 核对 Blob `70def59d3f54f26ba28796e4e8443038dd0156da` 完全相同；四个单段执行 --mode t2va --duration 10 --asset-counts '{"Picture":0,"Video":0,"Audio":0}' 均通过；两个完整双段文本再用 --mode t2va --duration 10 均输出 2 segments, 3 fields per segment, 4 shots。下载完整文本在当次会话提供，未另行公开附件，A/B 对应 Blob 814e716973fc4d565bea5f1d3214ef8634660349 / 718f5d58e81bef10f5a49e02fe8fd6637508387f。B 约增加 50.2% 字符，仅表明本案例补入空间控制的文字代价，不是 Token 或性能变化。文字可以检查投影与状态是否矛盾，不能证明模型生成同一扇门或同一三维场景。待实际 H3 用相同设置及配对种子生成，分别比较墙面拓扑、地标附着、反拍投影、光源、当前状态和动作可读性；未出框证据记未知，不能当错位。无需参考图、独立公共字段或白模；简单固定镜、空白背景、换场及用户锁定布局不加载此复杂设计。未运行模型、独立 Agent、全部旧单测或视频评估，直连 raw GitHub DNS 失败，源码通过连接器取得并核对哈希。仅修改相关空间参考、研究档案与状态。

## 纯文生大型场景、连续运镜及角色外观联合对照（2026-12-02）

承接上一轮无参考图场景研究，核对现有空间推演、视觉签名、身份锁和状态覆盖，补充不同尺度地标之间的联系及独立段的角色描述自足性。实际阅读 [MiniMax 官方基础模式指南](https://github.com/MiniMax-AI/MiniMax-H3/blob/main/.agents/skills/h3-prompt-writing/references/base-en.txt) 第 2.2、4.1–4.3、Case 1，明确可见可听事件、自然语言运镜及三字段；[Video Storyboarding](https://research.nvidia.com/labs/par/projects/video_storyboarding/) 和 [ShotAdapter](https://arxiv.org/abs/2505.07652) 的公开摘要说明跨镜一致性可通过生成模型内部信息共享/多镜联合条件处理，并非提示词硬锁，本轮未复现实验或评估论文全文；[VBench 项目](https://vchitect.github.io/VBench-project/) 及[公开 README](https://github.com/Vchitect/VBench) 的指标说明将主体、背景、空间、运动等维度分开。本轮没有安装研究代码或运行基准模型；不能将其论文结果归因于现有 H3 提示词。用户资料仅供学习，未上传原文。

原创《山脊花园》：30 秒，三个独立 10 秒 T2VA 段，各一镜，实际硬切安排在段边界，不虚构运动上下文、首尾帧或素材槽。新设计的固定布局：北侧远山双峰；东西向灰石步道穿过带缺角拱顶石的浅色独立拱门，通往东侧绿金属框温室（西向单玻璃门）；拱门东侧紧邻步道北面的斜生柏树；南侧暗石水渠与步道平行，渠外有可通行的砾石摄影区。人物为三十岁出头、椭圆脸、平直深眉、左分短黑发、纤细体型、及膝青绿色雨衣黄领、炭灰长裤和深色短靴，右手持一把赭黄色伞；各段复用同一稳定描述，不把脸部文字当生物识别条件。

| 段 | 可见事件/机位 | 继承条件 |
| --- | --- | --- |
| 1 | 南侧渠外平行跟拍向东，近渠岸比远山视差明显；停在拱门西侧 | 雨仍下，伞开，右手持伞，湿衣湿石与水渠径流 |
| 2 | 西南到南的浅弧观察；雨停，右手稳握伞柄、左手下拉伞巢，合伞后经拱门，南侧停机跟摇 | 拱门东侧柏树旁停下；右手闭伞尖向下；滴水、湿痕和径流仍在 |
| 3 | 南侧渠外略超前跟拍，拱门及柏树退到身后，温室渐近；停在关闭的西向玻璃门前 | 不重复收伞，不再下雨；湿润表面与径流仍在，云层变薄使自然光略提亮 |

三个实际正文长度 1764/2003/2125 字符，总 5892，不是 Token 计数；完整样本 Git blob 1f8115a23a4947dc69e6afcae366211872f94f3d。故意破坏的第三段（blob 15504d3d858780baa040035bbe0815422fefdf44）将柏树移到步道南侧、把湿石重置为干燥、人物复位至拱门西侧且雨伞重新打开，后续动作仍写持闭伞；格式仍合法但人工语义审查拒绝。原检查器本地实际 git hash-object 对齐 70def59d3f54f26ba28796e4e8443038dd0156da；三段及负例分别以 --mode t2va --duration 10 --asset-counts '{"Picture":0,"Video":0,"Audio":0}' 执行，全部退出 0；完整三段再以 --mode t2va --duration 10 执行，输出 3 segments / 3 fields per segment / 3 shots。总计五次有效 CLI 检查；编写临时测试脚本时曾误写文件索引而找不到 ridge_4，已修正并重跑，不属于样本或检查器缺陷。成稿文件在本次会话交付；档案只保留设计、正文哈希和可复验条件。

反查：世界布局不随摄影机变化，近远视差用于检查摄影位移而非替代真实几何控制；已知状态随真实事件变化，重新出现的地标/人物应能对照原有身份。画外、遮挡或不具备足够图像证据时记未知。实际可用时间、角色面孔、视差、雨停和手部操作均仍待 H3 样片。只在原空间参考和原角色参考分别补充条件性指导，不改字段、运行代码、调度或固定案例。未重跑旧 57 项单测、未生成视频/图像、未独立 Agent 或测 Token。没有证据支持固定种子能保证不同提示词里的同脸同景。

## 无图多人交互：相似制服、身份归属与重入画（2026-12-02）

定向读取 [T2V-CompBench 项目页](https://t2v-compbench-2025.github.io/) 的 Overview、Evaluation Metrics（E1）及[论文摘要](https://arxiv.org/abs/2407.14505)，其多物体组合能力分七类，分别评价属性、动态属性、空间关系、运动、动作、交互、数量；不等于本机 H3 实测或提示词改进证明。[MiniMax 官方基础模式指南](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md) §2.2、4.1–4.4、4.6（E2）明确三字段、自然语言的可见可听事件、切镜、实际发声者编号及对白语法。另读社区 [H3 Center Prompting Guide](https://huggingface.co/datasets/malcolmrey/various/blob/main/h3-center/docs/MINIMAX_H3_PROMPTING_GUIDE.md) v2.10.0 Issue 1–3（E1，作者自述经验，未复现），单人覆盖、画外人物、具体外观定位作为候选；其 T2VA 增加 subject_definitions、引用演员或剧集作身份及声音硬锁等不采用，不以单人镜头替换用户指定的同框表演，不把声源 ID 当视觉身份 ID。

现有角色设计、空间推演、道具恒存、接触可见性和对白规则已覆盖大部分问题。只在[关键接触](../../video-scene-direction/references/performance-and-blocking.md#让关键接触在画面里可见)补充易混的多主体动作句、相似制服保护与重入画的归属。不是新流程或必填字段。

原创《交接记录》：两段各10秒 T2VA、各2镜、段内6秒切镜；共三名成人。矩形铁路档案室，中央东西向橡木柜台、北墙三格窗、南通路东端方柱。Lina（圆脸、齐下巴黑发、银圆眼镜）站柜台西南角；Mei（窄脸、低黑马尾、无眼镜）站东南角；两人同款藏蓝围裙和乳白衬衫。Chen（灰短胡须、橄榄绿开衫）站西北角。保持服装相似，通过已定身份特征、动作和空间区分。唯一红文件夹由 Lina 右手交给 Mei，Mei 左掌托底、右手稳住顶部，承重建立后 Lina 才撤手；Mei 回东南角。南侧机位东移，方柱短暂遮挡 Mei，再露出她持同一文件夹。独立后段重新建立三人身份及布局，北侧反向观察时 Mei 在画面左、Lina 在右，Mei 将文件夹放到东南桌角，桌面承托后双手撤开；切回南侧原站位，三人确认。无音乐。第一段 Chen 首次发声 S1 “先给她。”，Mei S2 “我来登记。”；独立第二段只有 Mei 发声 S1 “放好了。”，项目身份不变，编号按每次实际送模正文而非共享场景 ID；不宣称声音相同。非发声者不分配编号，原台词与音色描述在实际镜头内。

原稿可见控制示例：`Lina extends the folder toward Mei as Mei steps one pace toward Lina. Mei slides her left palm under the folder and steadies its top with her right hand. Only after Mei supports its weight does Lina withdraw her right hand.` 反例仅改第二段开头文件夹归属为 Lina（与后续 Mei 放置冲突），回南侧镜头交换圆眼镜/马尾对应的姓名（与前段及实位冲突），其余格式不变。两者均为原创非公开来源的独立设计，不使用原作者案例。

本地实际生成并执行四次限定结构检查（完整双段、两个单段及故意错误的第二段），均通过三字段、连续镜号、6秒切点、空 slots、无素材标签及对白标签数量核对；另外实际断言验证指定的两项文字变异存在，非通用语义检查器。正文字符 2382+2357=4739，非 token；完整样本 Git blob 0fbde8489741bb271f1e778aa2d7c07c3dd257ac，错误第二段 1bfca59c278eab5f22f6361b131e83e8dae98ab2。原版 H3 检查器未运行（raw.githubusercontent.com DNS 解析失败，本地未找到该文件），未重跑旧单测，未运行模型、独立 Agent 或图像生成。人工文字反查以身份、站位、遮挡重现、道具数量/归属、承重及发声者逐项区分；错误反例不接受为可送模候选。实际串脸、角色数量、位置、口型、声音与遮挡仍待真实样片；不存在成功率实测。用户的外部资料不上传。

## 无图复杂角色的部件归属与转面（2026-12-02）

基线 `b579ea2de7714c4ad0801a55cf1e37909370e5b3`。核对 [MiniMax 官方基础模式](https://github.com/MiniMax-AI/MiniMax-H3/blob/main/.agents/skills/h3-prompt-writing/references/base-en.txt) §4.1–4.3（实际打开正文），[T2V-CompBench 项目页](https://t2v-compbench-2025.github.io/) Overview/Evaluation Metrics（实际打开，属性、动作、空间等评价不能直接证明 H3 结构遵循）。[Blender Parenting Objects](https://docs.blender.org/manual/en/2.91/scene_layout/object/editing/parent.html) 搜索摘要可见父子层级随动及骨骼绑定，打开返回 402；只将该常见三维动画概念用作导演文字类比，不声称阅读完整文档或实施骨骼/物理控制。另实际阅读用户提供的非公开实战资料第3节及公共造型描述的部件连接原则，不上传原文。现有身份锁、空间推演、材质附着、道具归属已覆盖大部；本次只补[部件归属与转面](../../video-scene-direction/references/mecha-and-creature-design.md#无图复杂形体的部件归属与转面)的具体关系与反例，不加主入口、模型字段、固定零件数或强制读表。

原创《归位》：20秒，两独立10秒 T2VA 段，每段两镜，段内5秒切点、空素材槽，无对白无配乐。虚构2.4米巡检机械，象牙白梯形躯干、凹入式黑传感条、粗灰腿、左肩赭色盾形护板及其白色斜纹、右肩窄灰护盖、右前臂腕铰接蓝色双爪及外壳原有银色划痕、左臂灰色三指手、背部单个圆形电池壳。机体朝北站在东西关系固定的检修台西侧，台南端浅圆托盘、北端圆形接收座，东窗供光。0–5秒从北侧正面（看南）展示左肩护板画面右、右夹爪画面左，闭爪后提起唯一带黑环黄铜圆柱；5–10秒东侧右身观察夹爪仍连腕、圆柱离托盘并稳定持握；10–15秒西南侧后3/4观察背部电池、右夹爪朝画面右，沿台面向北接收座移动；15–20秒右侧观察圆柱落座承托后夹爪才松开，绿指示灯亮，南托盘仍空。各段复用身份和布景文字并更新物件状态；镜头未显示的部件不当成错误。

故意错误第二段同时交换肩甲位置、把白纹移到灰护盖、把右夹爪划痕移到左手、在托盘添加第二个圆柱、使夹爪脱离腕部；保留后续原本描述，制造内部冲突。人工反查拒绝，不送模。原版检查器直连 raw GitHub 实际 DNS 失败，当前本地未找到，因此使用本次自编限定结构检查，完整双段、两个单段、错误第二段共4次通过三字段、5秒切点、段内镜号、空slots及无引用标签；初次正则漏写字段名数字3导致断言失败，修正后重跑成功。显式断言确认预期的五组错误变异存在，不是通用语义检查器。正文字符2563/2650，总5213；完整样本 Git blob ffa9bc357cb46b61edb4c9291cb2e62fc2750ad5，错误段 fcdfbc5d4c265f5944f4a9fdb3982f9caeba2404；完整文件随会话交付。没有实际视频、参考图、独立 Agent、旧全套单测或原检查器运行，不能声称提高生成成功率。三维物理可行性为虚构设计推演。保护已有参考、用户锁定造型及不同媒介，生产增量限于原机械/生物造型专项。

## 电影配乐主题发展、声画同步与无参考音频（2026-12-02）

基线 `8b48b91073495959f38d8d902f16489deab49362`。本轮针对电影配乐而不是增加拟音层。实际打开 [Berklee Online: Film Scoring Concepts](https://online.berklee.edu/takenote/5-film-scoring-concepts-to-know-for-your-first-movie-score/) Sean McMahon 课程节选 Musical Form、Context、Sync Points：考虑完整音乐句法和叙事落点，重要同步不都需要重击；[Howard Shore 访谈](https://www.15questions.net/interview/howard-shore-about-scoring-film/page-1/) 关于主题动机、配乐入点讨论、与声音编辑协作及不同影片不同策略；[James Sale 访谈](https://blogs.berklee.edu/james-sale-the-full-interview/) daily writing、主题发展与配器段落；[Evans 等 Long-form music generation with latent diffusion](https://arxiv.org/abs/2404.10301) 摘要、引言与方法部分说明局部连贯和长程音乐结构是不同难点，其模型长上下文方法不等于 H3 纯文字配乐控制实测；[MiniMax 官方基础指南](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md) §4.6–4.7（E2）及[全参考指南](https://github.com/MiniMax-AI/MiniMax-H3/blob/main/.agents/skills/h3-prompt-writing/references/ref-en.txt) §6 的实际可见正文，配乐为观众可听的独立层，1–3句以配器、速度、节奏、动态描述，实际参考的复用关系只写在对应音层。未试听原电影配乐、未复现论文或运行音乐生成系统。此前用户资料是非公开工作流经验，不作为原生配乐实测证据，不公开其内容。

已存在的拟音、声源身份、声桥、卡拍与跨段声音时间线保持。新增[配乐主题、配器与乐句发展](../../video-scene-direction/references/music-and-sound.md#配乐主题配器与乐句发展)，把主题与音乐选择作为按需导演判断，不要求额外音乐字段、固定 BPM、和声、乐器或全面配置。对原生无参考段，复用能被听见的基准并说明本段变化，绝不把独立采样说成同曲；精确主题/节拍时可选择一条实际音轨统一后期；无配乐、已有音乐或场内演奏优先保护。

原创《候风》：30秒，三独立10秒 T2VA 段，每段2镜、5秒段内切点，全部素材槽为空，无对白。海岸矩形凉亭北墙双格窗，西玻璃板沿轨道滑向东板背后，西墙矮木凳，中央横梁下单转轴挂黄铜环与三片弧形铜叶，阴天北窗光。深棕左分齐下巴短发、藏蓝开衫、奶油色裤成年女性。人物从南通路走向北窗；0–10秒解除窗扣，窗仍闭、铜环静止；10–20秒开窗、风进入、铜环开始转动；20–30秒望海，最后回到开场的圆环与人物关系，窗开、环转。现场风、浪、窗扣与轨道摩擦按实际动作，音乐不由人物听到，不给无接触铜叶虚构碰撞声。

内部原创配乐方案：96 BPM、4/4，每拍0.625秒、每小节2.5秒，共12小节（Python Fraction 算术实测，非生成拍点）；D4–F4–E4 三音动机，前两音各一拍、第三音两拍；0–5秒留白，5–10毡音钢琴进入，10–20低大提琴加入并展开，20–25主题上移八度，25–30以D音收束。选择克制音乐与声画留白而非所有动作卡强重拍。曲调/和声只是作曲草案，并非完成总谱或实际音轨；若剪辑改变，按实际音轨重排。

三份完整原创 1160 文本除 `non_diegetic_music` 行外逐字符一致（实际 Python 正则替换该行后比较全文）。

| 版本 | 三段正文字符（不含包装，含字段名） | 听觉设计 |
| --- | --- | --- |
| A 抽象反例 | 1763 / 2142 / 2059 = 5964 | 泛情绪词，无明确配器、动机或连续发展，不符合官方配乐描写推荐 |
| B 原生候选 | 1976 / 2333 / 2277 = 6586 | 留白后钢琴三音轮廓、持音；低弦加入；高音区主题、收束 |
| C 统一后期候选 | 1722 / 2090 / 2011 = 5823 | 三段配乐均 N/A，完整配乐独立安排 |

B 的第二段实际字段（原创）：`non_diegetic_music: Soft felt piano at a steady moderate pace around 96 BPM, repeating a sparse three-note rise-and-fall figure with a held final note. Low sustained cello enters gently as the window opens; the texture gradually broadens without drum hits or vocals.` A 虽结构合法但作为抽象反例；B 只是更具体、非实际成片更优；C 是不同生产策略，不当作同一模型原生 A/B。全部原稿和独立配乐导演稿随本次会话交付。三份完整 1160 的 Git Blob A `5e1f9026d08c75f856f018dab27adae8315acf86`、B `69bf8f7299a75ba5fcb8a7f9186fece24b9982cd`、C `1f4e3efd1f4b8cdfca88a10043522b40c6f0b81d`。raw GitHub 直连实际 DNS 失败；从连接器取原检查器并本地按原文恢复，git hash-object 实测 `70def59d3f54f26ba28796e4e8443038dd0156da`，与远端完全相同。三份完整文本各一次 --mode t2va --duration 10（3段、3字段/段、6镜）；9个单段各一次 --mode t2va --duration 10 --asset-counts '{"Picture":0,"Video":0,"Audio":0}'（1段、3字段、2镜），共12次 CLI 均退出0。格式验证不检查音乐质量。实际音频需核对音乐有无、主题及乐句接续、配器、节奏、音色、对白/现场声掩蔽、画内外声源归属；后期另对齐实际画面与音轨。未运行 H3、音乐/音频生成、独立 Agent、旧57项测试或盲评，无实际音色或音乐一致性提升数字。只改音乐专项、研究档案与状态。

## 配音表演、声音身份与 ADR（2026-12-02）

基线 `55dd5722f6002d344b9c9980cff7130ac4394e04`。定向阅读其他公开 Skill：[calesthio/generative-media-skills](https://github.com/calesthio/generative-media-skills/blob/main/skills/production/audio-craft/dialogue-editing-adr/SKILL.md) `dialogue-editing-adr`，读取344行页面中 Evidence posture、问题分类、对白地图、保留最佳原始表演、对白连续编辑、ADR cue、表演指导、声音连续性与合成声音边界（E1，作者的生产工作流建议，不是 H3 能力测试）。核心可迁移点：区分录音修复、表演修正和 ADR；先尝试最小干预；给配音者可执行目标、情绪转折和同步锚点；把稳定声音身份与每场可变表演分开；真人声音合成需要明确许可。[HSM University FILM-310 Lesson 4](https://www.hsmuniversity.org/us/course/film-310-sound-for-film/lesson-4-production-sound-on-set) 实际读取 boom、lavalier、现场噪声、room tone/wild lines 章节（E1），对白自然透视、话筒跟随实际发声者、服装摩擦、录音背景连续性和现场补录；[Shure Audio Systems Guide for Video and Film Production](https://www.shure.com/damfiles/default/global/documents/publications/en/performance-production/audio-systems-guide-for-video-and-film-production-english.pdf) 实际读取录音链、多轨和自动增益控制章节（E1），只用于确认收录/后期边界，不把器材参数写成 H3 提示词规则。[MiniMax 官方 H3 基础指南](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md) §4.4（E2）规定稳定说话人 ID、初次出现时的音色/语速/口音描述及对白原文边界；ID 说明跨镜头复用，不代表独立生成片段的音频锁。

原 Skill 已有角色表演习惯、音色/口音档案、情绪触发和听者反应；本轮不复制这些规则。只补充可演的说话目标、每句一个主声音变化、稳定身份与本场变化分层，以及补录时的最小干预和同步锚点。参见[新增配音段](../../video-scene-direction/references/live-action-performance.md#配音表演目标潜台词与可听动作)及[对白排期衔接](../../video-scene-direction/references/music-and-sound.md#对白时长与切镜)。不新增字段、固定声线参数、额外表单或强制 ADR。

原创对照《我没事》：10秒 T2VA、两个镜头，5.000秒切点。深夜公寓厨房，Lin（成年女性，低中音区、温暖略沙哑、自然普通话）坐桌左侧，右手有白色绷带并藏在杯后；弟弟坐对面安静看她。她说原句“我没事。” A 仅写 sad/emotional/shaky；B 写“想安抚弟弟但不承认疼痛”，声音保持平稳、在短暂换气后让句尾软下来。其余画面、声景、对白和无配乐字段完全相同。实际本地文件 A 1000字符、B 1099字符；限定结构检查确认两份均为三个原生字段、连续双镜、5秒切点、对白原文不变、无素材引用；将声音方向替换为同一占位符后全文逐字符相同。该检查只证明提示词对照隔离和结构，不证明模型表演差异。

没有运行 H3、TTS、ADR、真实录音、配音员盲听或混音，未检验音色跨独立生成段的一致性。不得声称 B 已有更好出片效果；后续应在相同画面、种子和设置下做 A/B，分别听表演意图可读性、自然度、口型/时长、声音身份及全混音可懂度。

## 声音透视、原创音效与混音（2026-12-02）

基线 `e76832400ac14721e4087066222ba6ff001aa670`。定向读取 [calesthio/generative-media-skills: sound-design-foley](https://github.com/calesthio/generative-media-skills/blob/main/skills/production/audio-craft/sound-design-foley/SKILL.md)（main Blob `390889a9e9a977639409baf0c4c5a4995c7af63a`，完整366行，E1）：spotting 不等于每个画面动作都加声；声音层可按起音/主体/尾音/可选重量与细节设计；区分近/中/远/遮挡透视；长场景分开环境、拟音、冲击和设计音色，便于同步、授权与修复；响度按交付规范而非通用数值；小扬声器、耳机和对白遮蔽需实际检查。读取该仓库 [video-to-audio-foley](https://github.com/calesthio/generative-media-skills/blob/main/skills/production/audio-craft/video-to-audio-foley/SKILL.md)（Blob `988502db49097275279d64b2a0d5096896e9767b`，E1）相关段落：V2A 是首轮拟音而非最终混音；先做事件 spotting，重要瞬态按画面接触帧在时间线上对齐；分离环境与拟音；模型、时长、格式、价格和商业许可须按当期官方文档复核，不将波动的供应商参数写入通用 Skill。

实际阅读 [AES TD1009.0.0.1 Improving Dialogue Intelligibility in Media](https://aes.org/wp-content/uploads/2026/07/AESTD1009_0_0_1.pdf) v1.0（2025-11-25，§3.3.3、§4.2.4、§5.4，E2 技术文件而非强制交付标准）：竞争声的频谱重叠会掩蔽语音，低频也可能遮蔽辅音线索；早期反射与晚期衰减对可懂度作用不同；过度降噪、去混响、压缩/限幅可能抹去较轻的语音成分或损害自然动态。另读 [HSM University FILM-310 Lesson 11](https://www.hsmuniversity.org/ca/course/film-310-sound-for-film/lesson-11-mixing-and-re-recording) 的 premix/final mix、对白/音乐/效果平衡、DME stems、QC 与常见错误（E1 教学资料），以及 [FILM-220 Lesson 9](https://www.hsmuniversity.org/us/course/film-220-film-editing/lesson-9-sound-editing-for-picture-editors) 声桥、静默与声音交接段落（E1）。[IRPR Sound Design Guide: spotting](https://sounddesign.irpr.agency/guides/how-to-spot-a-film-for-sound/) 的工作室流程补充 hero moment、对白修复候选、音乐入出与有意静默的导演 spotting（E1）。专业来源支持的是声音设计与监听方法，不证明 H3 会遵循这些指令。

现有[拟音与声学设计](../../video-scene-direction/references/foley-and-acoustic-design.md)已覆盖物理声源、接触材质、事件 spotting 和声音验收；[音乐与音效指导](../../video-scene-direction/references/music-and-sound.md)已有听觉视点、声桥、对白与跨段声音。本轮只补缺失的声学透视/空间连续/对白混音原则，以及原创设计音效的分层、重复声音身份与分轨思路；不复制 spotting 表、不新增强制字段、响度数字、DAW 步骤或供应商参数。原创《雨廊入石厅》示例用于区分摄影机景别与听觉位置、门槛前后环境与脚步透视；原创《符文解锁》示例用于区分起音、主体、尾音与复现状态。均为导演设计样本，非模型生成样片。

限定文字核对：新段落只落在两份既有专项；交叉链接指向既有角色配音/拟音章节；无 H3 官方字段、1160 封装、调度、代码和固定回归案例变更。未运行 H3、V2A、DAW、实际录音/混音或手机监听，未测量 LUFS/true peak，也未执行旧全套单元测试；无生成效果、对白清晰度或空间一致性提升的实测结论。


## 剪辑承诺、镜头功能与蒙太奇论证（2026-12-02）

基线 `44f5a49dff8cacc684f26056c5d74fc8277e5419`。定向读取 [calesthio/generative-media-skills 的 editing-montage](https://github.com/calesthio/generative-media-skills/blob/main/skills/production/post-production/editing-montage/SKILL.md)（Blob `eaaa3ffd5409d9ee2c2e37f4b57063f3d62fcf89`，E1），重点核对 edit promise、剪辑决策优先级、按功能选镜、生成片段连续性修复、蒙太奇关系、节奏多变量及静音/纯音/字幕/完整声画分轮复核；其配套 EVAL（Blob `10990cb0d5b825f04157ea9a7f40a9aa7c3c0ac4`）明确把叙事结构、镜头选择、连续性和节奏作为实际应用评价维度，而不是只检查术语。该 Skill 的工作流建议属于 E1，不是本仓库 Agent 或 H3 的效果证据。

对照现有 `directing.md`、`camera-and-editing.md` 与 `postproduction-and-review.md`：镜头功能、正反打、动作匹配、J/L 切、声桥、观众知情顺序和审片时间码已覆盖；后期入口的缺口是缺少一个把整条剪辑承诺转成镜头去留、蒙太奇关系及分轨复核的简短决策入口。故只在既有[后期交付与平台复盘](../../short-video-production/references/postproduction-and-review.md#先定剪辑承诺再决定镜头去留)补一节，不复制外部模板/评分表，不加字段、工具、固定镜数、统一镜长或强制四轮流程。将剪辑优先级落到观众理解与情绪，漂亮镜头需证明功能；节奏按信息、表演、声画与阅读共同判断。

本轮为文档设计更新和入口交叉核对；没有源片、时间线或用户授权素材，未执行实际粗剪、盲评、独立 Agent、H3 生成或平台留存验证。未宣称剪辑质量提升。下一步在真实成片上选一个叙事明确的 15–30 秒片段，先记录剪辑承诺与每镜功能，再用静音、纯音及完整声画复核，保留一处反例检查是否误删必要呼吸/反应；以观众是否看懂、情绪是否落地及时间码证据决定是否继续调整。


## 拟音表演与角色身体（2026-12-02）

基线 `277f3dbdc6b2d580cfcfa46b0fb615626648afdc`。定向读取 [Edinburgh Napier University Sound Design: Jason Swanscott on Foley](https://blogs.napier.ac.uk/sounddesign/2026/06/22/foley-sound-performance/)（E1，2026-06-22）及 [HSM University FILM-310 Lesson 8: Sound Effects Editing and Sound Design](https://www.hsmuniversity.org/us/course/film-310-sound-for-film/lesson-8-sound-effects-editing-and-sound-design)（E1 教学资料）。前者强调 Foley 是表演：动作、角色、材料和空间的物理行为由声音诠释，而非逐动作贴音效；身体移动、脚步、物件点音效可分开观察，衣料声须随实际动作和服装材质变化。后者补充效果层的起音/主体/低频重量/尾音与角色性细节分工，以及音乐、对白与效果之间的频率/注意力空间竞争。已有本仓库专项已覆盖声音分层、材质、接触因果和混音，因此本轮不重复添加这些技术条目。

现有拟音专项缺口较窄：已能从声源、材质和接触事件推导声音，但没有把 Foley 明确写成角色动作表演的导演原则。故只在既有[拟音与声学设计](../../video-scene-direction/references/foley-and-acoustic-design.md#拟音是动作表演不是动作标签)新增一节：由动作意图与身体状态推导步态、衣料、身体/环境接触和道具操作；将身体移动、脚步、动作点音效分开观察但不强制分轨；以原创杯子轻放桌面示例说明表演差异；保留静默和选择性拟音，避免每个动作自动配音。未新增路由、模板、字段、检查器或模型控制承诺。

这是基于专业 Foley 实践的导演方法整合，不是本仓库生成效果证据。本轮没有用户视频、实际音轨或可授权素材，未进行录音、H3/V2A 生成、DAW 混音、盲听或 A/B；不声称角色表现或音效质量已提升。下一步若用户提供一段动作素材，选 5–10 秒同画面做「通用动作标签」与「角色意图驱动拟音」配对，单独试听身体移动、脚步和物件点声，再做完整混音对比，确认是否更真实且不更嘈杂。


## 生物与机械角色的声音身份（2026-12-02）

基线 `2c3a877b6c5dea03f64b6d361f017427b60f4652`。定向读取 [GDC 2017: Next Level Creature Sound](https://media.gdcvault.com/gdc2017/Presentations/Philipp_David_Next_Level_Creature.pdf)（David Philipp，Noiseworks/BOOM Library，E1，完整幻灯片文本）：生物声音可信度依赖角色特征、变化与听觉透视；前期需理解生物来源、特殊能力、发声机制/共鸣腔、是否需要语言、体型尺度和必要发声动作；素材可来自人、动物或非字面物件，分层需在音高关系上融合成一个生物。实现还需考虑声源层级与远近版本。读取 [FunwayHQ sound-design-skill](https://github.com/funwayhq/sound-design-skill/blob/main/skills/sound-design/SKILL.md)（Blob `5b406a410387371dceb502f7389171f89c5d3f9f`，E1）及其 psychoacoustics / synthesis-types 参考（Blob `a1284b68fb304c9fc713268fbe85a76add814108`、`791804dd1bbb29262b734a6fe02de16583c21c5f`）：从时间包络、频谱/共振、动态和感知结果分析音色；物理建模、FM、颗粒和滤波是不同的素材/合成途径，不是必须采用的工具或固定配方。该 Skill 偏合成器与可执行代码，本轮只吸收可迁移的声学分析维度，不引入 SuperCollider/Web Audio 交付要求。

核对本仓库既有原创音效分层、声音身份和状态变化后，发现通用原则已有，但生物的发声器官/行为谱与机械的驱动/负荷因果尚未具体化。故只在[拟音与声学设计](../../video-scene-direction/references/foley-and-acoustic-design.md#生物与机械角色声音设计)补入生物呼吸、警告、用力、恢复的有限行为谱及机械待机、启动、负荷、故障、停机的状态音；稳定身份线索随行为/负荷自然变化，禁止持续通用咆哮和无因金属/电子声。用《潮穴守卫》和《闸门守卫》两个原创短例展示声音如何反映身体/机构状态，并在[统一路由](../../short-video-supervisor/references/execution-plan.md)补足原创生物/机械声源的专项入口。没有复制音效分层、空间透视或混音规则。

这是导演设计和声学推理的文字整合，不是音频生成结果。未进行录音、合成、DAW、盲听、H3/V2A 或独立 Agent 测试；未证明听众能仅凭声音识别角色，也未证明模型会按提示执行。后续可用同一短场景分别制作通用咆哮/通用金属声版本与机制驱动版本，响度匹配后盲听角色身份、状态可读性、动作因果及重复变化；有真实音轨前不报告效果提升。


## 单次冲击、反作用与受力链（2026-12-02）

- **E1 外部 Skill 对照。** 实际读取 [dylantarre/animation-principles 的 physics-intuition](https://github.com/dylantarre/animation-principles/blob/main/docs/02-by-thinking-style/physics-intuition.md)（Blob `b1a2ff248bf8fec0208a45a70a08df17987a0a7f`）。它用力、重量、惯性、弧线和跟随运动串联动画原则，优点是先问动作由什么力量造成；但「重物慢起慢停」「动作都要预备」「重力让一切走弧线」若当成普遍规则会过度简化。保留 force-first 思考，不照搬绝对化口诀、UI 动效内容或其示例文本；没有执行外部代码。
- **E2 专业动画资料。** Wayne Gilbert 的 Animation Mentor《Weight in Animation》章节（[Animation Tips & Tricks Vol. II PDF](https://content.animationmentor.com/pdfs/TipsAndTricks_Volume2.pdf)，2009，PDF pp.34–35）把重量表现归结为姿态、动作路径、平衡、时序和身体部位的先后响应，并强调重心与支撑；其 [2014 Body Mechanics 文章](https://www.animationmentor.com/blog/animation-tips-tricks-what-makes-or-breaks-a-good-body-mechanics-shot/)进一步把动作拆成由身体不同部位先后传递的可见力量链。另读 [Joseph White 推拉动作教程](https://www.animationmentor.com/blog/tutorial-animating-pushing-and-pulling-motions/)（2026-01-05，文字说明）：参考分析需考虑物件质量、表面摩擦、轮/滑动条件、杠杆、身体重心和手部接触持续；以及 [Natasha Krinsky 剑斗/战斗教程](https://www.animationmentor.com/blog/tutorial-animate-sword-fights-battle-sequences/)（2026-01-08，文字说明）：武器质量、接触阻力、刃口进入/退出时的速度变化、目标反应、接触穿插与摄影机可读性共同决定打击可信度。已读取公开页面正文/课程摘要，未观看完整教学视频，也未复制其动画工程流程。
- **现有内容差异。** 本仓库原[动作指导](../../video-scene-direction/references/action-direction.md)已有单人动作时间/惯性、双人共载、握点/支撑、接触反馈和高速战斗；缺口不是再讲一次重心或共同搬运，而是没有独立说明单次冲击时，接触点、目标约束、力量沿身体/结构的传递、反作用差异和受阻运动如何共同决定结果。
- **采用。** 在既有动作指导中增加[单次冲击、反作用与受力链](../../video-scene-direction/references/action-direction.md#单次冲击反作用与受力链)：先识别动力来源/方向、目标自由或锚定状态、受力链与支撑链、可见结果；区分自由目标、主动格挡/稳固支撑、固定结构、柔性目标及带支点长武器；说明接触阻力与释放后的速度变化，区分主动预备和意外反应，并要求镜头能证明接触点及支撑。新增的是导演推演与审片依据，不是新字段、提示词模板、物理模拟器或模型控制保证。
- **静态反例审查。** 手工核对五类情形：稳固持盾者受重击（力量传到手臂/躯干/脚下，不默认整个人飞退）；未预料的肩撞（目标反应从接触后开始，可转体或补步）；固定墙面受击（墙体不当作自由目标，反馈落在局部结构与施力者）；刀刃受阻后脱离（接触期间阻力改变运动，退出后才恢复动势）；软垫/弹性表面受压（压缩后按材料恢复或阻尼）。并反查原共载木箱、轻物递接、对称舞蹈、儿童动画与奇幻夸张不被新规则强制改成写实或失衡。以上是人工逻辑审查，不是独立 Agent 盲测或生成验证。
- **验证边界。** 仅修改动作指导正文和本研究记录；未改 H3 格式、提示词、声音、剪辑、路由、脚本或固定回归。未取得用户动作片段，未运行 H3、动画软件、碰撞/动力学仿真或实际摄影/动作捕捉；没有成片质量、模型遵循率或动作成功率数据。下一步若有实际打斗/推撞样片，按首次接触、最大受阻、力量传递、支撑响应和恢复五个阶段记录时间码，优先定位最早失配，而不是重写整场。


## 角色表演的主姿态、节奏层次与可读性（2026-12-02）

**本轮问题定位。** 原有 `performance-and-blocking.md` 已有表演触发、可见反应、身体受力、听者反应和连续状态；`live-action-performance.md` 已覆盖写实近景、潜台词、微表情、配音意图。真正缺口较窄：跨媒介角色（尤其动画/CG、吉祥物、受限面部或非人角色）缺少「主姿态变化—身体连接—次级动作—微停顿」的节奏层级，以及按目标机位检查姿态剪影/负空间的通用方法。不能再重复写一套情绪词或微表情词库。

**外部专业资料（E1/E2，实际读取页面正文/可见摘要）：**
- Animation Mentor，Natasha Krinsky，`Tutorial: Animating Emotion Through Body Language`（2026-06-30）：身体语言不只靠脸，肩、脊柱、手、脚和整体剪影都能传达表演；不同情绪的步态需要同时改变姿态、时序、节奏和承重，而不是只换表情。页面还说明简单面部 rig 更需要身体姿态承担叙事。https://www.animationmentor.com/blog/tutorial-animating-emotion-through-body-language/
- Animation Mentor，Anthony Wong，`Building Appealing Character Poses for Animation`（2026-04-07）：姿态评估关注意义、剪影、动作线和反向平衡；检查肢体负空间、视觉焦点、承重及目标摄影机角度；姿态须在三维上仍成立，不能为单一视角过度作弊。https://www.animationmentor.com/blog/tutorial-building-appealing-character-poses-for-animation/
- Animation Mentor，Dana Boadway-Masson，`10 Advanced Acting Performance Tips for Animators`（2021-03-09）：减少无意义姿态切换；主要情绪/思想状态决定主姿态，次级动作在主姿态内服务表演；动作与静止对比，避免每个对白重音都换 pose。https://www.animationmentor.com/blog/10-advanced-acting-performance-tips-for-animators/
- Animation Mentor，Dana Boadway-Masson，`Choosing the Best Poses for Your Acting Shot`（2017-10-11）：次级手势、肩/头动作与身体重量转移相连；微停顿可表现思考、反应和注意转移；身体参与及动作节奏层次让表演更可信。https://www.animationmentor.com/blog/choosing-the-best-poses-for-your-acting-shot/
- Ed Hooks，`Acting for Animators` 第五版 Routledge 页面/可见预览：可核对其表演结构 `Action → Conflict/Obstacle → Objective` 及「行动而非只描述情绪」的主张；本轮只核对了出版页面与可见预览/目录，没有声称通读全书。https://www.routledge.com/Acting-for-Animators/Hooks/p/book/9781032266473
- 外部 Skill：实际读取 `calesthio/generative-media-skills/skills/production/creative-direction/performance-direction/SKILL.md`（Blob `a865954eed5210609dbe263e16c26087aa888fdb`）。可迁移部分是 playable action、objective/obstacle/beat turn、按景别匹配手势尺度、区分真人/头像/电影角色/绑定动画的控制差异，以及 sound-on/sound-off/continuity QA。其 0–5 情绪强度、固定语速/手势数量等数值属于该 Skill 的工作启发式，未作为本仓库通用规则；特定 avatar/voice 平台控制也不迁移到 H3。

**与本仓库的关系及决策。** 现有真人专项已覆盖微表情和配音，舞蹈专项已有拍组与身体节奏，角色视觉设计已有运动中身份锚点；不重复增加这些内容。仅在通用 `performance-and-blocking.md` 新增「表演主姿态、次级动作与静止节拍」：内部先找角色当前行动/阻力/策略变化，再选关键主姿态；以身体连接和重心承接次级动作；仅在思考/注意转移处使用可选微停顿；按远/中/近景、非人身体和目标机位检查剪影、动作线、负空间与信息可读性。H3 编译时只保留镜头能看见的动作和必要反应，不把内部表演分析术语变成新模型字段。通过 `execution-plan.md` 增加跨媒介表演风险路由，使 H3 提示词流程在需要时加载此专项，而不是默认读取整份研究档案。

**反例审查（人工逻辑审查，不是模型生成测试）：**
- 写实对话近景：主姿态可保持，变化落在视线/呼吸/唇颌，不强制扩大肢体动作。
- 动画/CG 中景：身体剪影、重心和一个清楚手势先表达意图，微表情只作补充。
- 非人/受限面部角色：用其真实可动器官、身体朝向和运动节奏表达，不套人类眉眼。
- 舞蹈/高速打斗：动作连续性和节拍优先，不机械插入微停顿。
- 固定机位产品展示/静态写真：不为「角色表演」强加心理冲突或额外手势。
- 夸张卡通：允许更强动作线和姿态，但不把夸张程度强加给写实媒介。

**验证边界。** 本轮修改两份既有生产文件（表演专项、统一执行计划）及研究/状态记录；未新增字段、模板、脚本、检查器或固定测试。手工检查章节位置、路由目标和上述反例的适用边界；未运行 H3、ComfyUI、动画软件、独立 Agent、真人拍摄或盲评，没有实际生成质量提升数据。下一步若取得用户样片，优先对照「只有情绪词/动作堆叠」与「主姿态+一个策略转折+必要次级动作」在同一工作流、参考和种子下的结果；没有样片时不把该方法升级为已验证的 H3 控制技巧。


## 衣发、饰品与服饰附属物的重叠运动及接触（2026-12-02）

**定向专业资料：**
- **E2 — Animation Mentor，Nathaniel Seymour，`Tutorial: How to Animate Secondary Motion`（2026-03-23）。** 明确次级运动是主驱动开始或停止后仍在发生的附属运动；先建立头部/身体主动作，再分层处理头发、软组织和耳朵；不同发束可以沿弧线、以错开的时序响应；附属部分在主体收势后继续运动，再逐渐稳定。文章还明确举出耳环、眼镜、帽子和装甲板可用小幅延迟及收势增强动作重量。https://www.animationmentor.com/blog/tutorial-how-to-animate-secondary-motion/
- **E2 — Animation Mentor，Nathaniel Seymour，`Tutorial: How to Animate Overlap and Follow-Through`（2025-10-10）。** 区分 overlap（各部分以不同时间响应领动部分）与 follow-through（主动作停止后附属部分继续运动）；建议先建立主体的时序、弧线和意图，再叠加尾巴/附属物运动；过量会显得漂浮，过少会僵硬；剪影和负空间需保持清晰。https://www.animationmentor.com/blog/tutorial-animate-overlap-and-follow-through/
- **E2 — Autodesk Maya 2026，`Constraining Nucleus objects`。** 官方 nConstraint 说明可限制或固定 nCloth/nHair 等对象的运动，例如把衣物肩带固定在肩部、把头发约束成马尾。它支持「固定佩戴点与自由运动部分分开」的结构判断；这是 DCC 仿真工具能力，不代表 H3 有同类约束接口。https://help.autodesk.com/cloudhelp/2026/ENU/Maya-SimulationEffects/files/GUID-FAD8F763-5E3D-4872-8773-CE095E3BDFD6.htm
- **E2 — Autodesk Maya 2024，`Set nCloth properties`。** 官方工作流将碰撞、摩擦、拉伸/弯曲阻力、质量、空气阻力、重力和风作为不同影响因素；本仓库只把它们转译成材料差异、固定点、接触、外力和响应，不写入未经验证的 H3 数值或求解参数。https://help.autodesk.com/cloudhelp/2024/ENU/Maya-CharEffEnvBuild/files/GUID-B037004E-0DD5-4231-8958-AA67A08E51E5.htm
- **E2 — Blender 5.1 Manual（开发版页面，需注意并非稳定发行文档），`Collisions`。** 页面说明衣料与角色/环境碰撞、自碰撞和摩擦的职责；仅增大碰撞距离虽然可能减轻穿插，却可能让衣料看起来悬浮。该点作为 DCC 诊断提醒，不作为 H3 参数建议。https://docs.blender.org/UATEST/manual/en/dev/physics/cloth/settings/collisions.html
- **既有 E1 资料复核范围。** 本仓库此前记录过 Scenario Blender Hair、Blender Clothing、Maya FX 的专业 Skill，分别涉及发束大形、衣物结构/碰撞及尺度/输入验证。本轮不重复抄录其工作流或引入 DCC 脚本，重点补充导演层的时序、佩戴点与跨镜状态。

**现有规则与具体缺口。** `material-and-surface-behavior.md` 已有发根/主发束、衣料固定点、自由边、材料挺度、风雨状态与起中收轮廓；`action-direction.md` 已有主动作惯性、受力和余势；`performance-and-blocking.md` 已有关键道具归属与佩戴点；拟音专项已覆盖衣料和接触声。缺口不是再写一次「有惯性」，而是没有明确区分 overlap 与 follow-through，也没有把饰品分成固定佩戴、铰接活动、悬挂摆动及剧情允许脱落；衣料与身体/道具/自身的穿插和接触验收也未形成直接操作段落。

**采用与边界。** 在既有材质动态章节补充主动作先行、不同附属部分错峰响应、余势逐渐收稳；增加固定/铰接/悬挂/脱落四种连接状态及项链链条与吊坠的不同运动；区分贴身层、外层、硬挺件与自由边，补充外力、接触、穿插和跨镜摆动阶段继承。按远/中/近景安排验收。角色设计页仅增加指向材质动态的交叉链接；统一执行计划原有「表面质感、衣发动态、天气及特效融合」路由已足够，不重复增加路由。H3 正文仍只写可见的驱动、固定点、接触、响应与收势，不增加模型字段、不写 DCC 求解参数、不声称 H3 在运行布料/毛发模拟。

**反例审查（文字层面）：**
- 短发、紧束发、发夹固定的发型：保留发根与固定点，不强加大幅摆动。
- 牢固眼镜、耳钉、帽子、固定扣件：随佩戴部位整体移动，不当作悬挂件。
- 耳坠、长链、流苏：只在真实连接点摆动；遮挡后仍保持佩戴侧和归属。
- 贴身制服、硬挺皮革/护甲：不套用宽松披风的飘动幅度。
- 无风静态镜头：不添加持续风动；风、头转和身体运动分别有来源。
- 雨湿头发或衣物：延续既有湿润状态，不随切镜自动恢复干燥。
- 夸张卡通、舞蹈、动作片：可按风格强化或简化，但主动作清晰且附属运动有原因。

**验证边界。** 仅做来源阅读、既有规则差异分析、文本修改与反例审查；没有运行 Blender/Maya、布料/毛发仿真、H3/ComfyUI 生成、独立 Agent 或盲评。没有成片证据、穿插率、模型遵循率或质量提升数字。下一步只有在获得实际样片/可用 DCC 时，才按相同主体动作对照不同附属运动写法，并检查固定点、方向、接触、余势和收势；否则不把导演原则升级成已验证的 H3 控制技巧。


## 场景纵深分层、摄影路径与焦点交接（2026-12-02）

**定向专业资料：**
- **E1 — Jay Holben，American Society of Cinematographers，`Where Do You Put the Camera?`（2020-01-26）。** 文章把机位、画框和入画对象视为叙事语言；实际走位决定摄影机位置，摄影运动应受人物动作/感受和场景地理关系驱动；广景与过肩镜头可建立地理关系，跟随人物穿越空间的运动镜头也能建立地理，而不必一律使用大全景。https://theasc.com/post/shot-craft/where-do-you-put-the-camera/
- **E1 — Gregg Toland, ASC，`Realism for Citizen Kane`（原刊 1941-02，American Cinematographer 于 2023-09-01 重刊）。** 摄影师回顾《公民凯恩》时说明，场景被设计成叙事组成部分而非纯背景；预先规划机位和构图，使本可分切的动作在同一长镜中分别发生于极近前景和远处背景；布景、摄影机高度/角度、灯光与深焦需要一起设计。该案例是特定制作方案，不把深焦或实体天花板当作所有作品的必选规则。https://theasc.com/article/realism-for-citizen-kane/
- **E1 — Jennifer Van Sijll，`Cinematic Storytelling: The 100 Most Powerful Film Conventions`，可访问样章第 14–15 页（Rack Focus / The Graduate）。** 样章把拉焦定义为清晰面从一个纵深平面转至另一个平面，并以《毕业生》示例说明焦点变化可以揭示画面中已存在但暂时不清晰的人物，并延迟/强调角色的认知反应；作者提醒该手法对揭示强调很强，应谨慎使用。本轮仅读到样章相关页，不声称通读全书。https://www.cinematicstorytelling.com/uploads/3/5/1/5/3515140/cinematic-storytelling-sample.pdf
- **E1 — David Bordwell、Kristin Thompson、Jeff Smith，`Film Art: An Introduction` 第五章可访问 PDF 节选。** 节选区分选择性对焦对注意力的集中与深焦允许多个平面同时可读，并说明拉焦可把注意力从前景转至背景。只使用可访问章节节选，不扩展为对全书的通读声明。https://files.commons.gc.cuny.edu/wp-content/blogs.dir/8374/files/2019/08/David-Bordwell-Kristin-Thompson-Jeff-Smith-Film-Art_-An-Introduction-Chapter-5-ok.pdf
- **E1 — HSM University，CINE-301 Lesson 5 `Depth staging and composition in motion` 与 CINE-101 Lesson 3 `Lenses, focus and focus pulling`。** 检索可见课程内容将遮挡、相对尺寸、线性/大气透视、焦点、明暗与运动视差列为深度线索，并强调拉焦需由叙事触发、与动作/对白对时。页面正文抓取不可用，故只将检索可见内容作为辅助线索，不把它列为唯一依据。https://www.hsmuniversity.org/us/course/cine-301-shot-design-and-coverage/lesson-5-depth-staging-and-composition-in-motion ；https://www.hsmuniversity.org/us/course/cine-101-moving-image-production-i/lesson-3-lenses-focus-and-focus-pulling

**与现有规则的关系及具体缺口。** `production-design.md` 已要求前景物件可承担遮挡、揭示、视差或尺度，`spatial-continuity.md` 已建立共同场景、地标、机位路径和真实平移视差，`camera-and-cutting.md` 已区分位移/转动/变焦并讨论景深、视场和焦点，`cinematic-shot-plan.md` 已有动态构图、观察任务和注意力交接，`look-design.md` 已覆盖前中后景、光色与视觉主次。缺口不是再列一遍深度线索，而是缺少两项可执行交接：场景设计时分别明确前景/中景/背景在当前镜头的任务；焦点变化时明确起始平面、事件触发、目标平面和辨认停留。另缺少将这些联合风险集中路由到已有责任文件的入口。

**采用与边界。** 在 `production-design.md` 新增「前景、中景与背景的叙事分工」：前景按需承担框景/尺度/遮挡/视差，中景承载主要表演和接触，背景建立地理、入口出口、光源及必要次级行动；用起幅、转折、落幅检查遮挡和信息揭示，不强制每镜填满三层。在 `camera-and-cutting.md` 新增「景深选择与焦点交接」：按同时可读的信息选择深焦或选择性对焦；拉焦写清起始平面、触发、目标平面和停留；区分跟焦与叙事性移焦，避免用焦点变化代替解除遮挡。只在 `execution-plan.md` 增加一条联合风险路由，指向上述既有专项、空间推演与动态构图。H3 仍只描述可见结果，不新增字段、镜头表、数值控制或模型能力承诺；既有平面动画、纯背景、产品展示和固定机位不强制三层或拉焦。

**反例审查（文字层面）：**
- 纯色/抽象背景、二维平面动画：不强加真实纵深、视差或虚构布景。
- 对称产品台、舞台正面或刻意扁平构图：允许中景主体与干净背景，不为层次加入无关前景。
- 前景遮挡关键动作/面部/道具：移动遮挡或改机位，不让「有前景」优先于信息可读。
- 前景和背景两处动作同时重要：优先深焦或调整场面调度，不用拉焦隐藏其中一项。
- 对话或静态写真没有注意力转移：保持原焦点，不为炫技移焦。
- 目标被实体完全遮住：先让人物/摄影机移动或遮挡解除；拉焦不能穿透实体。
- 主体沿纵深移动：持续跟焦不误写成叙事性焦点交接；摄影机平移与焦点变化分别判断。

**验证边界。** 本轮完成外部专业资料定向阅读、现有规则差异审计、文本补充、路由及反例检查；发布后结构复核发现「摄影距离与人物关系」标题和原正文被新焦点章节隔开，已在提交 `4ffe79138f6337e1edf06143a2d66de8edcbe7e6` 将原正文恢复到原标题下，并复核章节顺序；此修正未改原摄影内容或 H3 格式。未执行 H3/ComfyUI、实体摄影、镜头测试、独立 Agent 或观众盲评。没有实际生成质量、空间一致性、焦点遵循率或观众注意力数据。下一步有样片时固定场景/人物/动作/机位路径和生成设置，对照「只写电影感/三层形容词」与「分层职责+可见遮挡/视差+必要焦点交接」；逐帧记录近远地标相对运动、首次揭示、清晰面变化和主动作可读性。若无样片，不把导演原则宣称为 H3 已验证控制能力。


## H3 直达写词质感、官方运镜词表与三层立体声对齐（2026-12-06）

- **本轮问题定位。** 检查本机 1160 `skills_1160.py` 实际加载切片（仅自动加载 `h3-visual-prompting/SKILL.md` 与 `references/shot-enhancement.md`，单文上限 `32 * 1024` 字节）及直接写词入口，发现其偏重交付结构、切点、槽位与防错清单，而缺少可直接执行的画面质地与声画细化约束：未内置 MiniMax 官方 12 类运镜词表及幅度/速度省略规则，缺少「光源方向/软硬/冷暖 + 表面材质反差 + 副运动 + 物理化情绪」替代空词的方法，`T2VA/I2VA/FL2VA/L2VA` 也缺少细节密度基线与 `overall_soundscape`/`non_diegetic_music` 的具体句式要求，导致直接生成正文易退化为语法合法但画面发干的骨架句。
- **在线公开与官方核对（E1/E2，未运行外部代码或成片生成）。**
  - MiniMax 官方提示词仓库 [h3-prompt-writing](https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/h3-prompt-writing/SKILL.md)、[base-en.txt](https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/h3-prompt-writing/references/base-en.txt) 与 [ref-en.txt](https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/h3-prompt-writing/references/ref-en.txt)：核实 §3 三类关键帧叙事曲线（`I2VA` 首帧锚定递进、`FL2VA` 单镜缩小差异落回尾帧、`L2VA` 前置兼容收束至末图）、§4.3 官方 `Motion type + Amplitude + Speed` 词表（区分 `Push/Pull` 与 `Zoom`，省略中等幅度/速度）、§4.6–4.7 `overall_soundscape`（1–4 句，非显式纯静音不写 `N/A`）与 `non_diegetic_music`（1–3 句写乐器/节奏/动态，不用抽象情绪词）、以及 `Ref2VA` 生成任务 `350–500` 英文词常态范围。
  - [ComfyUI MiniMax H3 Prompt Guide](https://docs.comfy.org/tutorials/video/minimax/minimax-h3-prompt-guide)（E2）：确认把运镜自然嵌进动作句（不堆砌句末标签）、开场先行建立光源/气氛、以及区分画内引号原字与 `<d>` 人声标签的官方要点。
  - 公开 Seedance 2.0/2.5 提示词工程资料与官网方法综述（火山方舟 / BytePlus / fal.ai 指南摘要，E1/E2）：交叉印证用实际光源方向、冷暖对比、材质响应与具体物理音效取代 `cinematic`/`dramatic` 等无效形容词。
- **采用与落点（未复制下游复杂调度）。** 直接补强 `.agents/skills/h3-visual-prompting/SKILL.md`、`.agents/skills/h3-visual-prompting/references/shot-enhancement.md`、`references/h3-formats.md` 及 `references/camera-control.md`（修正其末段英语对照并与官方运镜语法对齐）；保持 `SKILL.md` 与 `shot-enhancement.md` 远低于 1160 `32 KB` 单文档上限，不跨目录在 `short-video-supervisor/SKILL.md` 重复维护同一套规则。在 [回归案例](../../short-video-supervisor/references/h3-regression-cases.md#t2va-提示词质感与声画密度升级回归2026-12-06) 新增同输入雨夜敲门 T2VA 平庸稿 vs 升级稿对照与格式检查。
- **验证边界（E3 静态通过，E4 未测）。** 完成正文对比与全仓检查/单元测试，未执行 ComfyUI 渲染、Qwen3-VL/H3 模型前向或真人盲评；不宣称已实测提升出片画质或动作遵循率。实际有样片条件时，固定种子、步数、分辨率与参数，将「同输入旧写法」与「新增光影材质/副运动/官方运镜/具体声景音乐」成对出片比较首中末帧及 32 kHz 音轨。

## V10 源码校准与首次 15s 9:16 Ref2VA 实跑观察（2026-12-06..07）

- **本地代码核对（E1）：** 实际读取本机 `ComfyUI-JZL-MiniMax-H3`（`nodes_short_drama_creator.py`、`sheding/ref_compile.py`、`sheding/creator_shot_rules.py`、`support_llama/presets/minimax_*.py`）及 `ComfyUI/comfy/text_encoders/minimax.py`：确认 V10 `短剧创作` 节点时长支持 `4–20` 秒步进、已移除参考视频输入（仅吃图+音）、穿透模式按 `类型+字母` 精确查槽（不翻译 `@槽位`）、`AUDIO_INSTRUCTION` 合法前缀包含 `音色/配乐/念白`、官方 `<Audio N>` 定义行不写主观音色词、以及 `[Shot 1]` 段首留 ~1 秒画面铺垫再出现 `<d>`。据此修补 `check_h3_prompt.py`、`ref2va-dialogue-1160.txt`、`h3-formats.md` 与 `h3-batch-production.md`，并将 `h3-regression-cases.md`（102 KB → 37 KB）与 `review-loop.md`（37 KB → 25 KB）按冷档案与样片复盘拆出 [2026-12 纵向回归档案](../../short-video-supervisor/references/h3-regression-archive-2026-12.md) 与 [样片复盘与配对试拍](../../short-video-supervisor/references/sample-review.md)。
- **单次 Ref2VA 实跑观察（E4，未做配对对照）：** 在本机 RX 9070 XT（16 GB VRAM / 24 GB RAM）使用 `Minimax-h3_Singularity_ref2va_v2_pruned_int8` + `pika_h3_flex_ref2va_v1_bf16`（1.0）+ `qwen3vl_32b_minimax_h3_int8_convrot` + `lcm/simple` 6 步运行 15 秒 9:16 `608×1056`（种子 `9096939865490935105`，耗时 `00:17:33`）：① 复合“上大头特写+下无头三视图”参考拆开映射后，身份、发卡、呆毛与赤足造型保住未分裂；② 四处可见偏差触发后续规则补入——`[Shot 2]` 同写头脚全入画与水线起幅 `Pedestal Up` 致 `06.25s–07.5s` 裁头、`[Shot 3]` 闭唇写在后句致 `10.0s` 首帧微张嘴、`[Shot 1]` 5.5 秒叠运镜+水涌+抬足滴水致 `03.5s` 趾间微粘连、以及 24 GB 内存跑 362 帧用 `int8_convrot`（25.3 GiB）换页耗时过长。以上均属于一次生成观察，音轨仅通过 `ffprobe` / `volumedetect` 验证非静音（32 kHz 立体声，均值 `-33.7 dB`）而未实听；新增 P1 规避规则与 `P01` 纸袋 A/B 均待同条件配对成片验证。
