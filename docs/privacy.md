# 隐私与发布检查

## 本地信息的存放位置

姓名、班级、邮箱、本机目录、私人实验交接记录不写入公共示例。`paths.py` 通过环境变量读取本机设置，署名默认留空；CLI 导出只有显式传 `--name` 时才添加署名。

工作文件保存在 `outputs/` 或仓库之外，个人检查词项保存在 `local/`。`.gitignore` 已排除这两个目录，以及 `.env`、日志、PDF、仿真输出和工程中间文件。忽略规则不会自动取消已经被 Git 跟踪的文件。

公开文档只保留可复用的操作方法。遇到新的技术问题时，把原因和解决方式整理进文档，个人对话、交付时间线和署名保留在本地笔记。

## 提交前检查

1. 查看 `git status --short` 和 `git diff`，只暂存本次要发布的改动。
2. 运行 `python tests/test_protocol.py` 和 `python -m unittest tests.test_privacy tests.test_examples`。
3. 运行 `python -m tools.check_privacy --staged` 检查准备提交的实际内容。
4. 若需要检测自己的姓名、班级等，把词项逐行写入 `local/private-terms.txt`，运行 `python -m tools.check_privacy --staged --private-terms local/private-terms.txt`。该词表不要提交。
5. 检查 `git diff --cached`。图片、PDF、示范视频另外检查姓名、标题栏、路径、窗口内容和元数据。

扫描器使用 Python 标准库，检查邮箱、Windows 用户目录、常见 Token、私钥头、部分署名格式，以及本地提供的个人词项。它只输出文件位置和类别，不回显命中的原文。默认检查当前文件和未忽略的新文件；`--staged` 读取 Git index。它不扫描旧提交，也不能穷尽所有类型的隐私。

## Git 提交邮箱

在 GitHub 的 Settings → Emails 中开启邮箱隐私，并从设置页复制自己的 noreply 邮箱。为此仓库设置：

```powershell
git config --local user.name YOUR_GITHUB_USERNAME
git config --local user.email YOUR_GITHUB_NOREPLY_EMAIL
git var GIT_AUTHOR_IDENT
git var GIT_COMMITTER_IDENT
```

同时启用阻止暴露私人邮箱的命令行推送。GitHub 的 secret scanning / push protection 用于检测支持的凭证类型，姓名、班级和任意本机路径仍要自行检查。

## 既有历史

当前文件的清理不会改变旧提交。若需清除历史中的个人信息，应单独准备历史改写方案，处理文件内容及作者、提交者邮箱，再协调分支、标签和使用旧副本的贡献者。

历史替换完成后，已有本机副本建议重新克隆。更新前先保存未提交修改、尚未发布的提交和未跟踪文件，再把需要保留的改动逐项迁移到新目录。避免合并旧分支或重新推送旧历史，以免恢复已清除的信息。

历史改写会改变提交 ID。Fork、已下载的克隆和第三方缓存需要分别处理，不能承诺它们随着主仓库更新而消失。
