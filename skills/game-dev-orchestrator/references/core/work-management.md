# WBS 与执行 / Agent 交接

层级：项目 → 里程碑 → 系统或资产组 → 工作卡。每卡使用 templates/task-card.md；按具体目标而非工具拆分。进入任务先检查依赖、已有输出和当前决策，再标记状态。约定 DRAFT/READY/IN_PROGRESS/REVIEW/PASS/REWORK/BLOCKED/DEFERRED；不把编译通过=可玩，生成=验收，模拟=真机；没有证据不标 PASS。记录环境、版本/hash、复现步骤、产物、截图/记录/日志、未覆盖内容。
面向独立开发者，默认当前 Agent 按工序推进，用户不需要管理岗位或多个Agent。独立工作确有收益才内部委派；单一整合者修改同一资产/场景，先复用已有Agent和结论。尽量以模块文件范围、同步点、批任务交接。大改前保留原分支/备份；避免同文件并行写；一个 UE/Studio 编辑器写者，Blender渲染/建模资源排队。不要反复为小改动打开完整试玩；单元测试就近，整批后综合验收。失败记录原因、有限重试、改路线，不无限耗资源。
必要文件（可适配已有命名，用户授权修改才实际创建）：PROJECT_CONTEXT / PROJECT_PROFILE / GDD / WORLD_BIBLE / ART_BIBLE / TECH_SPEC / ASSET_REGISTRY / FEATURE_REGISTRY / WBS / CURRENT_HANDOFF / QA_REPORT。以已有单一事实源为准；下轮读取最新交接和本次涉及文件。交接必须明确已完成、待完成、验收证据、失败/阻塞、下一步、文件及版本；未实测要写明。
任务卡模板：ID / 需求 / 依赖 / 输入 / 工具及原因 / 可复制提示词 / 操作 / 输出（非截图替代）/ 验收 / 状态 / 证据 / 风险。默认当前Agent执行，owner仅多人实际协作才填。用 scripts/wbs_next.py 校验依赖与候选工作卡，PASS必须有证据。
