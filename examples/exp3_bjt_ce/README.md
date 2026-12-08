# BJT 共射极放大器

此入口准备教学网表并调用本机 PSpice，分别运行静态工作点和瞬态分析。输入采用简化的 `DEMO_NPN` 模型，BF=70，供验证工具链与观察放大电路使用；不对应厂商 Q2N3904 模型的精确结果。

## 运行

在仓库根目录使用已配置好的 Python 环境：

```powershell
python -m examples.exp3_bjt_ce.run --output-dir C:\orcad-work\exp3
```

默认寻找 `$env:ORCAD_DIR\tools\pspice\psp_cmd.exe`，`ORCAD_DIR` 未设置时使用 16.6 Lite 默认安装位置。可通过 `--pspice C:\path\psp_cmd.exe` 指定引擎。

没有 OrCAD 时，可用以下命令准备输入：

```powershell
python -m examples.exp3_bjt_ce.run --prepare-only --output-dir C:\orcad-work\exp3
```

## 输入和产物

| 文件 | 内容 |
|---|---|
| `netlists/ce.inc` | 共射极电路与简化晶体管模型 |
| `netlists/bias.cir` | `.OP` 静态工作点 |
| `netlists/tran.cir` | 0–5 ms 瞬态，1 kHz、5 mV 信号源 |
| 输出 `bias.out` | 节点电压、IB / IC / VCE 等原生结果 |
| 输出 `tran.out` / `tran.dat` | 文本波形与 Probe 数据 |

本次在 PSpice 16.6 Lite 验证：静态 IC 约 2.69 mA、VCE 约 3.90 V。结果用于确认示例能运行，不与历史实验采用的厂商模型数据混用。

输出目录内同名示例输入和仿真结果会更新。请使用专用工作目录，PSpice 16.6 下采用不含中文或空格的路径。默认不写入署名。

## Capture 历史脚本

`legacy/` 保留原来的建工程、放置、连线、修复和出图步骤。它们依赖当时工程状态；`build_exp3.py`、`draw_exp3.py` 的阶段和部分窗口坐标需要结合脚本阅读。新入口不生成 `.dsn`，也不自动执行这些历史步骤。

使用前将 `ORCAD_EXP3_DIR` 指向工程副本。通用工具已移至 `tools/`，操作约束见 [skill](../../skills/orcad-automate/SKILL.md)。
