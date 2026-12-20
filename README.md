# Mini Manager

一个让 Codex 主对话负责分工、复核和验收的项目管理 Skill。

你提供目标和边界。主控分配有限任务、检查提交和测试结果，再决定是否继续。默认一个对话写代码，另一个只读审查，适合希望控制并发和构建负载的个人开发者。

## 安装

在 Codex 中发送以下请求。

> 使用 $skill-installer 从 https://github.com/931813661-pixel/mini-manager/tree/main/skills/mini-manager 安装 Mini Manager。

也可以将 [skills/mini-manager](skills/mini-manager) 整个目录复制到 `~/.codex/skills/`，然后重新启动 Codex。有自定义 CODEX_HOME 时使用其 skills 目录。

## 使用

> 使用 $mini-manager，先只读审查这个项目，给我拆分计划和验收标准，暂时不要改代码。

> 使用 $mini-manager，执行已确认的计划。开两个工作对话，一个实施，一个复核。每 5 分钟检查一次，每跨过 10% 汇报。允许本地提交，不推送。完成后停止巡检。

> 使用 $mini-manager，排查图片编辑器首次拖动卡顿。先测基线，优化后对照画质、内存和帧间隔。保留原有手势和撤销行为。

> 本轮结束后停止派单，整理当前进度，把稳定版留给我手测。

## 进度示例

```text
███████████████░░░░░ 76% · 已验收 1/3 · 原计划 92% · 新增 1 项
```

[运行手册](skills/mini-manager/references/operations.md) 包含派单和巡检模板、计分规则与 JSON 示例。进度脚本使用 Python 3.9+ 标准库，仅读取你指定的文件。

## 能力边界

安装本身不会启动后台任务。多对话、定时唤醒、设备测试和外部服务取决于宿主提供的工具与权限。缺少相应工具时，主控应明确说明限制并在当前会话内执行可完成的步骤。项目记录和设备信息保存在自己的环境中。

[查看完整 Skill](skills/mini-manager/SKILL.md)
