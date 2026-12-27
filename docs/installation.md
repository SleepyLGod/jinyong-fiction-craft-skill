# 安装验证范围

[安装命令和按路径调用示例](../README.md#安装与验证)适用于完整目录。项目内安装时，技能名为 `jinyong-fiction-craft`，仓库名多一个 `-skill` 后缀。

## 已核对的环境

2026-12-27，macOS 26.5（arm64），Codex CLI 0.180.0。在独立 Git 项目中使用单独的 Codex 配置目录，未修改用户的全局配置。

| 检查对象 | 安装与文件核对 | Codex 发现结果 |
|---|---|---|
| v1.3.0 公开标签 | 不使用 GitHub 登录凭据克隆，40 个文件与标签逐一匹配 | 项目范围、已启用、无解析错误 |
| v1.3.1 发布候选 | 从待提交的 Git 文件树导出，46 个文件逐一匹配。无原书、无 Git 元数据的安装目录通过结构检查和 17 项回归测试 | 项目范围、已启用、无解析错误 |
| v1.4.0 发布候选 | 从待提交的 Git 文件树导出，53 个文件逐一匹配，含四份指南、七篇专题和 17 篇细读。安装目录无原书和 Git 元数据，通过结构检查和 20 项回归测试 | 项目范围、已启用、无解析错误 |

各次均核对相对路径与 SHA-256。在项目根目录启动 Codex app-server，经 `initialize` 和 `initialized` 后调用 `skills/list`，指定项目路径并设置 `forceReload: true`。返回的 `path` 均指向各自项目中的 `.agents/skills/jinyong-fiction-craft/SKILL.md`，`scope` 为 `repo`，`enabled` 为 `true`。

[v1.4.0 发布说明与下载](https://github.com/SleepyLGod/jinyong-fiction-craft-skill/releases/tag/v1.4.0)。v1.3.1 公开标签和下载包的核对结果见 [v1.3.1 Release](https://github.com/SleepyLGod/jinyong-fiction-craft-skill/releases/tag/v1.3.1)。

## 怎样判断是哪一步出了问题

- 找不到技能时，先确认在同一个写作项目中打开 Codex，`SKILL.md` 直接位于技能目录下。若有多个同名副本，核对实际路径。
- 能找到入口却打不开材料时，检查 `guides/` 和 `chapters/` 是否随目录一同安装。v1.4.0 起还需保留 `topics/`。再运行[维护检查](../README.md#维护检查)。
- 检查发现状态无需调用 `thread/start` 或 `turn/start`。本次没有让模型写作或执行 README 中的查例问题，也未手动检查桌面选择器。是否实际读取资料、是否按指定文体改稿，以及其他系统和全局安装的表现，均须另行验证。

参考 [Codex 技能位置](https://learn.chatgpt.com/docs/build-skills)和 [app-server 的技能列表接口](https://learn.chatgpt.com/docs/app-server#skills)。
