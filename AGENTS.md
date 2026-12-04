# AGENTS.md（AI 接手说明）

本文件写给在另一台电脑上接手本项目的 AI 助手（Codex 或其他）。作者说那台电脑装有 Codex 和 Rhino 8。这是作者口头所述，没有核实，请先做第 3 节的检查，再动手。

## 1. 项目是什么
- 研究生课程期末作业：写一个渲染类 Agent Skill，并用它对作者的街区景观模型真实出图。
- Skill 位置：.agents/skills/block-landscape-render/SKILL.md
- 模型：examples/input/block-model.3dm（Rhino 8，单位米，473 个物体，8 个图层）。
- 景观对象是整个街区，不是某一个角落。
- 技术路线：路径 A，由 Rhino 8 渲染，不使用任何付费 API。
- 课程要求：至少 2 张真实出图、T1 正常 / T2 合理变化 / T3 缺项或边界 三类测试、一段运行证据、README、tests/test-log.md、最终 Commit ID。

## 2. 必须遵守
1. 不编造。没有运行过的事不写成已完成，没有出的图不写路径，没发生的测试不预填结果。
2. 不修改原始模型。始终在副本上操作，输出放到新文件名，不覆盖旧文件。
3. 不写入、不提交任何密钥、token 或账号信息。
4. 不替作者决定设计。图层用途、材质、层数、机位都要作者确认。
5. 报错原样记录，再修。修改脚本后在 tests/test-log.md 的 Revision history 里写清楚改了什么。
6. 推送由作者本人完成，你只负责改文件和写好提交说明。
7. 灰模预览（scripts/export_preview.py 的输出）不是效果图，不能当成果。

## 3. 开工前检查（只读）
请先实际核对，报告依据，不要假设：
- Rhino 版本是否为 8，能否打开 examples/input/block-model.3dm。
- Rhino 的 Script Editor 能否运行 Python 3 脚本。
- 你自己（Codex）能否直接驱动 Rhino。若不能，由作者在 Rhino 里手动运行脚本，你只改脚本和读结果，并在记录里写明执行者是作者。
- 核对模型文件校验值：SHA-256 应为 214c76c281d0f10e4d07daf2a70eabdc3b2acac6d587514127906278fc93663b。

## 4. 当前状态（2026-12-04）
已做：
- 用 Python rhino3dm 只读分析了模型，导出灰模预览（records/previews/）。
- 写了 SKILL.md、两张参考表、export_preview.py、rhino_render.py、README、项目记录、测试记录模板。

没做 / 没验证：
- scripts/rhino_render.py 从未在 Rhino 里运行过，RhinoCommon 调用可能要修。
- 材质表和机位仍是草案，脚本配置区故意留空，没填时会主动停止。
- 没有任何真实出图，T1 到 T3 全部 NOT RUN。
- 本仓库的 Skill 放在 .agents/skills/。老师已同意用 Claude Code 调用，Claude Code 另需 .claude/skills 入口，尚未添加。

## 5. 模型事实（rhino3dm 只读读取）
- 没有材质，没有保存的命名视图。
- 图层名注意：图层02 与 图层 02 是两个不同图层，原样书写，不要混淆。

| 图层 | 内容 | 状态 |
|---|---|---|
| 图层01 | 建筑体量，445 个物体，最高 138 米 | 推测 |
| 图层02 | 8 条平面矩形线，没有高度 | 作者确认：建筑 |
| 图层03 | 2 处小闭合线 | 用途未知 |
| 图层04 | 9 条自由曲线 | 用途未知 |
| 图层05 | 1 个方形闭合线 | 作者确认：喷泉 |
| 图层 01 | 外围红线 | 推测 |
| 图层 02 | 街区与道路边线 | 推测 |
| 图层 立体 | 场地外两个点状曲线 | 疑似残留，忽略 |

## 6. 建议的下一步（按顺序）
1. 完成第 3 节检查，把结果写进 records/00-project-log.md。
2. 向作者问清第 8 节的问题，把答案写进 references/layer-material-table.md。
3. 和作者一起在 Rhino 里确定一个机位，写进 references/cameras.md，并确认方位。
4. 填 scripts/rhino_render.py 的 CONFIG，在模型副本上运行。出错就读报错、改脚本、再运行，每次都记录。
5. 得到第一张真实 PNG 后，打开检查：建筑位置和高度是否与模型一致、景观图层材质是否符合表、街区有没有缺失。
6. 再出第二张（换材质、光照或视角，机位不变），然后补 T3：故意缺材质表或机位，确认脚本和 Skill 会停下并如实报告。
7. 保留运行证据：输入、脚本配置、执行日志或截图、输出路径。作者另外录一段短屏。
8. 把真实结果填进 tests/test-log.md，更新 README 的状态表。

## 7. 文件地图
- README.md：对外说明，含状态表。
- records/00-project-log.md：项目记录，按日期追加，不要改写旧条目。
- tests/test-log.md：测试记录。
- examples/input/：测试输入。examples/output/：真实输出。
- .agents/skills/block-landscape-render/references/：图层材质表、机位。
- .agents/skills/block-landscape-render/scripts/：export_preview.py（只读预览）、rhino_render.py（Rhino 渲染，未验证）。

## 8. 需要问作者的事
1. 图层02 的建筑多少层或多高？还是先只出轮廓？
2. 图层03、图层04 分别是什么功能？
3. 喷泉的水面想要什么效果？
4. 每类闭合区域用什么材质？道路是否上色？
5. 植物这一版做不做？模型里没有植物，做的话由谁补、在哪一步补。

## 9. 提交约定
- 提交说明用单行，例如 fix: handle missing layer in rhino_render。
- 每次重要修改单独提交，不要把所有改动写成 update。
- 交给老师的是跑完测试后的最后一次提交，不要在那之后再改被评分的文件。
