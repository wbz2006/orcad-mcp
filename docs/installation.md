# 安装与本地配置

## 核心 MCP 服务

在 PowerShell 中，从仓库根目录创建虚拟环境并安装核心依赖：

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:ORCAD_DIR = 'C:\OrCAD\OrCAD_16.6_Lite'
.\.venv\Scripts\python.exe install_agent.py --status
.\.venv\Scripts\python.exe install_agent.py
```

安装脚本向 `$env:ORCAD_DIR\tools\capture\tclscripts\capAutoLoad` 复制 agent。安装后重启 Capture；`--uninstall` 可移除 agent。若安装目录不可写，可按本机 Capture 文档配置用户级 `capinit.tcl`，source 仓库中的 `agent/orcad_mcp_agent.tcl`。

在 MCP 客户端中，将 `command` 设为虚拟环境 Python 的绝对路径，`args` 设为 `server.py` 的绝对路径。客户端可能使用 `servers` 或 `mcpServers` 等不同外层结构，以该客户端说明为准。

先调用 `capture_status` 或 `bridge_diagnostics` 核对连接。首次使用时打开一个工程副本，通过 `list_designs`、`list_pages` 确认目标，再进行写操作。

## 可选工具依赖

```powershell
# 打印、PDF 标注与截图工具
.\.venv\Scripts\python.exe -m pip install Pillow PyMuPDF

# 提取本机 OrCAD 官方手册，供 tcl_api_search 检索
.\.venv\Scripts\python.exe -m pip install pypdf
.\.venv\Scripts\python.exe -m tools.extract_manual
```

提取文本保存在 `docs/*.txt`，由 `.gitignore` 排除。历史 matplotlib 出图脚本另需 `matplotlib` 和 `numpy`；历史 UI 排查脚本 `ui_delete_pages2.py` 另需 `pywinauto`。入门仿真示例只依赖 Python 标准库与本机 PSpice。

## 工作目录与署名

`paths.py` 统一读取下列环境变量。未设置时，输出保存在仓库的 `outputs/`；该目录不提交。

| 变量 | 默认值 | 用途 |
|---|---|---|
| `ORCAD_DIR` | `C:\OrCAD\OrCAD_16.6_Lite` | 本机软件安装位置 |
| `ORCAD_WORK_DIR` | `<repo>/outputs` | 本地工作目录 |
| `ORCAD_EXP3_DIR` | `<work-dir>/exp3_bjt_ce` | BJT 工程与输入 |
| `ORCAD_EXP4_DIR` | `<work-dir>/exp4_mos` | MOS 工程与输入 |
| `ORCAD_OUTPUT_DIR` | `<work-dir>` | 历史打印工具的图件目录 |
| `ORCAD_SIGNATURE` | 空字符串 | 历史示例中可选的署名 |
| `ORCAD_MCP_PORT` | `5177` | bridge / Capture agent 的连接端口 |

例如，为 PSpice 16.6 指定不含中文或空格的工作目录：

```powershell
$env:ORCAD_WORK_DIR = 'C:\orcad-work'
New-Item -ItemType Directory -Force $env:ORCAD_WORK_DIR
python -m examples.exp3_bjt_ce.run
```

两个入门示例也支持 `--output-dir` 与 `--pspice`，命令行参数优先。历史 Capture 脚本仍有按 16.6 Lite 编写的库路径和窗口坐标，需要结合脚本说明调整。

## 安装 AI skill

```powershell
Copy-Item -Recurse skills\orcad-automate "$env:USERPROFILE\.agents\skills\orcad-automate"
```

仓库 skill 使用通用路径；个人实验记录和交接上下文请保存在仓库之外。
