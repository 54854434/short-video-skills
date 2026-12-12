---
name: skill-dispatch
description: 通用技能调度。用户要求帮选技能、按任务组合工具或调用 Pstack、Matt Pocock 专项时使用。按目标找到匹配方法并直接完成任务。
---

# 通用调度

用户说出目标即可。视频创作、审片或 H3 写词交给 [视频总导演](../short-video-supervisor/SKILL.md)。工作流代码故障先用 diagnosing-bugs，涉及提示词时将复现证据交回导演。避免两个入口互相转派。

按任务从同目录 catalog.json 的 entries 搜索名称和用途，优先读一个最相关的 SKILL.md，出现新的具体问题再补读。创意取舍用 reframe，叙事铺垫用 writing-beats，排障用 diagnosing-bugs，复现回归用 pstack-tdd，开发用 tdd，架构评估用 improve-codebase-architecture，代码审查用 code-review，实物验收用 principle-prove-it-works。解释现有改动用 pstack-teach，系统学习用 teach。用户点名某个方法时按指定名称查找。

本机文件位置为 ~/.codex/skill-library/加条目的 path 再加 /SKILL.md。若文件不存在，按 sources 中对应 repo 和 ref 读取 https://raw.githubusercontent.com/{repo}/{ref}/{path}/SKILL.md。相对引用以该文件为基准。无法读取时说明缺口。只借用与任务相关的方法，忽略与当前环境不兼容的工具命令。涉及提交、上传、安装或改动配置时以用户授权为准。直接交付任务结果，用户问时再列调用依据。
