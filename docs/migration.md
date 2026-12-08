# 目录迁移

MCP 的启动入口仍是根目录 `server.py`，安装入口仍是 `install_agent.py`。这次整理把通用工具与历史实验步骤归位。历史隐私清理会改变旧提交 ID；已有副本的更新方式见 [隐私说明](privacy.md)。

| 原路径 | 新路径 / 调用方式 |
|---|---|
| 根目录的 `cap_open.py`、`cap_activate.py` 等通用工具 | `tools/`；从仓库根目录使用 `python -m tools.cap_open` 等命令 |
| `import print_export` / `import capture_guard` 等 | `from tools import print_export` / `from tools import capture_guard` |
| `examples/exp3_bjt_ce/*.py`、`*.tcl` | `examples/exp3_bjt_ce/legacy/` |
| `examples/exp4_mos/*.py`、`*.tcl` | `examples/exp4_mos/legacy/` |
| 根目录 `exp4_*.py` 和布局记录 | `examples/exp4_mos/legacy/` |
| `test_protocol.py` / `test_live.py` | `tests/test_protocol.py` / `tests/test_live.py` |
| 个人 `HANDOFF.md` 和已提交的调试日志 | 当前版本移除；通用经验见故障排查与 skill |

`build_p1.py` 与 `build_p1.tcl` 的原内容完全相同，实际都是 Tcl。现在只保留 `examples/exp4_mos/legacy/build_p1.tcl`。

入门示例新增统一的 `run.py`，负责准备教学网表与启动 PSpice。历史脚本保留用于研究 Capture 操作方法，不作为可无条件串行执行的流水线。

后续更新既有本机工作副本时，先保留未提交的修改。不要把本机修改和新路径混合覆盖；参考本表迁移自己的调用脚本。
