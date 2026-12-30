# 动画、动作捕捉、重定向
1. 输入：角色骨架、玩法状态机、动作清单（idle/walk/run/stop/turn/attack/hit/interact等按需求）、角色比例和限制，定义每动作起止、事件帧、root motion/in-place、循环、取消/打断、方向。
2. 先复用项目已验证动作，或许可 Fab/Mixamo/其他动画源；自定义复杂动作使用已授权的清晰全身真人片段/合法动作数据，Rokoko Video/Move AI等按实际授权与费用；正式高质量动捕优先，不从低质视频硬编动作。需要生成原创新动作时Blender/Cascadeur关键姿势与参考，不盲目堆帧，不复刻版权音乐。
3. Blender Graph Editor/Dope Sheet/NLA 或 Cascadeur AutoPosing/AutoPhysics修重心、脚滑、肩肘腕、落地/扭转、动作空间、过渡、循环；若骨架不同，先同姿A/T对齐再重定向、IK和根位移；动作60FPS不等于正确动作。
4. UE IK Rig/Retargeter/Animation Blueprint/BlendSpace/Montage/AnimNotifies、Control Rig按需；Roblox Animator 动画资源权限、R15或自定义rig；2D用Sprite/骨骼动画，Cocos/其他引擎按card。
5. 验收：原速视频对照、帧关键姿势、接地/穿模/人体或非人物种运动构造、游戏状态接缝及技能判定实打；动作源FBX、骨架、修整文件、事件表、导入设置、版本与许可。
https://cascadeur.com/help/tools/autophysics
https://dev.epicgames.com/documentation/en-us/unreal-engine/retargeting-bipeds-with-ik-rig-in-unreal-engine


## 当前步骤可用的示例提示词（按项目替换输入，不必让用户重述全部）
> 把[源动作/授权参考]重定向到已有角色，先同姿、同骨链映射，保留脚底支撑、重心、关节约束与根位移。用Blender/Cascadeur按实际骨架修正，输出原速对照及引擎验证。
