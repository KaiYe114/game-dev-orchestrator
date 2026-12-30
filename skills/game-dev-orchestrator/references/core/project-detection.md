# 已有项目只读自动识别
优先读用户明确的项目根目录/目标子项目标识：UE .uproject/EngineAssociation、Unity ProjectSettings/ProjectVersion.txt、Godot project.godot、Roblox .rbxl/.rbxlx/Rojo *.project.json、Cocos Creator package.json/creator信息及设置、Web package.json内游戏库。多个项目/引擎歧义时报告证据而不是盲目选择。保留现有版本。
scripts/inspect_project.py只在用户指定的目录读小型明确标识文件和PATH命令存在性，不扫全盘、不读取令牌/项目私人内容、不联网或启动应用。PATH存在不代表工具可用，接入编辑器前检查版本和最小可逆读/测能力；MCP需在当前实际工具环境核对。已有工具符合要求就复用，收费、安装、升级、外部素材传输需用户授权。
