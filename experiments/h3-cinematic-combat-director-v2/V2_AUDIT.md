# V2 Audit — H3 Cinematic Combat Director

## Scope and safety

- Production baseline: `main` at `f030b40dac0a3b746aebdd0fe4f6f5d2e29ea58f`.
- Work branch: `experiment/h3-cinematic-combat-director-v2`.
- This package is isolated under `experiments/`; it does not overwrite any existing Skill, source file or production route.
- The four source files were user-provided conversation attachments: `CombatChoreographyLibrary.md`, `Field-TestedLessons.md`, `common_prompt.txt`, and `主提示词.txt`. They are not copied into this branch.

## Content-level corrections made

1. **Enemy-state continuity:** the initial three-beast group in Segment 2 is tracked explicitly: the lead beast collapses after losing its foreleg, the second remains down after ribcage damage, and the third is bisected and kicked through the column. Four fresh reinforcements enter at the end of Segment 2. Segments 3–5 track those same four; Segment 6 destroys those four. This clarifies the existing Segment 2 handoff that already introduced four fresh beasts.
2. **Weapon hand continuity:** Segment 2 visibly moves the right hand from rune-channeling back to the same hilt before the first cleave. Segment 3 keeps the greatsword in the left hand while the right hand throws the plasma lance, then visibly regrips the same hilt before the 360-degree cleave. Segment 4 explicitly releases the right hand from the two-hand grip while the left maintains control, then uses the right hand for lightning. Segment 5 opens the right fist and regrips the same hilt before the vertical charge.
3. **Readable 360-degree action:** Segment 3 specifies a planted pivot, one readable rotation and a stable forward-facing recovery; the four reinforcements are battered but remain alive for the next segment.
4. **One camera per shot:** hidden focal-length/platform changes were removed from the Segment 1 eye close-up/launch, Segment 2 split-body/kick, Segment 4 ground action, and Segment 6 impact/crater reveal. Each `[Shot]` block now describes one continuous platform and one fixed focal length; actual cuts occur at the shot boundary.
5. **24fps integer-frame timing:** cut points and internal timecodes are rounded from integer frame counts. Segment 2–7 retain the source-described 22-frame context + 240-frame performance + 12-frame tail (274 decoded frames, 11.4167s) as a project assumption from the original 24fps timebase. A seven-frame impact frame is 0.2917s; a ten-frame step-frame accent is 0.4167s.
6. **Official H3 field compliance:** the extra top-level `visibility_gate` and `reference_usage` fields were removed. Visibility is embedded in `detailed_description`; reference responsibility is embedded in `subject_definitions` and `retention_analysis`. The director sheet uses the six Ref2VA field names in order. The project-specific `& 10 &` separators and time-range shot headers remain director/1160 notes, not official H3 model syntax.
7. **Compiled example:** Segment 1 has a separate Ref2VA six-field example at `examples/segment-01-ref2va-compiled-draft.txt`, using `[Shot 1]` and `[Shot 2] At 00:04.500` syntax.

## Static checks performed

- Seven segments found.
- Each segment has exactly six top-level Ref2VA field names in the expected order: `subject_definitions`, `summary`, `retention_analysis`, `detailed_description`, `overall_soundscape`, `non_diegetic_music`.
- Each segment contains two director shot blocks; their durations fall within the 4.5–5.5s target, subject to millisecond display rounding.
- All displayed segment cut points and internal timecodes were checked against integer 24fps frame positions (nearest-millisecond representation).
- Each shot block was checked for multiple focal lengths and hidden internal camera cuts; the intended transitions are at shot boundaries.
- Segment 1 compiled example passed a local structural check for six-field order, `[reference generation]`, retention row, consecutive shot numbers and official cut-marker shape.

## Not verified

- The exact repository `check_h3_prompt.py` was not executed in this pass; the compiled example was checked against its documented field/shot rules with a local structural check.
- No actual Picture assets, slot counts, 1160 JSON, ComfyUI node graph or runtime logs were available for this package; asset binding and common-prompt injection are unverified.
- The 22-frame/12-frame context policy and output duration were not re-tested on the live local workflow.
- No H3 video generation, multi-segment continuity run, Foley generation, DAW mix, blind review or A/B test was performed.
- Therefore this is a content/format refinement, not evidence of improved generated-video quality.

## Next validation step

