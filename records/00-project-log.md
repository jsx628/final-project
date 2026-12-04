# 项目记录（Project Log）

说明：按日期记录实际做过的事、已确认的事实、仍是推测的内容和待决事项。AI 协助的部分在此如实标注。

## 2026-12-04

### 已完成
- 阅读三份课程文件：任务书、Agent Skill 编写与 GitHub 发布指南、AI Hero 空间出图 Skill 指南。
- 在本机建立只读检查环境：Python 虚拟环境（rhino3dm 8.35.0、numpy、matplotlib）。
- 复制课程模型到工作目录，只读分析，原文件未改动。
- 用 Python 导出两张灰模预览（顶视图、轴测图）和两张按图层着色的曲线图。
- 克隆课程仓库 jsx628/final-project，建立目录骨架，起草 SKILL.md。

### 模型事实（来自 rhino3dm 的只读读取）
- 格式为 Rhino 8，单位为米，共 473 个物体、8 个图层。
- 物体类型：Brep 395、Extrusion 19、Curve 59。
- 没有任何材质，没有保存的命名视图，只有默认的 Perspective、Top、Front、Right 视口。
- 整体范围约 X 从 -137 到 282，Y 从 -244 到 103，最高 138 米。

| 图层 | 物体 | 观察 |
|---|---|---|
| 图层01 | 445 | 建筑体量，含 Brep、Extrusion 和部分平面线 |
| 图层02 | 8 | 平面矩形线，位于左上和右上两个街区 |
| 图层03 | 2 | 两处小的闭合线 |
| 图层04 | 9 | 右下角街区里的自由曲线 |
| 图层05 | 1 | 左下街区中部的一个方形 |
| 图层 01 | 1 | 外围红线 |
| 图层 02 | 5 | 街区与道路边线 |
| 图层 立体 | 2 | 远在场地外的两个点状曲线，疑似残留 |

注意：各图层的用途是根据形状做的推测，尚未由作者确认。

### 已确认的决定（作者）
- 景观对象是整个街区，不只是右下角那一块。
- 作者的 Rhino 在另一台电脑上；老师没有强制使用 Codex，本项目与 Claude Code 协作完成。
- 不使用付费 API。渲染计划由 Rhino 8 完成（路径 A）。
- 推送方式：由作者用 GitHub Desktop 登录 jsx628 账号推送。

### 未解决 / 待办
1. 作者确认各图层用途，并确认材质表（references/layer-material-table.md）。
2. 确定固定机位（references/cameras.md）。
3. 模型里只有平面线，没有地面、植物、水体。第一版 Skill 只处理由闭合曲线生成的地面材质和建筑灰模，植物表现尚未解决，需要作者决定是否另用后期方式。
4. 编写 scripts/rhino_render.py，由作者在装有 Rhino 8 的电脑上运行，并把 PNG 传回。该脚本尚未运行过，不能算已验证。
5. 向老师确认：是否接受用 Claude Code 调用 Skill；Skill 的运行证据怎样留存。
6. 至少两次真实出图，以及 T1 到 T3 测试，目前都还没有做。

### 推送过程中遇到的问题
- 本机原有的 SSH 密钥不属于 jsx628 账号，GitHub 返回 Permission denied (publickey)。
- 曾尝试生成仓库专用密钥，被系统权限拦截，命令未执行，没有改动任何凭证。
- 改为作者用 GitHub Desktop 登录账号后手动推送。

## 2026-12-04（续）

### 作者确认
- 图层02 是建筑；图层05 是喷泉。
- 测试输入使用完整模型：examples/input/block-model.3dm，56 MB，SHA-256 214c76c281d0f10e4d07daf2a70eabdc3b2acac6d587514127906278fc93663b。
- 仓库为 Public，之后邀请老师。
- 作者装有 Rhino 8 的电脑现在可用。计划把仓库推到 GitHub 后在那台电脑克隆并运行，报错发回给 Claude Code 修正。
- 作者倾向用终端而不是 GitHub Desktop 推送。

### 待办
- 图层02 只有平面线，需要作者给层数或高度才能挤出体量。
- 图层03、图层04 的用途和全部材质仍待确认。
- rhino_render.py 仍未在 Rhino 里运行过。
- 向老师确认 Claude Code 与 .agents/skills 的调用方式。

## 2026-12-04（再续）

- 新增 AGENTS.md，供另一台电脑上的 AI（Codex 或其他）接手。作者口头说那台电脑装有 Codex 和 Rhino 8，尚未核实，AGENTS.md 要求对方先自行检查。
- 老师已确认接受用 Claude Code 调用 Skill。.claude/skills 入口尚未添加。

## 2026-12-04 本机 Rhino 执行

Windows 注册表与 Rhino 运行记录确认 Rhino 8.26.25349.19001。源文件与工作副本使用 SHA-256 核对，均与仓库记录一致。Codex 按 block-landscape-render 正文配置材质并启动 Rhino 执行脚本，实际像素由 Rhino CPU 渲染器计算。修改只发生于未保存的模型副本。第一轮机位挡住庭院，第二轮使用原 Perspective 视窗时屋顶被裁切。第三轮以同一方向按包围盒重取景。正式输出及边界测试见 tests/test-log.md。
