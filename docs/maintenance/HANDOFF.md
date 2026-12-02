# 交接文档：新 AI / 新维护者接手指南

> 最后更新：2026-12-02。本文是项目移交给下一个 AI 或维护者的唯一入口，
> 读这一篇 + 它指向的状态文件即可全面接手。

## 1. 这是什么项目

**ZzXsrv**：VcXsrv（Windows X 服务器）的 fork，在原有基础上做了依赖升级、
上游安全补丁跟进、精简版打包、GitHub CI 发布体系和 Windows 体验修复。

- 主仓库本地路径：`D:/File/Program/GitHub/vcxsrv`
- 远程：`origin = git@github.com:jackfahdin/ZzXsrv.git`（public，默认分支 `master`，保持线性历史）
- 当前版本号：**21.1.16.2**，唯一来源是 `src/xorg-server/hw/xwin/XWin.rc` 的
  `VER_FILEVERSION_STR`。命名规则与上游一致：`<xserver 版本>.<打包修订号>`，
  xserver 基底不变时只 +1 修订号。

## 2. 已完成的工作（按轮次）

| 轮次 | 内容 | 状态 |
|------|------|------|
| R9.1–R9.9 | 依赖升级（Fontconfig 等） | 已合入 |
| R11 | 上游 21.1 分支 104 个提交适用性评估 | 已合入 |
| R12 | 19 个安全补丁 | 已合入 |
| R13 | 6 个收官补丁 | 已合入，用户实测验收 |
| R14 | Inno Setup 安装包 + 便携 zip | 已合入 |
| R15 | slim（简洁版）+ GitHub CI | 已合入 |
| R16 | 四段式版本号与上游对齐 | 已合入 |
| R17 | xlaunch 中文路径 bug + CI 测试修复 | 已合入，CI 全绿 |
| R18 | 启动时控制台窗口闪烁修复（xkbcomp 走 CreateProcess + CREATE_NO_WINDOW） | 已合入，用户验收；v21.1.16.2 发布 CI 运行 39553760525 **success**（2026-12-02 确认） |

权威状态文件：

- `docs/maintenance/PLAN_STATUS.md` —— 每轮的验收结论与边界（**写新进展就更新这里**）
- `docs/dependencies/SOURCES.json` —— 64 条上游补丁/组件来源登记（JSON，写时注意 LF 行尾）
- `docs/validation/` —— 每轮的验收报告，命名 `YYYY-MM-DD-<主题>.md`
- `docs/usage/vcxsrv-options.md` —— vcxsrv 全参数文档
- `docs/maintenance/COMPATIBILITY.md`、`MAINTENANCE.md`、`UPSTREAM.md`

## 3. 构建 / 测试 / 打包命令（照抄可用）

```powershell
# 完整构建（约 12 分钟，x64 Release）
powershell -ExecutionPolicy Bypass -File scripts/build/buildall.ps1 `
  -Stage All -Configuration Release -Architecture x64 -Jobs 16 `
  -PerlPath 'D:\SoftWare\Strawberry\perl\bin\perl.exe' `
  -NasmPath 'D:\SoftWare\Strawberry\c\bin\nasm.exe'
```

注意：构建前 PATH 里要剔除 `D:\SoftWare\Git` 的 `usr/bin`、`bin`、`mingw`，
否则工具链串扰。

```powershell
# 回归测试（当前 469 项；测试日志是 UTF-16LE，用 iconv 转码后看）
powershell -ExecutionPolicy Bypass -File .local-validation/master-rebuild-20260916/run-master-tests.ps1 `
  -Pattern 'test_*.py' -Log '../<目录>/tests-after-merge.log' `
  -SourceCommit <40位SHA> -TaskRoot <worktree路径> -RuntimeDir <最新构建的dist目录>
