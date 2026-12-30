# 3D 人物、怪物、可动角色（工具级 SOP）
必须选择适用于目标引擎和维度的步骤；现有角色无需从头生成，先审现状。详细步骤编号可直接成为 WBS。
| ID | 输入与工具/操作 | 输出/验收 |
|---|---|---|
| C01 | 访谈角色身份、性格、功能、服饰、体型、运动结构、风格板、身高/相机视距；用ChatGPT/Gemini讨论 | Character Brief，玩家及功能明确 |
| C02 | ChatGPT Images/Gemini生成多个全身正面候选，由用户选唯一母本 | 正面概念 |
| C03 | 以母本生成正交正/侧/背，必要左右四视图，固定A/T pose、相同尺度、手脚全显、纯色背景；用Krita/Photoshop/GIMP局部修正 | 对齐三/四视图 |
| C04 | 单独做脸/手/服装/附件局部参考；未来可动、可换装或手持部分分件规划 | 细节图与拆件清单 |
| C05 | Tripo Multi-View输入参考；Smart Mesh P2.0四边形低模可选，HD 高模用于细节；可选Meshy比较，查看白模+线框+材质，不仅看正面 | 多视角一致初始模型 |
| C06 | Tripo Studio导出GLB/FBX/OBJ或DCC Bridge至Blender；插件直接调API需凭证/费用授权，非必要。保存源PNG和原生导出 | .blend副本及原始素材 |
| C07 | Codex用Blender内置Python/已许可工具检查单位、轴、原点、材质/法线；Edit/Sculpt精修脸、手、发束、身体；固定相机多角度和参考比对 | 白模轮廓验收 |
| C08 | 分离身体、服装、鞋、头发、可动附件及道具，精确调整枢轴和可换装层，适用的UI/动画插槽 | 部件名与可编辑网格 |
| C09 | Blender Retopology：清非流形、重复点、坏法线；用Shrinkwrap、手工关节环线、可选Quad Remesher等；不要只Decimate破坏肩肘等边流 | 可变形低模、线框图 |
| C10 | 标记UV seam、Unwrap、Pack，checker核对拉伸、接缝、纹理密度与目标预算 | UV Atlas |
| C11 | 保留高模；Blender Bake 或Substance Painter烘焙高低模Normal/AO等，检查接缝/cage错误 | 烘焙贴图 |
| C12 | Tripo纹理/Blender/Painter精修PBR Base Color/Normal/Roughness/Metallic/AO；三渲二按Art Bible作色带、描边、眼睛与材质实例；检查不同灯光 | PBR或风格化纹理，材料槽稳定 |
| C13 | 已有验收骨架优先；新的人形用Rigify/可选Auto-Rig Pro；非人形用对应Meta-Rig/自建；Tripo/Mixamo auto rig可作起点，但Mixamo仅双足人形 | 骨架计划、兼容动作列表 |
| C14 | Rigify Meta-Rig对肩胯、脊柱、膝肘脚、手指、对称，生成Rig，保留metarig，区分控制骨与deform bones，校验IK/FK | 可编辑完整骨架 |
| C15 | Armature Deform/Automatic Weights；服装可先转移身体权重/独立权重；Weight Paint精修肩、肘、腕、髋、膝、脚，归一化、清异常、保体积 | 蒙皮网格 |
| C16 | 逐项测试深蹲、抬臂、肘膝弯曲、转身、跑停、抓握；检查关节塌陷、穿模，退回拓扑/权重或Corrective Shape Key；极端动作不套错误结构 | 多姿态验收图/视频 |
| C17 | Face Shape Keys/Morph Targets（眨眼、表情、口型）或面部骨骼；头发/衣服按需物理，测组合与碰撞 | 表情库 |
| C18 | 按动画卡取得/清理动作、root motion/in-place、循环、重定向；统一骨架与命名 | 动作源与修整数据 |
| C19 | 导出引擎兼容FBX/GLB（确认支持）、deform骨/动画、纹理/Morph；不要误导控制骨为变形骨；保留原.blend | 导出清单 |
| C20 | UE Skeletal Mesh/Physics Asset/IK Rig+Retarget/AnimBP；Roblox R15/自定义 rig/Animator 和附件；Cocos/Unity/Godot按引擎卡核对导入 | 实际引擎中可驱动 |
| C21 | 运行时检查碰撞、行走/攻击/触发、脚底/穿模/动画切换、材质、LOD和真实性能 | 目标设备角色验收 |
| C22 | 归档概念/原生.blend/中间网格/纹理/骨/动作/导出/引擎ID/资产许可/截图与未验证项 | 资产PASS需证据；原件不可覆盖 |
替代工具不是强制购买；如已存在符合标准的模型/权重/动画只修失败环节。外部生成不默认上传私人素材或收费API。
官方参考：https://www.tripo3d.ai/product-doc/studio/model-generation/multi-view-to-3d
https://www.tripo3d.ai/tutorials/mesh-game-character-p-2
https://www.tripo3d.ai/help/features/how-to-export-and-import-to-dcc-tools
https://docs.blender.org/manual/en/5.3/addons/rigify/basics.html
https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html
https://experienceleague.adobe.com/en/docs/substance-3d-painter/using/baking/how-to-bake-mesh-maps
https://dev.epicgames.com/documentation/en-us/unreal-engine/fbx-skeletal-mesh-pipeline-in-unreal-engine
https://dev.epicgames.com/documentation/en-us/unreal-engine/retargeting-bipeds-with-ik-rig-in-unreal-engine


