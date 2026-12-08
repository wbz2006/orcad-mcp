# orcad-mcp

让 AI 通过 MCP 操作 Windows 本机的 OrCAD Capture / PSpice：读取设计、修改属性、执行 Tcl、运行仿真与打印导出。

MCP server for OrCAD Capture and PSpice, using the software's Tcl/Tk and COM automation interfaces.

已验证环境：Windows 11、OrCAD Capture / PSpice **16.6 Lite**。其他版本的菜单、对话框和 API 行为需要单独验证。需要用户自行安装 OrCAD，本项目不包含 Cadence 软件或官方手册。

## 安装与启动

需要 Windows、Python 3.10+、OrCAD Capture / PSpice，以及支持 stdio MCP 的客户端。在 PowerShell 中运行：

```powershell
git clone https://github.com/wbz2006/orcad-mcp.git
cd orcad-mcp
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe install_agent.py
```

安装位置不是 `C:\OrCAD\OrCAD_16.6_Lite` 时，先设置 `$env:ORCAD_DIR`。安装后重启 Capture。把 MCP 客户端的启动命令指向虚拟环境中的 Python 和仓库根目录的 `server.py`：

```json
{
  "command": "C:\\path\\orcad-mcp\\.venv\\Scripts\\python.exe",
  "args": ["C:\\path\\orcad-mcp\\server.py"]
}
```

外层配置格式由 MCP 客户端决定。连接后先调用 `capture_status` 或 `bridge_diagnostics`，再打开自己的设计。详细设置见 [安装说明](docs/installation.md)。

## 工作原理与能力

```text
MCP 客户端 → server.py → bridge.py → TCP 127.0.0.1:5177
                                        ↓
                      Capture 内的 agent/orcad_mcp_agent.tcl
```

安装脚本把 Tcl agent 复制到 Capture 的 `capAutoLoad` 目录，由 Capture 启动时加载。`server.py` 和 `bridge.py` 保留在根目录，原来的 MCP 启动路径继续适用。

| 工具 | 用途 |
|---|---|
| `capture_status` / `bridge_diagnostics` | 检查连接和延迟 |
| `com_launch_capture` / `com_quit_capture` | 通过 COM 启动或退出 Capture |
| `list_designs` / `list_pages` / `list_parts` | 读取设计、页面、元件和引脚 |
| `get_part_properties` / `set_part_property` | 读取或修改属性 |
| `open_design` / `save_design` | 打开或保存设计 |
| `run_menu` / `tcl_eval` | 执行菜单命令或 Tcl 脚本 |
| `tcl_api_search` | 搜索从本机官方手册提取的 API 文本 |

## 示例

两个入门示例直接调用本机 `psp_cmd.exe`，生成 PSpice 原生 `.out` / `.dat`，无需打开 Capture。使用简化教学模型，输入中不包含姓名或个人路径。

```powershell
.\.venv\Scripts\python.exe -m examples.exp3_bjt_ce.run --output-dir C:\orcad-work\exp3
.\.venv\Scripts\python.exe -m examples.exp4_mos.run --output-dir C:\orcad-work\exp4
```

| 示例 | 仿真内容 | 入口说明 |
|---|---|---|
| BJT 共射极放大器 | 静态工作点、瞬态波形 | [exp3_bjt_ce](examples/exp3_bjt_ce/README.md) |
| NMOS 共源放大器 | 静态工作点、AC 扫频 | [exp4_mos](examples/exp4_mos/README.md) |

PSpice 16.6 的仿真输出路径请使用不含中文和空格的目录。`--prepare-only` 可以在没有 OrCAD 的电脑上准备输入。上述入口负责网表仿真；Capture 绘图与修复的历史步骤保存在各示例的 `legacy/`，执行前需按示例说明核对工程状态。

## 目录与辅助工具

```text
server.py / bridge.py       MCP 入口和桥接
install_agent.py / paths.py 安装与本地路径设置
agent/                      Capture 内的 Tcl agent
tools/                      启动、打印、检查和导出工具
examples/                   可运行示例及 legacy/ 历史脚本
skills/                     AI 操作方法与 API 实践笔记
docs/                       安装、故障排查、迁移和隐私说明
tests/                      协议测试与本地检查
outputs/                    默认本地输出，已忽略
```

在仓库根目录运行通用工具，例如：

```powershell
python -m tools.cap_open C:\orcad-work\demo.opj
python -m tools.cap_activate PAGE1
python -m tools.orcad_quiet --dat C:\orcad-work\exp3\tran.dat --out C:\orcad-work\waveform.pdf --traces "V(Vs)" "V(Vi)" "V(Vo)"
```

打印和图像工具额外需要 `Pillow`、`PyMuPDF`；历史重绘脚本可能还需要 `numpy`、`matplotlib`。打印默认不添加个人署名，需要时显式传 `--name`。Probe 打印保留软件本身的日期和路径，公开图件前仍需检查。

AI 工作流见 [orcad-automate skill](skills/orcad-automate/SKILL.md)，通用故障处理见 [故障排查](docs/troubleshooting.md)，旧路径变更见 [目录迁移](docs/migration.md)。

## 检查与隐私

```powershell
python tests/test_protocol.py
python -m unittest tests.test_privacy tests.test_examples
python -m tools.check_privacy
```

发布前可运行 `python -m tools.check_privacy --staged` 检查暂存区。个人姓名、班级等词项放在本地文件中，通过 `--private-terms local/private-terms.txt` 检查；该文件不提交。完整流程见 [隐私与发布检查](docs/privacy.md)。

## License

[MIT](LICENSE)。OrCAD / PSpice 是 Cadence Design Systems 的商标，请遵守所安装软件的许可协议。