```

```bash
# 打包（full 默认；slim 加 --edition slim；只出 zip 加 --zip-only）
python tools/package_release.py --dist-dir <dist> [--edition slim] [--zip-only] [--version X]
```

- Inno Setup 7：`D:\SoftWare\Inno Setup 7\ISCC.exe`；CI 用 pin 哈希的 7.1.0
  （`scripts/ci/install-innosetup.ps1`）
- 产物矩阵 4 个：full/slim × setup/portable，外加 SHA256SUMS.txt

## 4. CI/CD 现状与关键机制

两个 workflow（都在 `.github/workflows/`）：

- **continuous-build.yml**：每天 UTC 16:00 + 手动触发；master 无新提交则跳过；
  产出 rolling prerelease `continuous-build`（4 产物 + 校验和）。
- **release.yml**：tag `v<四段式>`（如 `v21.1.16.2`）触发正式发布，
  Release 说明用 `git log --no-merges` 生成真实变更列表；手动触发只构建不发布。

**关键机制（踩过坑）**：

1. **runner 固定 windows-2022**。windows-2025 已换装 VS2026，而
   `buildall.ps1` 的 vswhere 查找范围是 `[17.0,18.0)`，找不到 VS 会秒挂。
   VS2026 适配未做，升级 runner 前必须改这里。
2. **tag 触发的运行锁定用 tag 指向提交里的 workflow 文件**。改了 workflow 后
   必须移动 tag 或打新 tag 重触发，重跑旧运行无效。
3. workflow 改动先本地 lint：
   `PATH=/tmp/lint:$PATH /tmp/lint/actionlint.exe`（shellcheck.exe 同目录；
   /tmp/lint 是会话临时目录，新机器上需重新下载 actionlint/shellcheck）。
4. **gh CLI**：位于 `C:\Program Files\GitHub CLI\gh.exe`（不在 bash PATH），已登录
   jackfahdin。网络不通时先试设 `HTTPS_PROXY=http://127.0.0.1:7897`，
   不通就去掉代理直连（代理服务时开时关）。公开 API 免鉴权可读运行状态，
   读日志需鉴权。

## 5. 开发节奏约定（维护者认可的工作方式，请延续）

1. 每轮开 `codex/rNN-<名>-<日期>` 分支 + `D:/File/Program/GitHub/zzxsrv-rNN-*`
   worktree，候选改动不直接进 master。
2. 维护者实测验收（说"通过/没问题"）后才快进合并到 master → 跑全套回归 →
   写文档四件套（validation 报告、PLAN_STATUS、COMPATIBILITY、validation/README）→ push。
3. **验收边界如实记录，未测不粉饰**（PLAN_STATUS 里每条"边界保留"都是这个原则的产物）。
4. 维护者在意 token 消耗：不挂后台监控、不盯长任务、长构建/长测试交给子代理跑。
5. 所有 worktree、分支、历史 dist 保留，不清理。
6. Python 写 JSON/文本文件时 `open(..., newline='')` 防 CRLF；SOURCES.json 用
   `indent=2 + ensure_ascii=False` + 末尾换行。

## 6. 最新可用构建

含 R17+R18 全部修复的产品构建在：
`D:/File/Program/GitHub/zzxsrv-r18-xkb-noconsole-20260920/dist/x64/Release/`
（git worktree 机制，换机器后按 master HEAD 重新构建即可，无特殊状态。）

## 7. 已记录的遗留项（不要在不知情时"顺手修"）

- **DPI 模糊**：vcxsrv.exe 未内嵌 manifest（`XWin.rc:154` 的 manifest 引用被注释），
  高 DPI 下界面发糊。维护者**明确决定不改**——怕 DPI awareness 影响整个 X 服务器的
  像素映射语义，牵一发动全身。
- 英文 locale + 中文用户名场景下 xkb 临时路径仍是 ANSI（与被替换的 `system()`
  语义等价，非回归，未改善）。
- 安装包 GUI 未人工走查、admin 安装路径未实测、plink SSH 转发未端到端测。
- 本地 plink 测试失败是既有工件元数据问题，非代码问题。

## 8. 维护者的后续方向

- 把 X 服务器**嵌入 SSH 客户端**（MobaXterm 式集成）——slim 版（43.6MB zip / 39.5MB
  setup）就是为此准备的，裁剪清单见 `docs/validation/2026-09-17-r15-ci-slim.md`；
  嵌入集成部分维护者自己实现。
- 继续用 GitHub CI 发包，发布节奏维护者自定。

## 9. 接手后建议的前三件事

1. 读 `docs/maintenance/PLAN_STATUS.md` 全文，了解每轮验收边界。
2. 跑一次完整构建 + 回归（第 3 节命令），确认本机环境可复现 469 项通过。
3. `gh run list --repo jackfahdin/ZzXsrv --limit 5` 确认 CI 现状，
   之后想发版就打 `v<版本号>` tag 推送。
