# AI Game Dev Orchestrator / AI 游戏研发总控 Skill
版本 0.2.0（面向零基础独立开发者；离线脚本验证不等同真实项目执行）。
面向独立开发者、新手和团队；支持不同运行端、引擎、上架渠道、2D/3D、玩法类别、阶段和资源约束的组合。核心是 AI 导师式访谈、自然工序（无岗位墙）、按需知识卡、每一步具体操作及可复制提示词、WBS依赖/验收与交接。
## 使用
解压后保留 game-dev-orchestrator/ 文件夹。在支持 Agent Skills 的环境中，按客户端官方安装位置手动安装（无需联网脚本，平台路径可能不同）；本包不修改你的项目、不安装任何插件、不上传任何内容。也可将 SKILL.md 与相关卡直接发给开发代理。显式调用示例：
- "$game-dev-orchestrator 我想做一个微信竖屏2D休闲经营小游戏，完全零基础，请一问一答帮我先确定核心循环。"
- "$game-dev-orchestrator 接手这个Roblox项目，先检查既有任务，再从角色装备和多人玩法开始。只输出下一批WBS。"
- "$game-dev-orchestrator 使用UE开发PC端3D驯兽角色，目前只有2D三视图，请列出模型、骨架和蒙皮的具体工具级工作卡。"
## 结构
SKILL.md 核心入口；references/ROUTER.md 路由索引；core/、engine/、release/、genre/、pipeline/ 专业卡；templates/ 项目画像与任务表；scripts/route.py 可选离线路由助手；scripts/inspect_project.py 检查指定项目引擎标志与PATH命令存在性；scripts/wbs_next.py 验证任务依赖与候选下一步，三者均只读、无联网。
运行 `python scripts/route.py templates/project-profile.json` 会输出核心必读卡与已知缺口，填画像后给出候选选读文件与原因。不要全量读取。脚本不改项目、不联网；模型负责真实访谈和决策。
设计参考及工具官网链接留在相关卡；第三方工具、API、素材许可证和发布条件按实际版本/授权核验。与 dev-domain-knowledge 可选协作，但不依赖。

## 新手使用示例
安装后只需说「我有一个游戏想法，但不知道下一步怎么做」，Agent 应先问最值得确认的问题，之后按工序主动说明工具、给可复制提示词、实际执行方法和验收；不要求你成为制作人管理一组岗位。若当前Agent已连接所需工具且你已同意工作，就直接操作，不让你反复转发。
