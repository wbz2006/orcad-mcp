# NMOS 共源放大器

此入口使用简化 Level 1 NMOS 模型，通过本机 PSpice 运行静态工作点与 AC 扫频。电源 5 V、漏极电阻 10 kΩ、栅极直流偏置 2 V，AC 幅度 1 V。

## 运行

在仓库根目录执行：

```powershell
python -m examples.exp4_mos.run --output-dir C:\orcad-work\exp4
```

可通过 `ORCAD_DIR` 或 `--pspice` 指定本机引擎。没有 OrCAD 时使用 `--prepare-only`，只复制网表，不生成仿真结果。

## 输入和产物

| 文件 | 内容 |
|---|---|
| `netlists/mos.inc` | NMOS 模型和共源电路 |
| `netlists/bias.cir` | `.OP` 静态工作点 |
| `netlists/ac.cir` | 10 Hz–100 MHz AC 扫频 |
| 输出 `bias.out` | 节点电压与 MOS 工作点 |
| 输出 `ac.out` / `ac.dat` | 幅频、相频文本和 Probe 数据 |

使用简化教学模型，不依赖个人模型文件或 Cadence 示例工程。本次已在 PSpice 16.6 Lite 完成两种分析。

输出目录内同名示例输入和仿真结果会更新。使用专用工作目录，PSpice 16.6 下采用不含中文或空格的路径。输入与结果默认不添加署名。

## Capture 历史脚本

`legacy/` 保留五页原理图构建、重排、打印和问题排查脚本，以及原根目录的 `exp4_*` 脚本。它们依赖具体页面、对象 ID 或窗口布局，应在工程副本上按需执行，不是可直接连续运行的安装步骤。

`build_p1.tcl` 是 Tcl 文件；`legacy/runtcl.py` 提供 Capture 侧执行入口，执行前需核对目标工程、页面与连接端口。旧的同内容 `.py` 副本已移除。
