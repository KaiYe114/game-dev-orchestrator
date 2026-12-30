# Unreal Engine（UE）引擎专项
输入项目画像、UE实际版本、目标设备、玩法和现有工程。推荐仅在真实支持/可用时：
1. 用模板建最小工程（Third/First Person）；需求复杂再选 Lyra 样板与 Gameplay Ability System；配置 C++ SDK/IDE、蓝图、编译、Git LFS 或 Perforce；uasset/umap 二进制单写者，Saved/Intermediate/DerivedDataCache 按项目规范忽略。
2. Unreal MCP（官方 Experimental）：先在隔离测试场验证能列 Actor、创建修改、保存/重开、读蓝图/材质、测试。Codex 接入 UE Editor 时查支持的 Toolsets；C++ 源代码由源码工具编辑，Editor Python 做导入/资产编辑等自动化，不是 Runtime 逻辑；不能假设所有版本支持。不要给外网暴露 MCP。无 MCP 时用编辑器 UI/C++/UE Python/命令行，事先写可撤销步骤。
3. 操控 Enhanced Input, CharacterMovement, Controller/Pawn/Camera；GameMode/GameState/PlayerState 界限；Blueprint/Components/Interfaces、Data Assets/DataTable/Tags 驱动；简单游戏避免无用架构。
4. 动画：FBX Skeletal Mesh/Physics Asset、AnimationBP、BlendSpace、Montage/Notifies、IK Rig/Retargeter、Control Rig（见角色与动画卡）；静态资产正确尺度碰撞。
5. 地图：白盒 Modeling Tools，Level Instances；Landscape/PCG 适合规则化内容，World Partition/HLOD 大图才选；Nanite/Lumen按目标设备；NavMesh/AI Perception/StateTree/BehaviorTree。
6. UI 使用 UMG，手柄/多平台按需 CommonUI；声音 MetaSounds/Sound Cue；VFX Niagara；演出 Sequencer。每项事件绑定到实际运行时。
7. 测试：保存重开，Automation Test/Functional Tests，PIE 和 Development 包实际启动，UE Insights/stat unit/stat gpu，对目标设备测性能；UAT BuildCookRun 包装留存日志、后续发布需批准。
8. 验收证据：源/内容路径、编译或蓝图保存、截图/录像/游戏日志、独立包标识、目标设备数据；不把编辑器通过当独立包合格。
官方：
https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor
https://dev.epicgames.com/documentation/unreal-engine/working-with-pcg-and-llms-using-unreal-mcp-in-unreal-engine
https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-engines-systems-and-workflows-overview-for-unity-developers
https://dev.epicgames.com/documentation/en-us/unreal-engine/build-operations-cooking-packaging-deploying-and-running-projects-in-unreal-engine


## 当前步骤可用的示例提示词（按项目替换输入，不必让用户重述全部）
> 检测指定UE项目的版本、入口、MCP/CLI可用性。保留现有版本与源文件，先在隔离测试图修改一个可撤销Actor并保存重开。以占位角色跑核心循环和独立Development包，不未经确认安装插件。
