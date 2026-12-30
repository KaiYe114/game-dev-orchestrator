# 路由索引（只加载命中的文件）

四个轴独立交叉：运行平台 != 开发引擎 != 发布平台 != 美术维度。例：Android→Cocos→微信→2D；PC/手机→Roblox Studio→Roblox→3D；Windows→UE→Steam/本地→3D。不要根据 3D 自动选择 UE；根据已确认画像和真实项目。
- 导师入口/任务模式：core/mentor-flow.md；提示词：core/prompt-recipes.md；接手：core/project-detection.md；明确持续试玩：core/iteration-loop.md。仅相应任务加载。
- 核心必读（当前任务需要才读）：core/intake.md（访谈），core/stages.md（阶段门禁），core/work-management.md（WBS/Agent/交接），core/quality.md（质量、版本、权限、成本）。
- 引擎卡：engine/unreal.md（UE）、engine/roblox.md（Studio/Luau）、engine/cocos-wechat.md（Cocos/微信开发）、engine/unity.md、engine/godot.md、engine/web.md、engine/custom.md（自研/未覆盖，先查官网、现有项目）。
- 发布：release/wechat.md、release/roblox.md、release/pc-store.md（Steam/PC、本地安装包）、release/mobile-web.md（iOS/Android/Web/其他平台；主机平台要求需核实）。
- 游戏玩法可组合：genre/design-loop.md（通用核心循环）、genre/action.md（动作、射击、肉鸽、赛车、平台动作）、genre/sim-management.md（模拟经营、社交、休闲）、genre/survival-rpg.md（探索、生存、驯兽、RPG）、genre/puzzle-strategy.md（解谜、策略、卡牌、塔防）、genre/multiplayer.md（合作/竞技/多人安全，仅联机）。
- 资产与专项：pipeline/art-direction.md（美术规范）、pipeline/character-3d.md（3D 角色/怪物/蒙皮）、pipeline/props-3d.md（独立道具/装备/模块）、pipeline/environment-3d.md（室内外3D/PCG）、pipeline/2d.md（2D及2.5D）、pipeline/animation.md（动作/表情/动捕）、pipeline/ui.md、pipeline/audio-vfx.md、pipeline/narrative.md、pipeline/economy.md、pipeline/qa-performance.md、pipeline/analytics-liveops.md。
- 场景/任务不是玩法/平台子的唯一归属；交叉加载，例如 UE + 3D + 驯兽 + 角色绑定仅选择 UE、3D 角色绑骨/动作相关段落和必要通用卡。若是单纯制作2D角色概念，不读所有3D环节。
- 用户不确定平台：先比较适配性/成本/目标渠道，再请用户做决策。若现有项目，优先遵循已批准技术栈。替代工具按许可证/预算/可用性审查。
- 每个卡的步骤是建议流程，不保证每个项目都需要，不代表已完成。未来新增卡只追加索引和映射，不把全部内容塞进 SKILL.md。

- 用户明确要求真实参考案例时读取 core/cases.md，核对官方和第一方来源是否仍可用；不得把jam样品称为商业AAA证明。

- 专项卡中的示例提示词只是起点：每次根据项目画像、任务ID、实际输入文件与输出验收标准自动生成一条针对当前任务的完整提示词。工具已经可用时直接执行，不要求用户转发。
