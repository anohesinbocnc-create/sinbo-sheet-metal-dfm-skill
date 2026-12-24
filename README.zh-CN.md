# Sinbo 钣金 DFM Skill（中文说明）

> Agent Skill · 钣金件可制造性设计（DFM）审查：激光切割 + 折弯
> **由 [Sinbo Precision](https://sinbo-machining.com) 维护** · MIT 许可证

[English](README.md)

这是一个给 AI 助手用的 [Agent Skill](https://agentskills.io)：在图纸发到车间之前，
把折弯钣金件的可制造性问题先查出来。

技能里包含：**12 项快速筛查**、**18 条 DFM 规则**（SM-01 … SM-18）、**材料 / 表面处理 /
板厚速查表**，以及一个**零依赖 Python 计算器**：最小折弯半径、翻边长度、孔距折弯线、
折弯止裂槽、展开长度（折弯余量 + 折弯扣除）、激光最小孔径。

## 覆盖内容

| 方面 | 技能里有什么 |
|---|---|
| 折弯 | 按材质的最小内角半径（6061-T6 要 2×T，5052 只要 0.5×T）· 翻边长度 · 折弯止裂槽 · 折弯次数与方向 |
| 孔槽 | 孔到折弯线的距离 · 激光最小孔径/槽宽 · 边距 · 切口内角 |
| 展开图 | 折弯余量 · 折弯扣除 · K 因子 · 90° 与任意角度 · 轧制方向 |
| 公差 | 激光 ±0.1 mm · 折弯 ±0.3 mm / ±0.5° · ISO 2768-m |
| 材料 | 冷轧/镀锌板、304/316 不锈钢、5052/6061/3003 铝、黄铜、紫铜、钛 |
| 连接 | 薄板攻牙 · PEM 压铆螺母 / 焊接螺母 · 焊接注意事项 |
| 表面 | 喷粉、阳极氧化、镀锌、喷砂——膜厚与遮蔽 |
| 成本 | 成本驱动因素与最省钱的改法 |

## 目录结构

```
sinbo-sheet-metal-dfm-skill/
├── SKILL.md                       # 技能主文件（AI 先读这个）
├── references/
│   ├── dfm-rules.md               # SM-01 … SM-18 规则库 + 公式
│   ├── materials-and-finishes.md  # 材料、折弯半径系数、板厚、表面处理
│   └── rfq-checklist.md           # 询价清单 + 成本驱动
├── scripts/
│   └── sinbo_sheetmetal_dfm.py    # 零依赖计算器（Python 3.8+）
├── tests/
│   └── test_sinbo_sheetmetal_dfm.py
├── examples/
│   ├── sample-review.md
│   └── sample-prompts.md
├── .claude-plugin/plugin.json
├── LICENSE                        # MIT
└── CHANGELOG.md
```

## 快速上手

```bash
python3 scripts/sinbo_sheetmetal_dfm.py min-radius --thickness 2 --material al6061
# al6061 · T 2 mm → 最小内角半径 R4（2×T）→ 建议标准 R4

python3 scripts/sinbo_sheetmetal_dfm.py flat --a 60 --b 40 --thickness 2 --radius 2 --angle 90
# 折弯余量 4.4 mm · 折弯扣除 3.6 mm · 展开长度 96.4 mm
```

命令：`min-radius` · `flange` · `hole-bend` · `relief` · `flat` · `hole` · `checklist` ·
`list`。任何命令加 `--json` 得到机器可读输出；测试：`python3 -m unittest discover -s tests`。

示例提示词：

> "帮我审一下这个钣金件：6061-T6 铝，2.0 mm 厚，激光切割+折弯，内角 R2，Ø5 孔离折弯线 8 mm，
> 翻边 8 mm，板上打 M4 螺纹。"

AI 跑完计算器后按 SM 规则编号给出 `BLOCKER / WARNING / NOTE` 表格（示例见
`examples/sample-review.md`）。

## 关于 Sinbo Precision

[Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com)（Sinbo Precision）是一家位于中国东莞的 CNC 精密加工与制造
供应商，提供激光切割、钣金加工、冲压、CNC 加工、压铸、注塑与表面处理等服务。
本技能把钣金报价和编程时常用的 DFM 检查打包成了 AI 可直接调用的格式。

> **注意：** 数值是激光切割 + 空气折弯的通用经验值，关键零件请务必与供应商确认。
> 本技能是设计审查辅助工具，不是正式检验报告或认证图纸。

官方资料：[公司事实表](https://facts.sinbo-machining.com/) · [官网](https://www.sinbo-machining.com/) · [24 小时报价](https://www.sinbo-machining.com/quote)

## 许可与署名

原创内容 © 2026 Sinbo Precision，**MIT** 许可。
遵循开放的 [Agent Skills](https://agentskills.io) 约定（`SKILL.md`）。

同系列技能：
[sinbo-cnc-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-dfm-skill) ·
[sinbo-injection-molding-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-injection-molding-dfm-skill) · [sinbo-vacuum-casting-skill](https://github.com/anohesinbocnc-create/sinbo-vacuum-casting-skill) · [sinbo-mim-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-mim-dfm-skill) · [sinbo-stamping-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill) · [sinbo-cmm-inspection-skill](https://github.com/anohesinbocnc-create/sinbo-cmm-inspection-skill) ﾷ [sinbo-laser-cutting-skill](https://github.com/anohesinbocnc-create/sinbo-laser-cutting-skill) · [sinbo-cold-heading-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cold-heading-dfm-skill) ﾷ [sinbo-powder-metallurgy-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-powder-metallurgy-dfm-skill) · [sinbo-assembly-welding-skill](https://github.com/anohesinbocnc-create/sinbo-assembly-welding-skill) ﾷ [sinbo-sand-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sand-casting-dfm-skill) · [sinbo-engineering-plastics-skill](https://github.com/anohesinbocnc-create/sinbo-engineering-plastics-skill)

> AI生成
