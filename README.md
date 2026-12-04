# Block Landscape Render（街区景观出图 Skill）

个人期末作业：研究生 Thesis Design × AI 协作。

## 渲染与测试

使用 Rhino 8 原生 CPU 渲染器。同一鸟瞰机位制作日光与午后两个版本。模型副本的 SHA-256 与仓库输入一致。

- [日光](examples/output/t1-daylight-v3.png)
- [午后](examples/output/t2-afternoon-v3.png)
- [测试结果与复跑记录](tests/test-log.md)

## Purpose
把一份 Rhino 街区模型在固定机位下渲染成景观效果图。景观表现（材质、光照）可变，建筑体量和街区边界保持不变。

不适用：从零设计景观方案、修改建筑体量、工程计算、没有模型的纯概念绘图。

## Requirements
- Rhino 8，负责实际渲染。
- Python 3 + rhino3dm、numpy、matplotlib，只用于只读检查和灰模预览。
- 不使用任何付费 API，仓库里没有密钥。
- 协作工具：Claude Code。老师没有强制要求 Codex。

## Skill Location
.agents/skills/block-landscape-render/SKILL.md

## Inputs and Outputs
- 输入：.3dm 街区模型（目前 56 MB，见下方限制）、已确认的图层—材质表、机位。
- 输出：examples/output/ 下的 PNG，每次运行一个新文件名，同时有一份运行记录 JSON。

## 复跑

1. 复制 examples/input/block-model.3dm，在 Rhino 8 中打开副本。保留原始 3DM。
2. 按 references 中的图层与机位说明查看配置，运行 .agents/skills/block-landscape-render/scripts/rhino_render.py 可单独渲染日光版。
3. 需要复跑测试批次时，在 Rhino 的脚本环境运行同目录的 run_tests.py。它先检查缺项，再在同一个会话里连续渲染两种光照。为复跑使用新的输出文件名，避免覆盖已有证据。
4. 打开 PNG，根据 tests/test-log.md 核对屋顶、庭院、喷泉和街区边缘，联同 JSON 检查机位与光照。

## Records
- records/00-project-log.md：项目记录。
- records/previews/：只读生成的灰模预览与分图层曲线图，不是效果图。

## Limitations and Sources
- 模型含建筑体量和部分平面线。闭合曲线可在模型副本中生成铺地与喷泉显示面。
- 图层03、图层04沿用原线形和中性色，具体用途未定。
- 模型文件 56 MB，按作者决定上传完整模型 examples/input/block-model.3dm（SHA-256: 214c76c281d0f10e4d07daf2a70eabdc3b2acac6d587514127906278fc93663b）。GitHub 对超过 50 MB 的文件会警告，但没有超过 100 MB 的上限。
- 待向老师确认：Claude Code 默认读取 .claude/skills/，而本仓库按课程指南放在 .agents/skills/，需确认老师接受的调用方式。
- 第三方：rhino3dm（Rhino 开源库）、numpy、matplotlib。
- AI 协助：脚本和文档由 Claude Code 协助起草，作者负责确认设计决定和运行结果。

## For AI Assistants
接手的 AI 请先阅读 AGENTS.md。
