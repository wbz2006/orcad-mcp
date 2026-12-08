# 故障排查

## Capture agent 没有连接

先检查 `python install_agent.py --status`，确认 agent 已复制到当前安装的 `capAutoLoad`，再核对 Capture 是否已重启。`bridge_diagnostics` 可以查看连接和 PING 延迟。

`ORCAD_MCP_PORT` 必须在 Python 导入 `bridge` 之前设置，而且 Capture 启动进程也要继承相同值。核心 MCP 默认使用 5177；部分历史构建脚本默认使用 5178。Capture 已经运行时，修改 Python 进程的环境变量不会改变它继承的端口。

## Tcl 命令等待或没有活动页面

恢复询问等模态对话框会阻塞 Capture 的 Tcl 事件循环。先处理对话框，再重试命令。长流程可使用 `tools.capture_guard` 中的已有帮助函数。

`GetActivePage` 报 `Command Requires SchematicView` 时，项目树选中了页面不代表已经打开原理图视图。可使用 `python -m tools.cap_activate PAGE1`，再核对工程、设计和页面所属关系。

## 改图与保存

已有实测表明，部分 Dbo 结构性写操作会导致之后保存时 Capture 崩溃。删除、连线优先使用原生事务 `SelectObjectById`、菜单删除与 `PlaceWire`。属性类修改使用已验证的 `SetEffectivePropStringValue`。

保存后检查 `.dsn` 的落盘时间和重开后的内容。窗口标题没有星号不能单独证明保存成功。历史脚本中存在用于复现问题的旧调用，执行前应阅读当前 skill 的约束。

## 仿真输入和输出

两个入门示例只调用本机 `psp_cmd.exe`，不操作当前 Capture 窗口。PSpice 16.6 在本次验证中不能在含中文的输出目录完成仿真；使用 `--output-dir C:\orcad-work\exp3` 或相同形式的英文路径。

`.cir` / `.inc` 使用 ASCII 注释，避免旧引擎将 UTF-8 中文按 ANSI 读取。仿真失败时查看命令行返回值和对应 `.out` 中的错误信息。

## 打印与公开图件

Probe 打印前核对目标 `.dat`、轨迹与活动子窗口。多窗口情况下，打印对话框的 Plots 选择在已有测试中不可靠。

`tools.orcad_quiet` 通过软件打印并在 PDF 上添加可选图注；`tools.probe_export` 使用前台交互和 Probe 内标注。两者的标注来源不同，按任务要求选择。

原生打印可能包含本机路径、日期或原理图署名。对外发布前检查实际 PDF、截图与元数据；文本扫描不能检查图片里的个人信息。
