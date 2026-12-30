# AI 游戏研发总控 Skill

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

[English](README.md) · [Skill 入口](skills/game-dev-orchestrator/SKILL.md) · [示例](examples/) · [更新日志](CHANGELOG.md)

**给零基础游戏开发者的 AI 研发导师。** 如果想独立开发一款游戏，却不知道从哪里开始、该用哪些工具、如何写具体提示词，可以让一个 Agent 按自然生产工序带你推进。不需要先学习游戏公司的岗位分工，也不需要管理一堆子 Agent。

## 核心功能

- 一问一答梳理游戏想法、目标玩家、参考游戏、玩法循环、范围与优先级。
- 根据运行平台、开发引擎、上架渠道、2D/3D、玩法类别、项目阶段和资源条件进行交叉路由。
- 渐进式披露知识库，只加载当前任务相关的专业内容。
- 从玩法设计、灰盒原型、可玩切片到角色/场景/道具建模、骨骼蒙皮、动画、UI、数值、测试、性能及发布。
- 每一步解释为什么、所需输入、工具选择、实际操作、可复制提示词、交付物、验收条件和下一步。Agent 能执行的直接执行，不能执行的明确说明最小人工操作。
- 接续已有项目时读取交接、保护已完成成果、识别阻塞和依赖；通过明确次数和停止条件的试玩闭环迭代。

## 安装

适用于支持 Agent Skills 格式的客户端。使用前请审阅 Skill；本 Skill 不会自动购买工具、安装引擎插件或上传游戏。

如果已安装 Node.js/npm，可通过 [skills CLI](https://github.com/vercel-labs/skills) 安装：

```sh
npx skills add KaiYe114/game-dev-orchestrator --skill game-dev-orchestrator
```

全局使用可添加 `-g`，安装时选择目标 Agent。手动安装：下载仓库，将整个 `skills/game-dev-orchestrator` 目录复制到目标客户端支持的 skills 目录。Codex 可使用项目 `.agents/skills/` 或用户 `~/.agents/skills/`；不同客户端路径可能不同。必要时重新加载或新建对话。

## 直接这样使用

```text
$game-dev-orchestrator 我想独立做一款微信2D经营小游戏，完全零基础。
请先一问一答帮我确定玩法，不要一开始就写代码。
```

```text
$game-dev-orchestrator 帮我接手已有的 Roblox 游戏。
先看最近交接和已完成工作，再给下一批可执行任务与验收证据。
```

```text
$game-dev-orchestrator 我准备做一款 UE 3D PC 游戏，现在只有人物2D三视图。
请告诉我生成3D、模型精修、绑定骨骼、蒙皮、动画及导入引擎的工具和具体操作。
```

## 覆盖范围

| 维度 | 内容 |
|---|---|
| 开发引擎 | Unreal、Roblox Studio、Cocos Creator、Unity、Godot、Web、自研引擎核验路线 |
| 发布渠道 | 微信小游戏、Roblox、PC/Steam、手机与Web |
| 美术 | 2D/2.5D/3D，人物、道具、环境、动画、UI、音效与特效 |
| 玩法 | 动作、射击、肉鸽、赛车、模拟经营、社交、生存、角色扮演、解谜、策略、塔防、多人等 |
| 工作模式 | 咨询、创意探索、Demo、完整游戏、续作、专项修复、上线 |

这是指导 Agent 的流程型 Skill，不是能直接取代游戏引擎的 SaaS，也不保证所有工具已连接或所有类型都已通过实机验证。主机及其他渠道需按官方要求核实。

## 结构与验证

核心入口在 [SKILL.md](skills/game-dev-orchestrator/SKILL.md)，39 张参考卡按需读取，配套项目画像、WBS、任务卡，以及三个只读 Python 辅助脚本。其作用分别是路由建议、工程标志检测、任务依赖检查，不联网、不修改游戏项目。

```sh
python skills/game-dev-orchestrator/scripts/route.py examples/wechat-2d.json
python -m unittest discover -s skills/game-dev-orchestrator/scripts -p "test_*.py" -v
```

实际测试边界见 [VALIDATION.md](VALIDATION.md)。欢迎通过 Issues 提交建议或 [贡献](CONTRIBUTING.md)。不要上传未公开的游戏素材、账号凭证或私人项目文件；第三方工具、素材及平台适用各自许可。

## 开源许可

本 Skill 的原创文档与辅助代码采用 [MIT License](LICENSE)；第三方工具及引用资源继续适用各自的许可。
