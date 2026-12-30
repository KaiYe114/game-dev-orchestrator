# Roblox Studio / Luau
1. 确认玩法类型、3D/2D UI、PC/移动/控制器、多人模式和平台体验。先用 Baseplate/模板、Part 灰盒、SpawnLocation、同服实际循环，后美术。
2. 客户端与服务端职责：ServerScriptService 权威规则/数据，ReplicatedStorage 共享 Module/Remotes，StarterPlayerScripts/StarterGui 客户端输入和表现；DataStoreService 按需持久化测试环境，避免真实玩家数据测试。RemoteEvent/Function 参数验证、限频，客户端不可决定奖励/伤害。
3. 小物件尽量 Studio Part/WedgePart/Union或 MeshPart，标准配色和材质参数；角色 R15/R6/自定义骨架依据当前机制；Accessory/Attachment 和 Animator；外部 MeshPart/FBX 资产须核对平台导入/骨骼限额，避免为了轮廓把全部资产做成高模。资产 ID 与可编辑源登记。
4. Lua(u) ModuleScript + Typed Luau 可用时保持数据驱动，属性/CollectionService Tags 定义交互，PathfindingService 用于 NPC，TweenService/ParticleEmitter/UI/Camera、ContextActionService 或平台适用输入机制；官方 Creator Hub/Studio 样例核查。
5. 环境：Terrain/Parts 模块化、PivotTo/CFrame/网格对齐、碰撞组、LOD/StreamingEnabled 按范围；可复用模型而非每关完全复制。
6. 测试：Play 与 Start Server 多客户端；触屏模拟+真机、服务器/客户端输出、微型性能与内存测试；保存后关闭测试重新开；验证 .rbxl/.rbxlx/仓库及已授权测试体验入口。不要擅自发布正式 Experience、购买资产或改线上 DataStore。
7. 协作：明确唯一 Studio 编辑器写者，Luau 文本/脚本可用分支并行；已有 Rojo 工作流则复用，不强制切换。证据：模型源、截图/录像、Luau 测试/输出、稳定玩法、未验证事项。
官方入口：https://create.roblox.com/docs ; https://create.roblox.com/docs/studio ; https://create.roblox.com/docs/scripting ; https://create.roblox.com/docs/projects/assets


## 当前步骤可用的示例提示词（按项目替换输入，不必让用户重述全部）
> 检查指定Roblox体验和Rojo/Studio连接，保留现有Place与Luau架构。根据确认的规则在测试副本使用Part灰盒，服务端校验奖励与占用，并验证Start Server多客户端/触控；不真实发布。