1. Confirm the actual 1160 workflow's global-prompt injection and segment frame handling.
2. Bind the real Warrior/Observer design references and verify Picture numbering for each segment.
3. Run the compiled Segment 1 Ref2VA example through `check_h3_prompt.py` and the actual workflow.
4. Generate only Segment 1 first; inspect character identity, camera path, hand state, fog response and dialogue silence before compiling/testing all seven segments.
5. Promote only after rendered evidence supports the changes; keep `main` untouched until then.

## Second-pass official Ref2VA and sound-field validation（2026-12-02）

本轮依据 MiniMax 官方 [Ref2VA full-reference guide](https://github.com/MiniMax-AI/MiniMax-H3/blob/main/skills/h3-prompt-writing/references/ref-en.txt)（Blob `7ae1b2d07d743fd2392258a96449be9e9e322d35`）复核仓库格式规则，并从本分支读取官方检查器 `check_h3_prompt.py`（Blob `70def59d3f54f26ba28796e4e8443038dd0156da`）及 `compare_h3_prompts.py`（Blob `f8e5527089f5f3ef7f5aa358570f5f809af3fe50`）。本地检查器文件的 Git Blob SHA 与仓库文件一致。

首次实际运行检查器发现 Segment 1 的 `<Subject 1>: fully_preserved.` 无效：句号紧跟关系标记，检查器读到 `fully_preserved.` 而非允许值。同步发现 summary 和镜头正文缺少已定义 Subject 标签，且动作同步的爪步、武器、冲击声只写在 `overall_soundscape`。已修正示例：保留分析改为带出现镜号和 `fully_preserved - ...` 的结构行；summary 与首个可见镜头引用 `<Subject 1>`；动作同步声音移入对应 shot 的 `detailed_description`，`overall_soundscape` 只保留持续环境底声。V2 Skill 模板及声音路由同步更新。

**实际验证：**
- Segment 1 官方检查器：`H3 ref2va: 1 segment(s), 6 fields per segment, 2 shot(s).`，退出成功。
- 可选 `--asset-counts` 条件测试使用假设数量 Picture=1、Video=0、Audio=0，通过；该数量不是实机槽位证据。
- H3 检查器单测 16 项、提示词比较单测 20 项，共 36 项本地离线测试通过；无模型生成。
- 另用占位 slots 的合成包装体测试 1160 wrapper parser，通过。它只证明包装标记/JSON 结构可解析，不证明真实节点、素材或 common-prompt 接线。
- 七段导演稿的一次性静态复核通过：7 段、14 镜、每段 10 秒新增表演、镜头时长 4.5–5.5 秒、24fps 时间码在 0.51ms 显示误差内对齐整数帧；Subject 保留行、summary/镜头引用和 14 条逐镜声音提示齐全。

本轮没有可用的真实 Picture 素材、启用槽位计数、1160 JSON/节点图、运行日志或本机 ComfyUI 环境。尝试 Git 克隆时运行环境无法解析 github.com，因此没有执行全仓 `scripts/check_repository.py`；这不影响 GitHub 连接器读取固定提交，但不能冒称本地全仓维护检查通过。没有 H3/ComfyUI 实际生成、HunyuanVideo-Foley、DAW、盲评或成片 A/B。

完整七段导演稿继续作为独立实验下载包，不进入生产入口或 main；分支只保存导演 Skill、全局 brief、Segment 1 编译示例、审计和状态。下一步必须取得用户实际 Warrior/Observer 图片槽位及 1160 工作流导出，核对 common-prompt 注入、解码/保留帧区间与真实输入数量后，才可授权运行 Segment 1。不得把占位包装测试或静态稿件当作真实生成证据。


## Third-pass full-segment compilation（2026-12-02）

本轮将七段导演稿分别编译为独立的官方 Ref2VA 六字段模型正文草稿。导演稿原文保持不变；编译只做格式转换：将导演镜头范围标题转换为官方 `[Shot 1]` / `[Shot 2] At MM:SS.mmm` 标记，并将三段 Observer 日语台词按官方语法写为 `<Subject 2> (S1) ... <d>[Japanese] ...</d>`。日语台词文本未改写。

**本地静态结果：**
- 七段独立 Ref2VA 正文均通过仓库同一份 `check_h3_prompt.py`：7/7，均为 6 字段、2 镜头、10 秒。
- H3 检查器及提示词对照回归测试：36/36 通过。
- 共 14 镜；每段新增表演 240 帧（10 秒，24fps）。
- 段 2–7 的项目假设仍为 22 帧上下文 + 240 帧新增表演 + 12 帧尾部 = 274 帧 / 11.416667 秒。此为原始资料和导演稿中的时间算术，不是本轮实机测量。
- 文本中的 Picture 标签需求：段 1、2、5、6 为 Picture 1；段 3、4、7 为 Picture 1 与 Picture 2。它们代表角色设计参考，不代表真实 1160 图像槽位已启用或顺序已验证。
- 三段日语对白均绑定 Observer 的同一说话者 ID S1；没有在 Warrior 的静默段落引入台词。

**新增的预检风险：** 编译后的 `detailed_description` 为 767–1,106 个英文词，超过 MiniMax 官方 Ref2VA 指南对生成任务通常建议的 350–500 词范围。检查器不执行词数限制，因此结构通过不等于提示词密度通过。应在真实生成前进行独立压缩审阅，或明确接受长稿风险；不得静默删除动作、换手、镜头或声音约束。

**仍然阻止实机提交的事项：** 未取得实际 1160 API JSON、真实 Picture 文件/槽位、节点连接与 common-prompt 拼接证据；未确认 22 帧/12 帧在当前工作流中的实际含义和输出裁切。故本轮只产出七段 Ref2VA 正文草稿与预检报告，没有提交 1160 队列，也没有生成视频、Foley 或混音。V2 仍为实验分支，`main` 未修改。


## Prompt ownership and technical workflow audit boundary（2026-12-02）

User direction: the user writes all creative prompts. The assistant's default scope is technical validation only; do not author, expand, rewrite, translate, compress, reorder or polish prompt text. Existing V2 prompt drafts remain experiment artifacts, not user-approved production inputs. For future user-supplied text, report exact-field/line PASS, WARN or BLOCK findings and keep the original unchanged unless the user explicitly authorizes a minimal edit.

Technical QA scope (no creative copywriting):
- Ref2VA six-field order and syntax; Subject, Picture, Video and Audio definitions and first-use/continuity references; relationship markers; speaker IDs and dialogue tags.
- Actual reference file count, type, role, slot index and mapping; compare against both official H3 model limits and any stricter limits imposed by the installed 1160 wrapper.
- Shot marker order, timecodes, requested duration, integer-frame alignment and actual output FPS; distinguish 10-second new action from any context/tail frames and from the final decoded/exported duration.
- Trace every text input node and concatenation edge; establish whether a global prompt is actually injected, in what order, and whether H3 Context-IR rewrites/expands the user text. If Context-IR is present, preserve the original input and expose the expanded result for user review; do not silently substitute it.
- Trace native H3 audio output, external Foley input/output, mute/replace/mix nodes, sample rate, channel layout and final mux path to detect missing or duplicated sound.
- Trace image loaders, filenames, batch order, node IDs, model/LoRA/conditioning, sampler or generation settings, VAE/decode, frame trim/crop and save/export path. Report only fields present in the actual workflow JSON; never infer a node ID from a template.

### Official H3 constraints consulted

Read MiniMax-AI/MiniMax-H3 README.md (blob e4d2f4351b1ed64f14c6249d71393ac69a47abdf) and skills/h3-prompt-writing/references/ref-en.txt (blob 7ae1b2d07d743fd2392258a96449be9e9e322d35) on 2026-12-02:
- H3 system overview states output duration 4–15 seconds, output frame rate 24 FPS, native audio 32 kHz stereo.
- H3-Base-Ref2VA states up to 9 images, up to 3 reference video clips (each 2–15 seconds, total ≤15 seconds), up to 3 reference audio clips (each 2–15 seconds, total ≤15 seconds), and no more than 12 files total across input modalities.
- The official Ref2VA writing guide says generation-task detailed_description is normally 350–500 English words; it is guidance, not a hard schema limit or a guarantee of quality.
- The official README describes H3-Context-IR as a preprocessing/orchestration stage that converts multimodal instructions into an intermediate representation and may supplement missing or underspecified semantic details. Therefore, if the user wants their exact prompt retained, the 1160 audit must establish whether this stage is used and how its expanded output is handled.

These are model-level public specifications, not proof that a particular ComfyUI/1160 wrapper exposes all inputs or uses identical limits. The current actual 1160 API JSON, enabled reference slots, and runtime logs are still absent. No node graph, prompt injection, frame trim, audio routing or real asset mapping has been verified. No queue or generation was started.