## 当前步骤可用的示例提示词（按项目替换输入，不必让用户重述全部）
> 每次仅处理请求的角色C编号；保留已验收的造型、骨架和动画。明确当前输入、工具版本、可编辑源、引擎输出以及实际需要验证的部位，不为了重绑而重做已有骨架。

## 逐工序可复制的工具提示词（Agent 每次只生成相关项；不能执行时给用户）
| 步骤 | 示例提示词 |
|---|---|
| C01 | 与我逐问明确这个角色在游戏中的用途、比例、造型、必要动作和可换装件。保留已确定设定，给三个外形路线和取舍，输出定稿设计卡。 |
| C02 | 基于已选设计卡生成3张原创角色全身正面概念，保持标志性服饰/发型，背景简洁，供选母本。 |
| C03 | 使用这张母本生成正/侧/背视图，统一A pose、正交视角、头身比、颜色、身高与服饰，完整手脚；各输出独立PNG。 |
| C04 | 保留母本，输出脸、手、服装细节和独立可动配件图；不要改身份与风格。 |
| C05 | 将已验收多视图作为Tripo参考，用符合目标面数的Smart Mesh/必要HD，保持比例，输出可继续编辑模型；如工具不能执行这条话术，Agent说明网页具体输入操作。 |
| C06 | 将该确切导出模型导入Blender副本，检查完整纹理、比例、坐标，保存原件。不需要新建模型。 |
| C07 | 以三视图为标准逐视角核对头、肩、脸、手、服装轮廓；只修与参考不一致之处，输出白模与固定机位对照。 |
| C08 | 分离身体、衣物、装备、头发和附件，命名统一，保持原外观并验证可独立编辑和正确枢轴。 |
| C09 | 检查非流形/重复点/坏法线和肩肘膝边线流；执行必要重拓扑而不损失轮廓，输出低模及线框对照。 |
| C10 | 对低模划分UV seam并unwrap/pack，使用checker检查拉伸与密度，保留原低模，输出UV图。 |
| C11 | 以高模为源对低模烘焙Normal/AO等所需贴图，修正接缝、cage和穿透。 |
| C12 | 根据艺术规范精修皮肤/衣服/毛发材质及贴图，保留原配色；在不同光照下对照并导出。 |
| C13 | 先检查已有骨架是否能复用，否则根据体型选择Rigify/可行骨架方案；明确控制骨和变形骨。 |
| C14 | 用已确认骨架对齐关节及手指并生成控制与变形骨；保证IK/FK合理，保留元骨架和源文件。 |
| C15 | 先自动权重后逐项修肩肘腕髋膝及衣物；归一化权重和去除异常影响，保留可编辑权重。 |
| C16 | 测试深蹲、抬手、转身、跑停等具代表姿态，输出前后对照，穿模或关节塌陷返回权重/拓扑修正。 |
| C17 | 基于角色设计制作指定表情与口型的Shape Keys/Morph，并验证组合不会破坏脸部或头发。 |
| C18 | 按动作需求清单取用已许可动作，校正骨链、重心、脚底和关键帧，输出原速动作对照。 |
| C19 | 按目标引擎已验证格式导出变形骨、动画和材质/Morph，保留.blend并登记版本。 |
| C20 | 导入现有引擎角色，校验骨骼、材质、碰撞及重定向；接入真实移动、动作事件与状态机，别只做渲染。 |
| C21 | 在目标游戏环境测试核心动作、碰撞、穿模、LOD及性能；输出实际运行视频/帧时和未验证事项。 |
| C22 | 归档所有可编辑源、导出与验收证据，记录下一可执行任务，仅证据通过才标PASS。 |
