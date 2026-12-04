# Block Landscape Render（街区景观出图 Skill）

个人期末作业：研究生 Thesis Design × AI 协作。

## 当前状态（2026-12-04）

| 项目 | 状态 |
|---|---|
| SKILL.md | 已起草，待作者审阅 |
| 图层—材质表 | 草案，待作者确认 |
| 机位 | 草案，没有在 Rhino 里验证 |
| 灰模预览脚本 export_preview.py | 已在 Python 3.14 + rhino3dm 8.35.0 下运行过，生成 records/previews/ 里的图 |
| Rhino 渲染脚本 rhino_render.py | 未在 Rhino 里运行过 |
| 真实出图（至少 2 张） | 尚未完成 |
| 测试 T1 / T2 / T3 | 尚未运行 |

以上都完成之前，本仓库不能算完整成果。

## Purpose
把一份 Rhino 街区模型在固定机位下渲染成景观效果图。景观表现（材质、光照）可变，建筑体量和街区边界保持不变。

不适用：从零设计景观方案、修改建筑体量、工程计算、没有模型的纯概念绘图。

## Requirements
- Rhino 8（作者在另一台电脑上），负责实际渲染。
- Python 3 + rhino3dm、numpy、matplotlib，只用于只读检查和灰模预览。
- 不使用任何付费 API，仓库里没有密钥。
- 协作工具：Claude Code。老师没有强制要求 Codex。

## Skill Location
.agents/skills/block-landscape-render/SKILL.md

## Inputs and Outputs
- 输入：.3dm 街区模型（目前 56 MB，见下方限制）、已确认的图层—材质表、机位。
- 输出：examples/output/ 下的 PNG，每次运行一个新文件名，同时有一份运行记录 JSON。

## How to Run（草案，尚未验证）
1. 在 Rhino 8 打开模型的副本。
2. 按 references/ 里确认过的表填写 scripts/rhino_render.py 的 CONFIG。
3. 在 Rhino 的 Script Editor 里运行脚本，取得 PNG 和 JSON。
4. 把结果放到 examples/output/，并在 records/ 和 tests/test-log.md 里记录。

## Testing
见 tests/test-log.md。目前全部为 NOT RUN。

## Records
- records/00-project-log.md：项目记录。
- records/previews/：只读生成的灰模预览与分图层曲线图，不是效果图。

## Limitations and Sources
- 模型只有平面线，没有地面、植物、水体和材质。植物表现尚未解决。
- 各图层用途是根据形状做的推测，待作者确认。
- 模型文件 56 MB，按作者决定上传完整模型 examples/input/block-model.3dm（SHA-256: 214c76c281d0f10e4d07daf2a70eabdc3b2acac6d587514127906278fc93663b）。GitHub 对超过 50 MB 的文件会警告，但没有超过 100 MB 的上限。
- 待向老师确认：Claude Code 默认读取 .claude/skills/，而本仓库按课程指南放在 .agents/skills/，需确认老师接受的调用方式。
- 第三方：rhino3dm（Rhino 开源库）、numpy、matplotlib。
- AI 协助：脚本和文档由 Claude Code 协助起草，作者负责确认设计决定和运行结果。

## For AI Assistants
接手的 AI 请先阅读 AGENTS.md。
