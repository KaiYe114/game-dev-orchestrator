# 测试、性能、版本验收
Q01 针对核心玩法写主路径（启动→关键交互→结果→失败/重开→存档/退出）、必要反向/边界、资产完整性、引擎/设备。Q02 模块小测试＋集成，自动构建、编译、蓝图/脚本错误、数据规则、功能与截图；UE Automation/Functional Tests、Roblox Luau/Studio、Unity Play/Edit、Cocos真机等等按引擎，不重复全量试玩每小改。
Q03 确认持久化：保存关闭重开、新进程执行输入/动作/暂停、关卡和进度，避免只在编辑器临时生效。Q04 最初可玩循环即构建Development/独立包（目标平台工具允许时）实际启动，跑核心动作失败/重开/退出；QA标明PIE/模拟还是独立包。Q05 按目标设备实测帧率与帧时，16.67ms仅60FPS示例；CPU/GPU帧时、加载、内存/显存、低机型/发热/长时间稳定；定瓶颈再修LOD、材质、纹理、draw calls、tick/AI预算、对象池、异步加载和资源卸载。Q06 体验质检：固定镜头视觉对比、角色关节/穿模/脚滑、UI文本可读、碰撞/导航、音画事件、真人盲试玩；报告主体验证据。Q07 多人按需2/多客户端，延迟/断线/重复奖励/权威与恢复；实际公网与本地模拟分开。Q08 建P0阻塞/P1重要/其余表，每缺陷有复现、实际/期望、版本、修复证据；回归优先高价值常规场景；Beta锁定范围，权限/授权/发布规则另验。Q09 发布候选校验哈希、配置、干净环境启动、包含必需资源、回滚、版本；真实发布需用户授权。 
官方 UE https://dev.epicgames.com/documentation/en-us/unreal-engine/automation-test-framework-in-unreal-engine
https://dev.epicgames.com/documentation/en-us/unreal-engine/build-operations-cooking-packaging-deploying-and-running-projects-in-unreal-engine


## 当前步骤可用的示例提示词（按项目替换输入，不必让用户重述全部）
> 验证已确认构建的核心路径、重启/独立打开、存档、相关性能指标。记录具体版本、设备、实际/期望和证据；严禁虚报没运行的测试。
