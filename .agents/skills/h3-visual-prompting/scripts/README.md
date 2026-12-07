# H3 脚本检查器与版本对照指南

用于静态校验 MiniMax H3 模型正文及本机 1160 封装的确定性边界；动作物理可行性、景别语义与实际出片遵循度由[终审与样片验收](../../short-video-supervisor/references/review-loop.md)及实片核对。

## 格式检查器 `check_h3_prompt.py`

从 `h3-visual-prompting` 技能目录运行：

```bash
python scripts/check_h3_prompt.py prompt.txt --mode ref2va --duration 15 --asset-counts '{"Picture":1,"Video":0,"Audio":0}' --strict-reference-coverage --max-body-chars 6000
python -m unittest discover -s scripts -p 'test_check_h3_prompt.py' -v
```

### 默认检查项目（五模式通用）

- **模式与字段：** 支持 `--mode {t2va,i2va,fl2va,l2va,ref2va}`，验证字段顺序与非空（`T2VA`/`I2VA`/`FL2VA`/`L2VA` 为三字段，值须写在字段同行；`Ref2VA` 为六字段）。
- **原生关键帧首行：** `I2VA`、`FL2VA`、`L2VA` 校验官方对齐句括号写法、末镜 `Shot N` 一致性、`S.SS` 两位小数及 `--duration` 匹配、首行后空一行，且**拒绝套入 1160 `[SHOT_START]` 外层**。
- **镜号、切点与说话人：** 镜号连续从 `[Shot 1]` 起算；后续镜头以递增的 `At MM:SS.mmm` 开头；禁止非法 `(S0)` 说话人；每个 `<d>` 必须以 `[Language]` 开头，且 `overall_soundscape` / `non_diegetic_music` 禁放 `<d>`。
- **1160 封装与槽位：** 验证 `[SHOT_START]`..`[SHOT_END]` 与四段标记顺序；`T2VA` 要求三组槽位为空；`Ref2VA` 校验 `SCENE_INSTRUCTION`（限 `角色/场景/道具/分镜/其他`）、`VIDEO_INSTRUCTION`（限 `视频`）、`AUDIO_INSTRUCTION`（限 `音频/音效/音乐/音色/配乐/念白`）前缀类型与计数覆盖，并拦截穿透分段内残留的 `@角色A` 等未编译标签（`SCENE_INSTRUCTION` 为空且未启严格模式时保留穿透按名补绑定兼容）；省略 `--duration` 时若块内写明 `**时长**: N 秒` 也会自动按其核对越界切点。
- **格式卫生：** 拦截缺少 `[Shot N]` 前缀的孤立 `At MM:SS.mmm` 切点、`(word:1.5)` 权重语法，以及被 ```` ``` ```` 代码块围栏包裹的正文。
- **Ref2VA `summary` 与 `retention_analysis`：** `summary` 必须以官方 6 类方括号任务枚举（`keyframe completion` / `reference generation` / `video editing` / `video continuation` / `audio reuse` / `audio reference`，可 `+` 组合且不可重复）开头；`retention_analysis` 禁写 `(Sx)`，可识别单行条目仅接受固定英文标记：
  - 视觉（`<Subject N>` / `<Picture N>` / `<Video N>`）：`fully_preserved`、`partially_preserved`、`attribute_transfer`、`weak_reference`
  - 音频（`<Audio N>`）：`fully_copy`、`partially_copy`、`reference`、`weak_reference`

### 可选严格参数

| 参数 | 职责与边界 |
| --- | --- |
| `--strict-reference-coverage` | 仅适用 `Ref2VA`：要求 `subject_definitions` 独立标签恰好声明一次、在 `retention_analysis` 恰有一行，且每个已声明标签至少在摘要/正文/声音字段中实际引用一次，同时要求 `SCENE_INSTRUCTION` 槽数覆盖 `<Picture N>`。只作来源、嵌套在 `<Subject N>` 定义中的 `<Picture N>`/`<Video N>` 不强制单列 |
| `--asset-counts '{"Picture":1,"Video":0,"Audio":0}'` | 仅核对单个分段；三项均需传非负整数（Windows PowerShell 下也支持 `Picture=1,Video=0,Audio=0` 或 `1,0,0`）。检验正文中标签索引不越界，并要求 `I2VA`/`L2VA` 至少 `Picture >= 1`、`FL2VA` 至少 `Picture >= 2`。不读节点日志，不验文件名或语义职责 |
| `--max-body-chars N` | 按剥去 1160 元数据与 JSON 调度后的模型正文 Python Unicode 字符数做上限校验（非 token、字节或在线接口实际计费口径；未传时不猜上限） |

## 版本对照器 `compare_h3_prompts.py`

复用上述五模式结构、枚举与 1160 槽位/时长检查，默认锁定原生关键帧首行（确实要改对齐首行时传 `--allow-header`）。用法详见[局部修改与版本对照](../../short-video-supervisor/references/review-loop.md#局部修改与版本对照)，测试命令：

```bash
python -m unittest discover -s scripts -p 'test_compare_h3_prompts.py' -v
```
