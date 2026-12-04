# 街区景观渲染测试记录

执行日期 2026-12-04。Skill 为 `block-landscape-render`。基线 `bd16115`，本文件随成果版本提交。Codex 读取 Skill 并调用 Rhino 8.26.25349.19001 CPU 渲染器。输入为 `examples/input/block-model.3dm` 的校验一致副本。

## T1 正常运行

- 请求 按作者确认的材质表出整街区日光鸟瞰。
- 执行 在 Rhino 内运行 `rhino_render.py`。太阳方位 135°、高度 55°，在工作副本会话内生成六片显示面。
- 观察 1280 × 880 PNG 可打开。塔顶完整，建筑组团、庭院、铺地和浅蓝喷泉可辨。右前塔楼有局部深色条纹，原生渲染中部分纯曲线边线不可见。
- 结果 主要体量与出图核验通过。[日光 PNG](../examples/output/t1-daylight-v3.png) · [参数](../records/render-runs/t1-daylight-v3.json)

## T2 合理变化

- 请求 保持机位、场景、材质，改成午后光照。
- 执行 太阳方位改成 225°、高度降到 24°，沿用 T1 会话里的六片显示面。
- 观察 两份 JSON 的相机与目标坐标一致，镜头均为 50 mm（仅末位浮点舍入差异）。两张图中建筑、平台与喷泉位置一致，午后阴影更长且方向改变。
- 结果 通过。[午后 PNG](../examples/output/t2-afternoon-v3.png) · [参数](../records/render-runs/t2-afternoon-v3.json)

## T3 缺项

- 执行 在 Rhino 中将 `CONFIG['layers']` 清空，运行同一入口。
- 观察 实际响应为 `STOP: CONFIG["layers"] is empty. Fill the confirmed layer-material table first.`。校验在上材质、生成曲面和渲染之前结束。
- 结果 通过。[Rhino 执行日志](../records/render-runs/rhino-framed.log)中的本地绝对路径已替换为项目相对说明。

## 修订

首跑无法定位中文图层，改用 Unicode 转义与图层逐项比对。初版角度挡住庭院，第二版原 Perspective 画幅裁切左后塔顶。正式版沿用 Perspective 方向，按可渲染几何的包围盒重新取景。图层02保留原轮廓，图层03和图层04使用中性色，未新增植物。
