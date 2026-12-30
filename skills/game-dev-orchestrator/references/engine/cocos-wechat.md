# Cocos 与微信小游戏开发
1. 确认 Cocos Creator 项目实际版本、2D/3D、横竖屏、小游戏而非小程序、目标微信基础库和低端真机档位。优先复用既有工程和依赖。
2. TypeScript/JavaScript、Scene/Node/Component/Prefab、Canvas/Camera、Resources/Asset Bundles；先做白盒核心玩法，将输入/逻辑/表现拆分；适配触摸ID、同时双指、系统中断、分辨率和安全区，不把网页鼠标行为当触屏通过。
3. 2D Sprite Atlas/TileMap/Spine或骨骼动画按需；3D从 Blender/Tripo 低模资源导入，FBX/GLB支持按版本验证；材质、阴影、骨骼更新与LOD按目标机衡量。WebGL与微信 runtime 区分，避免未经核对使用网页DOM或浏览器API。
4. 资源打包：构建微信小游戏目标，以 Cocos 构建产物为准；主包/分包/远程资源规则与当前官方限制核实，不将过时数字当定论。压缩纹理/音频、异步预加载、卸载资源，断网兜底、首屏。
5. 存档与授权：wx API或已有云/服务器按需选；正式联网、内容安全、隐私和账户权限先查官方文档；同项目/环境隔离服务端与测试数据，不擅自动真实云上传、审核或上线。
6. 开发阶段先 Web/模拟快速调试，真验收须微信开发者工具/真实手机（目标低中高档），记录启动、触摸、切后台恢复、发热、内存、帧时、包大小、场景或多人（按需）。Web成功不能代替微信。
官方入口：https://docs.cocos.com/creator/ ; https://developers.weixin.qq.com/minigame/dev/guide/


## 当前步骤可用的示例提示词（按项目替换输入，不必让用户重述全部）
> 识别Cocos版本和微信项目配置，仅在测试构建验证目标触摸输入、分包和性能。保留现有工程与资源，输出真实微信测试证据及尚未真机验证项，不直接提交审核。
