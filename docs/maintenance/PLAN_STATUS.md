# 项目计划与功能状态盘点

更新日期：2026-09-16。仓库保持线性 `master`；此前历史整理及首次 GitHub 推送已完成，见[仓库整理报告](../validation/2026-09-10-repository-reorganization.md)。GLX、XFIXES、输入处理、RENDER/RECORD、XKB、XSYNC/PRESENT/屏保及认证补充修复均已合入；输入整合阶段的完整构建及 73 项测试通过，GUI-001 已按维护者决定关闭，不再跟进。

前组进展：RENDER/RECORD 已取得维护者“没问题”的实际使用确认并快进合入 master；合入后 97 项测试通过、0 跳过，见[本组报告](../validation/2026-09-10-render-record.md)。临时分支和工作区登记已清理，运行目录保留；此前 73 项测试属于输入整合阶段。

上一组进展：[XKB 修复](../validation/2026-09-10-xkb.md)已取得维护者“没问题，继续”的使用确认并快进合入 master。8 项问题及相关 17 个上游提交完成整合；合入后 158 项测试通过、0 跳过。临时分支和工作区登记已清理，运行目录保留。

本组进展：[XSYNC/PRESENT/屏保修复](../validation/2026-09-11-sync-present.md)及[Windows 认证补充修复](../validation/2026-09-11-auth-binary.md)均已取得各自实际使用确认，快进合入 master。合入前后各 201 项测试通过、0 跳过，临时分支及工作区登记已清理，运行目录保留；双向复制未测试。

上一组整合：[GLX 属性、字体消费方及 RANDR](../validation/2026-09-14-r3-final.md)已分别提交并取得本版本实际使用确认，快进合入 master；合入前后各 350 项测试通过、0 跳过。启动、gitk、中文显示及重启正常，传统字体、OpenGL 和双向复制未测试。临时分支及工作区登记因自动审批阻止清理而保留。

R4 整合：[字体依赖升级](../validation/2026-09-14-font-dependencies.md)已分别导入 libXfont2 2.0.9 与 FreeType 2.14.3，并补齐公共头文件同步；完整构建通过，已取得启动、gitk、中文显示和重启正常的反馈并快进合入 master；合入前后各 363 项测试通过、0 跳过。字体／字号切换未确认，异常输入回归缺口继续保留；当时发现的 Fontconfig R9 问题已在后续修复中解决。

前组整合：[Fontconfig 目录枚举修复](../validation/2026-09-14-fontconfig-directory.md)已于 2026-09-15 取得本版本使用正常的反馈并快进合入 master；合入前后各 370 项测试通过、0 跳过，5129 个交付运行文件保持不变，未 push。

前组整合：[R5 原生 XML 依赖](../validation/2026-09-15-libxml2-native.md)已于 2026-09-15 取得“R5 正常 ，合入吧”的反馈并快进合入 master；libxml2 2.15.4 与 libiconv 1.19 从源码构建，保留 gzip/HTTP 配置读取。合入前后各 393 项测试通过、0 跳过，5132 个运行文件不变；实际反馈边界见报告，运行目录及工作区保留，未 push。

本文件为当前任务状态入口。**新接手的 AI / 维护者请先读[交接文档](HANDOFF.md)**（构建/测试/CI 命令、开发节奏、遗留项一览）。源码按产品源码、第三方组件和公共头文件分层，目录边界与旧路径对应见[源码目录设计](../designs/2026-09-10-source-layout.md)和[路径映射](../history/2026-09-10-source-path-mapping.json)；前次中文 README、脚本和文档整理见[目录迁移报告](../validation/2026-09-10-readme-layout.md)。构建入口仍为 `scripts/build/buildall.ps1`。`origin` 为 `git@github.com:jackfahdin/ZzXsrv.git`，各项历史验证仍以对应报告中的源码、时间和范围为准。

前组整合：[R6 Expat 2.8.4](../validation/2026-09-15-expat.md)，构建源码 `73e74d4bd`。源码、Windows 静态库及 Mesa 配置回归通过，完整构建经恢复后完成；合入前后各 404 项测试通过、0 跳过，独立运行检查 PASS，5134 个运行文件不变。2026-09-15 取得“R6 正常，合入”的反馈后快进合入 master，运行目录与工作区保留，未 push。

前组整合：[R7 OpenSSL 3.5.8 LTS](../validation/2026-09-15-openssl.md)，构建源码 `e41de0979`。完整 x64 Release All 构建成功，独立运行及旧对象/新 DLL 兼容对照通过。2026-09-15 取得“R7 正常，合入”的反馈后快进合入 master；合入前后各 410 项测试通过、0 跳过，5136 个运行文件不变，运行目录及工作区保留，未推送。

最新整合：[R18 xkbcomp 去控制台窗口 + 版本号 21.1.16.2 + Release 说明修复](../validation/2026-09-20-r18-xkb-noconsole.md)：已于 2026-09-20 取得维护者"没问题了"的实测验收并合入 master。R18 根因：`RunXkbComp()` WIN32 分支经 `system()`/cmd.exe 启动 xkbcomp，无控制台的 vcxsrv 派生控制台子系统程序时 Windows 创建可见控制台窗口、启动约闪两次；修复为 `CreateProcessA` + `CREATE_NO_WINDOW`（单文件 `xkb/ddxLoad.c`），同步等待返回退出码、xkbcomp 失败保持非致命，ANSI 编码语义与被替换的 `system()` 等价。自动化取证：无 cmd/conhost 子进程、xkm 生成 2 次、xwininfo 连通、改名 xkbcomp 非致命语义保持；合并后回归 469 项通过、0 跳过。收尾两提交：版本号 21.1.16.1 → 21.1.16.2（xserver 基底不变，打包修订号 +1；打包测试改独立正则读 XWin.rc，bump 不再动测试）；两个 workflow 的 Release 说明改真实变更列表（`git log --no-merges` 对上一版本/快照 tag 生成 "Changes since ..." + compare 链接，`--notes-file` 发布，本地已用真实 tag 演练）。收尾后全套件再跑 469 项通过、0 跳过。边界保留：英文 locale+中文用户名场景未覆盖（ANSI 语义不变，非回归未改善）、Release 说明新逻辑未在真实 tag 运行验证、新版二进制未单独 GUI 实测。分支与工作区保留。

前组整合：[R16 版本号对齐与 R17 CI 修复链](../validation/2026-09-19-r16-r17-ci-green.md)：已于 2026-09-19 以 CI 真实运行全绿验收并推送 origin（维护者目标"保证 CI 正常执行"达成）。R16 发布版本号对齐上游四段式（解析 XWin.rc `VER_FILEVERSION_STR`=21.1.16.1，产物名 `zzxsrv-21.1.16.1-x64[-slim]-*`，release.yml tag 校验改四段式），合并点本地回归 468 项通过。R17 修复链：runner 固定 windows-2022（windows-2025 已换装 VS2026，vswhere [17.0,18.0) 找不到 VS 秒挂）；两个环境敏感测试修复（8.3 短名比较测试侧 `GetLongPathNameW` 规范化；xlaunch 中文路径配置加载失败为真实产品 bug，`main.cc` 改 `GetCommandLineW`+`CommandLineToArgvW` 转 UTF-8，测试 helper 改 `wmain`）；ISCC 相对路径绝对化。最终验证：continuous-build run 35421088782 三 job 全 success，windows-2022 完整构建 + 468 项测试全过，rolling prerelease 产出 5 个资产（full/slim × setup/portable + SHA256SUMS.txt）。边界保留：VS2026 未适配、xlaunch 产品改动无单独 GUI 实测、ubuntu-latest 26.04 迁移注解暂不影响。分支与工作区保留。

前组整合：[R15 简洁版打包与发布 CI](../validation/2026-09-17-r15-ci-slim.md)：已于 2026-09-17 取得维护者验收（依据子代理自动化验证结果指示直接合入推送：28 项打包测试、4 产物本地产出、slim setup 静默安装/卸载实测；GitHub runner 首跑未验证、admin 安装路径未实测，边界保留）。`package_release.py` 新增 `--edition full|slim`：slim 剔除 Mesa 软件渲染链（swrast_dri/swrastwgl_dri/dxtn）、plink、xlaunch 及其独占 libxml2/libiconv 栈、xclock/xcalc 演示客户端共 13 项，字体全保留；产物矩阵 4 个（full/slim × setup/portable），zip 49.3MB→43.6MB、setup 43.2MB→39.5MB。新增 GitHub Actions：continuous-build 每日快照 rolling prerelease、release.yml 按 v* tag 正式发布（Inno Setup 7.1.0 pin 哈希安装，actionlint preflight 自校验）。无产品代码改动；合并后 461 项回归通过、0 跳过（49.139 秒，针对 R13 候选运行目录，产品代码与合并后 HEAD 逐字节相同）。已验收入口仍为 R13 的 `D:/File/Program/GitHub/zzxsrv-r13-xserver-20260917/dist/x64/Release/xlaunch.exe`。分支、工作区与运行目录保留。

前组整合：[R14 发布打包](../validation/2026-09-17-r14-release.md)：已于 2026-09-17 取得维护者验收并快进合入 master（维护者未人工走安装包 GUI，依据自动化验证结果指示合入；整机 admin 安装路径与安装包 GUI 流程未实测，边界保留）。新增 `tools/package_release.py` 与 `installer/zzxsrv-64.iss`（Inno Setup 7），从便携运行目录产出免安装 zip 与安装包两个产物；安装包默认 per-user 免提权、对话框可选整机安装（Inno 自动按模式路由注册表，无上游 NSIS noadmin 方案的 HKLM 静默失败问题）。以 R13 运行目录为输入实测：zip 5152 文件与 dist 逐路径一致，安装包静默安装/卸载通过，安装产物运行时冒烟（verify_runtime 20 项 + 四个消费者模块）通过；`verify_runtime.py` 排除 Inno 生成的 32 位卸载器存根（新增 1 项测试），新增 package_release 测试 2 项，回归套件 452 → 455 项。无产品代码改动；合并后 455 项回归通过、0 跳过（48.842 秒，针对 R13 候选运行目录，产品代码与合并后 HEAD 逐字节相同）。已验收入口仍为 R13 的 `D:/File/Program/GitHub/zzxsrv-r13-xserver-20260917/dist/x64/Release/xlaunch.exe`。分支、工作区与运行目录保留，未推送。

前组整合：[R13 xserver 上游补充批次（收官）](../validation/2026-09-17-r13-xserver.md)：已于 2026-09-17 取得维护者"没问题"的反馈并快进合入 master（未提供逐项明细，未确认范围保留）。R11 评估的 B/C 档精选 6 个上游提交全部干净 cherry-pick——xkb 成对序列化修复、render 错误路径泄漏、rootless Glyphs damage box 计算错误（multiwindow 文本重绘）、2 项 xserver 许可证文本同步；其余 B/C 档 16 个明确不再导入。完整 x64 Release 构建通过（5155 个交付文件），合入前后各 452 项回归通过、0 跳过。编译源码 `cda929acaafb96d533ec0beb209635ea356458c8`；已验收入口更新为 `D:/File/Program/GitHub/zzxsrv-r13-xserver-20260917/dist/x64/Release/xlaunch.exe`。分支、工作区与运行目录保留，未推送。R11 台账（104 个提交）至此全部处置完毕。

前组整合：[R12 xserver 上游安全补丁批次](../validation/2026-09-17-r12-xserver.md)：已于 2026-09-17 取得维护者"测试通过"的反馈并快进合入 master（未提供逐项明细，未确认范围保留）。按 R11 评估的 A 档从 server-21.1-branch cherry-pick 19 个安全/崩溃修复，17 个干净套用、2 个手工适配（本地 `X11_RESTYPE_NONE` 改名所致）。完整 x64 Release 构建通过（5155 个交付文件），合入前后各 452 项回归通过、0 跳过。编译源码 `2fe3f05341be968ede39821bbc6f8abb93dce83f`；已验收入口更新为 `D:/File/Program/GitHub/zzxsrv-r12-xserver-20260917/dist/x64/Release/xlaunch.exe`。分支、工作区与运行目录保留，未推送。B/C 档未导入。

前组整合：[R9.9 嵌套片段归属澄清](../validation/2026-09-17-r9-fragments.md)：已于 2026-09-17 取得维护者验收并快进合入 master。7 个"未知/未固定"嵌套片段全部得到确定性结论——libregex=gnulib 2014-01-01..03-05 提交窗口（逐字节验证）、libwinmain=VcXsrv 项目原创已证实、dxtn=libtxc_dxtn 20070518 快照经 O3D 转引（逐字节验证）、dirent.h=1.10、msinttypes=r26、xcb utility 头逐文件定位（xcb-util 0.4.1 等）、zlib 条目修正为已验证的 1.3.2。仅更新 SOURCES 清单，无产品代码改动；合入后 452 项回归通过、0 跳过。分支与工作区保留，未推送。R9 系列至此全部完成。

前组整合：[R11 xserver 上游未合入提交适用性评估](../validation/2026-09-17-r11-xserver-applicability.md)：已于 2026-09-17 取得维护者验收并快进合入 master。对 R9.8 筛出的 server-21.1-branch 104 个本地未合入提交逐 commit 判定——A 建议合入 19 个（glyph UAF、colormap 越界读、Xi/Xext 空指针等安全/崩溃修复，漏洞模式均已在本地确认在场）、B 可选 15 个、C 需功能评估 5 个、D 不适用 65 个。纯评估不导入代码，无产品改动；合入后 452 项回归通过、0 跳过。分支与工作区保留，未推送。A 档是否另立 R12 补丁整合由维护者决策。

前组整合：[R9.8 xserver 来源补证](../validation/2026-09-17-r9-xserver.md)：已于 2026-09-17 取得维护者验收并快进合入 master。xserver 记录固定提交 `af86c5cbc2475b410a2edeb0482ac58309296adb` 已在官方仓库核验存在（位于通往 21.2 的 master 线，修正了"21.1.x 附近"的预期）。`src/xorg-server` 本体 1674 个文件逐文件比对：1314 个逐字节相同，263 个差异全部归类（已登记补丁、hw/xwin fork、MSVC/Win32 适配、其他继承适配），无不可解释差异；39 个已登记补丁触及文件与差异集交叉核对零遗漏。纯来源补证，无产品代码改动，不需要重建；合入后 452 项回归通过、0 跳过。分支与工作区保留，未推送。上游 21.1 分支尚有 104 个未合入提交（含安全相关候选），另行评估。

前组整合：[R9.7 四组件来源补证](../validation/2026-09-17-r9-apps.md)：已于 2026-09-17 取得维护者验收并快进合入 master。xkbcomp、xwininfo、mkfontscale、xkeyboard-config 的固定提交均已核验并逐文件比对，差异全部可解释；xkbcomp 继承记录修正为 R8 的官方 1.5.0。纯来源补证，无产品代码改动；合入后 452 项回归通过、0 跳过。分支与工作区保留，未推送。

前组整合：[R9.6 PuTTY 0.85 升级](../validation/2026-09-16-r9-putty.md)：已于 2026-09-16 取得维护者"正常测试通过"的反馈并快进合入 master；SSH 转发真实场景未实测，边界保留。`tools/plink` 升级为官方 0.85 发布归档（SHA-256、GPG 签名与 git tag 三重核验；含 0.84/0.85 安全修复）。完整构建、合入前后各 452 项回归（0 跳过，含 3 项 plink 检查）、候选独立运行检查通过；6 个继承适配保留 5 个、1 个因上游已修复丢弃。编译源码 `e0cad4dbca888c12b88629e76b74726d39642f8d`；5152 个交付文件及摘要不变。分支、工作区与新旧运行目录保留，未推送。

前组整合：[R9.5 PuTTY 来源补证](../validation/2026-09-16-r9-plink.md)：已于 2026-09-16 取得维护者验收并快进合入 master。上游固定提交 `50e360fc7474898b4de0e3533aff50857f2b3289`（`0.83-24-g50e360fc`）已在官方仓库核验存在，682 个本地文件逐文件比对无不可解释差异，明细见 `tools/plink/source-audit.json`。无产品代码改动，不需要重建；合入后 449 项回归通过、0 跳过。PuTTY 0.85 升级另立 R9.6，来源评估结论为继续采用官方上游而非中文 fork（见报告）。

前组整合：[R9.4 Fontconfig 2.18.3](../validation/2026-09-16-r9-fontconfig.md)：R9.4 已于 2026-09-16 取得本版本使用正常的反馈并快进合入 master。Fontconfig 2.18.3 的完整构建、合入前后各 449 项回归（0 跳过）、7 项 Fontconfig 消费者检查、候选独立运行和新旧缓存共存检查通过。编译源码 `6b2f8aecfefd52bd18dee3e95e754309cab6d38e`；5152 个交付文件及摘要不变。本版本实际使用正常，未提供逐项测试明细，未确认范围保留；分支、工作区与新旧运行目录保留，未推送。

前组整合：[R9.3 Pixman](../validation/2026-09-16-r9-pixman.md)：R9.3 已于 2026-09-16 取得“R9.3 正常，合入”的反馈并快进合入 master。Pixman 0.46.4 的完整构建、合入前后各 442 项回归（0 跳过）、候选独立运行和实际 Render 像素检查通过。编译源码 `d9117d088946b0e7a5fa45f19f952c7522d099d3`；5150 个交付文件及摘要不变。本版本实际使用正常，未提供逐项测试明细，未确认范围保留；分支、工作区与新旧运行目录保留，未推送。

前组整合：[R9.2 libxcb](../validation/2026-09-16-r9-xcb.md)：R9.2 已于 2026-09-16 取得“R9.2 正常，合入”的反馈并快进合入 master。libxcb/xcb-proto 保持 1.17.0，补齐来源记录并修正生成器数组分配；完整构建、合入前后各 433 项回归通过（0 跳过），候选独立运行检查通过。构建源码 `17f39e75cfc44c42b8b1af8225841a643d1c510f`；5148 个交付文件及摘要不变。本版本实际使用正常，未提供逐项测试明细，未确认范围保留；分支、工作区及新旧运行目录保留，未推送。

前组整合：[R9.1 libX11 1.8.13](../validation/2026-09-15-r9-libx11.md)已于 2026-09-16 取得“R9.1 正常，合入”的反馈后，已快进合入 master。libX11 1.8.13 的完整构建、合入前后各 425 项回归（0 跳过）和候选独立运行检查通过。构建源码 `f1e9330b0d62078e4a3ed5bdb0b0fecce9f2830d`；5145 个交付文件及摘要不变。本版本实际使用正常，未提供逐项测试明细，未确认范围保留；分支、工作区与运行目录保留，未推送。

前组整合：[R8 键盘、图标与压缩依赖](../validation/2026-09-15-r8-dependencies.md)，构建源码 `4f8ddf84a`。xkbcomp 1.5.0、libXpm 3.5.19、zlib 1.3.2 已于 2026-09-15 取得“R8 正常，合入”的反馈并快进合入 master；合入前后各 420 项测试通过、0 跳过，5143 个运行文件不变。分支与工作区保留，未推送。

此前源码分层已完成，完整 x64 Release 构建、61 项测试及运行验证通过，见[验证报告](../validation/2026-09-10-source-layout.md)。

## 当前结论

先前五份正式实施计划均已完成。第六份“X Server 输入处理”计划现已完成：恢复已实测候选的修复，适配当前目录并整合至主线；本次完整构建、73 项测试（0 跳过）、独立运行验证和代码审查通过，见[整合报告](../validation/2026-09-10-xserver-input-integration.md)。历史候选的 71 项测试属于旧构建；维护者确认基本操作和多窗口使用正常，剪贴板和 OpenGL 未验证，菜单跨屏异常 GUI-001 已按维护者决定关闭，不再跟进，详见[兼容性记录](COMPATIBILITY.md)。XFIXES 已取得维护者“已测试，使用正常”的确认并合入 master；合入后 59 项测试通过，0 跳过，175 个既有运行文件哈希不变。GLX 已整合完成，但没有独立命名的实施计划文件，其进度记录在组件评估和验证报告中。

原 R3 清单的 21 项已核实 X Server 缺口均已修复并完成主线整合，无待整合候选；不等于所有历史问题均已排查。R5、R6、R7、R8、R9.1 已整合；剩余工作为 R2 日常兼容性补录、R4/R5 遗留验证缺口、R9 依赖维护，以及此前受审批限制的临时登记清理。来源目录盘点不代表依赖已经升级，体验和工程方向仍需另行立项。

## 正式计划逐项结算

| 计划 | 实际状态 | 还剩什么 |
| --- | --- | --- |
| [原生 Windows 构建](../plans/2026-09-08-native-windows-build.md) | 已完成，相关实现已进入主线 | 该计划内无待办。Debug/Win32、安装包和 CMake 原本就不属于此次交付 |
| [本地维护基线](../plans/2026-09-09-maintenance-baseline.md) | 已完成，环境报告、运行验证、干净构建及当时标签均有历史记录 | B1–B6 无剩余。旧标签已归档后删除；日常 GUI 全场景属于后续阶段 |
| [第一次历史重组](../plans/2026-09-09-history-restructure.md) | 历史实施已完成，分支方案已被 2026-09-10 单主线规则替代 | 归档与原验收记录保留，不重做旧分支方案 |
| [依赖基线整理](../plans/2026-09-09-component-baseline.md) | 历史实施已完成，来源改由文档清单维护 | 组件实际升级是另一项工作，不恢复 upstream 分支 |
| [XFIXES 请求长度校验](../plans/2026-09-09-xfixes-request-length.md) | 已完成，代码与证据均已合入 master | 本实施计划无剩余；应用场景明细纳入持续兼容性记录 |
| [X Server 输入处理](../plans/2026-09-09-xserver-input.md) | 已合入 master；本次完整构建和 73 项测试通过 | 本计划内无待整合项；GUI-001 已按维护者决定关闭，不再跟进，剪贴板/OpenGL 等未验证范围继续保留 |

11 个旧 worktree 已解除登记，原目录中的计划只是保留副本，不额外计为新任务。旧提交、标签和分支名只用于关联归档证据；当前已不保留这些引用。

[XKB 修复计划](../plans/2026-09-10-xkb.md)已完成实现、验证、实际使用确认和主线整合，无待整合候选；此前历史计划的结算保持不变。

## 已完成的功能与工程能力

| 类别 | 已有内容 | 边界 |
| --- | --- | --- |
| 原生构建 | PowerShell 构建入口、工具检查、分阶段执行、原生生成器 | 已验证目标是 Windows x64 Release；参数接受 Debug/Win32 不代表对应组合已验收 |
| 可运行目录 | Portable 文件整理、随程序所需字体和键盘数据 | 已有便携运行目录；没有交付新版 NSIS 安装包或签名发布 |
| 工程诊断 | 构建环境 JSON、依赖扫描、版本及认证启动检查、结果日志 | 这是构建与验证工具，不等于已改进终端用户的日志入口或错误界面 |
| XSYNC/PRESENT/屏保及认证修复 | 已实测并快进合入 master；合入前后各 201 项测试通过 | 双向复制未测试，逐项应用明细未提供；见[整合报告](../validation/2026-09-11-auth-binary.md) |
| XKB 修复 | 8 项问题及配套提交已合入 master；本组使用正常，合入后 158 项测试通过 | 逐项应用场景未提供，GUI-001 已关闭，不再跟进；见 [本组报告](../validation/2026-09-10-xkb.md) |
| RENDER/RECORD 修复 | 动画光标数量与 RECORD 注册数量检查已合入 master；本组使用正常，合入后 97 项测试通过 | 逐项应用场景未提供，不代表全部图形功能已验证；见[本组报告](../validation/2026-09-10-render-record.md) |
| 输入请求读取修复 | 两处长度转换检查及接收缓冲区共享修复，源码 `e356623330`；整合后共 73 项测试通过 | 人工反馈来自已确认的旧候选；不代表 GUI-001 已修复或全部图形场景已验证 |
| GLX 修复 | 修复已整合进 master，有干净构建、51 项测试和用户“能用”反馈 | 不等于所有 X Server 问题均已排查，也不等于完整 OpenGL 场景覆盖 |
| XFIXES 修复 | 已合入 master，实际使用正常，合入后 59 项测试通过 | 具体 GUI 场景仍缺明细，不等于全部 X Server 修复已完成 |
| 构建过程修正 | 字体配置生成代码的 Windows 路径转义、OpenSSL 构建串行化 | 是构建问题修复；不是 FreeType/Fontconfig/OpenSSL 版本升级 |
| 仓库维护 | 线性 master、旧历史归档、固定来源清单与证据边界、已配置 origin | 来源盘点不是组件升级；旧工作目录保留为普通目录，不再是 worktree |

原有 XLaunch、配置加载、剪贴板、窗口、键盘等 VcXsrv 功能属于继承的产品能力。后续“使用体验”阶段应针对实际问题改进这些能力，不能把它们描述成尚需从零开发，也不能因其存在就视为已经全面验证。

## 真正剩余的工作

R9 Fontconfig 目录枚举修复 `cd444aa641d50355c0d7b47f4a7167b78e313e45` 已于 2026-09-15 取得本版本“没问题，继续”的反馈并快进合入 master。合入前后各 370 项测试通过、0 跳过，缓存创建及重载均为 2 条记录；本项实现与整合已完成。逐项人工未确认范围及构建恢复过程见 [整合报告](../validation/2026-09-14-fontconfig-directory.md)。

原 R1（XFIXES 收尾）和 R10（状态文档收敛）已完成；保留其余编号便于追踪。

| 编号 | 工作 | 当前状态 | 具体完成条件 |
| --- | --- | --- | --- |
| R2 | 日常兼容性清单 | 最新 R9.1 版本反馈使用正常，未给逐项明细；R4 原有逐项结果保留，字体／字号切换未确认，传统字体、OpenGL 和双向复制未测试，GUI-001 已关闭 | 继续补齐 Linux/应用版本、连接方式、中文输入、传统字体、OpenGL 和剪贴板等证据；未测试项不写为通过 |
| R3 | 其余 X Server 修复核对与分组实施 | [历史清单](../validation/2026-09-09-xserver-applicability.md)21/21 项已整合；最后三项分别提交，合入前后各 350 项测试通过，见[整合报告](../validation/2026-09-14-r3-final.md) | 本清单修复无剩余；自动审批阻止临时登记清理，分支与 worktree 暂保留。新发现问题另行评估 |
| R4 | 字体链路 | libXfont2 2.0.9、FreeType 2.14.3 已取得有限实际反馈并合入；合入前后各 363 项测试通过；[报告](../validation/2026-09-14-font-dependencies.md) | 升级整合已完成；字体／字号切换未确认，异常输入回归被自动安全审核拒绝而未执行，继续保留验证缺口；Fontconfig 重复缓存另列 R9 |
| R5 | libxml2 来源与重建 | [已合入](../validation/2026-09-15-libxml2-native.md)：`af0cd70e4` 从源码构建 libxml2 2.15.4 + iconv 1.19，适配 gzip/HTTP，重编消费者；393 项自动回归通过、0 跳过；本版本反馈使用正常 | 实现与整合已完成。HTTPS/真实代理等未验收，原 2.9.1 二进制的历史来源未知项保留 |
| R6 | Expat | [已合入](../validation/2026-09-15-expat.md)：官方 2.8.4，修正 Windows 配置并重建整包；404 项测试通过、0 跳过，本版本实际使用正常 | 实现与整合已完成；Mesa 当前未启用 WITH_XMLCONFIG，本次保留静态配置，不升级 Mesa；日常人工未测范围继续保留 |
| R7 | OpenSSL 版本维护 | [已合入](../validation/2026-09-15-openssl.md)：官方 3.5.8 LTS，完整构建与合入前后各 410 项测试通过、0 跳过；本版本实际使用正常 | 实现与整合已完成；仅 x64 Release 完整产品已验证，日常人工未测范围继续保留 |
| R8 | xkbcomp、libXpm、zlib | [已合入](../validation/2026-09-15-r8-dependencies.md)：1.5.0、3.5.19、1.3.2；本版本实际使用正常，合入前后各 420 项回归通过 | 实现与整合已完成；未确认的人工场景继续保留 |
| R9 | 其余依赖与来源清单 | [来源目录盘点](../dependencies/SOURCES.md)已完成；Fontconfig 目录枚举修复已获本版本反馈并整合；部分精确来源仍未知 | libX11 1.8.13 的 R9.1 已获本版本反馈并合入，合入前后各 425 项回归通过；R9.2 libxcb 来源核验和生成器修正已验收并合入，合入前后各 433 项通过；R9.3 Pixman 0.46.4 已验收并合入，合入前后各 442 项通过；R9.4 Fontconfig 2.18.3 已验收并合入，合入前后各 449 项通过、0 跳过；R9.5 PuTTY 固定提交来源补证已验收并合入；R9.6 PuTTY 0.85 已验收并合入，合入前后各 452 项通过、0 跳过；R9.7 xkbcomp/xwininfo/mkfontscale/xkeyboard-config 来源补证已验收并合入；R9.8 xserver 固定提交补证已验收并合入，合入后 452 项通过、0 跳过；后续归属澄清已立 R9.9 并验收合入：libregex、libwinmain、libtxc_dxtn 等 7 个嵌套片段全部得到确定性结论，合入后 452 项通过、0 跳过；xserver 上游 21.1 分支 104 个未合入提交的适用性评估已另立 R11，已验收并合入（A 19 / B 15 / C 5 / D 65）；A 档 19 个修复已立 R12 并验收合入，合入前后各 452 项通过、0 跳过；B/C 档是否继续导入由维护者另行决策 |

R3 原清单的代码修复和主线整合已完成；临时登记清理的限制见整合报告。R4、R5、R6、R7 升级已整合，遗留验证缺口继续跟踪；R8 三项、R9.1 libX11、R9.2 libxcb、R9.3 Pixman 及 R9.4 Fontconfig 已验收并合入。R9 仍为独立维护项，具体版本和补丁须在执行时确认，不能照抄早期评估表直接替换。

## 暂缓或尚未立项的方向

| 方向 | 目前定位 |
| --- | --- |
| 启动配置、用户日志入口、错误提示、中文说明改进 | 路线图第三阶段方向；尚无逐项问题清单、设计和实施计划。原有功能仍然存在 |
| 整仓 CMake 迁移 | 未立项；已合入的 R5 将 CMake 用于 iconv/libxml2 子构建，服务器仍使用 mhmake，不等于整仓迁移 |
| Mesa 整体升级 | 早期评估明确暂缓，等待实际问题或明确收益；相关小补丁和 Expat 更新可独立处理 |
| Debug、Win32、多机环境 | 当前验收范围之外；有需求时另立验证范围 |
| 安装包、签名、版本标识与正式发布 | 尚未实施，不属于已完成 Portable 整理的欠交部分 |
| CI、产品发布、归档异地备份 | 本轮已配置 origin 并安排普通首次源码推送；CI、产品发布和本地归档的异地备份仍未实施 |
| 自动依赖更新或定时监控 | 没有启用；维护规则不是后台自动执行任务 |
| GUI-001：gitk 已打开菜单跨屏后停留原屏 | 已关闭，不再跟进；维护者表示其他环境也有同类现象，明确要求忽略。保留历史记录，见[兼容性记录](COMPATIBILITY.md) |

## 当前主线、归档与运行版本

| 对象 | 当前状态 | 使用边界 |
| --- | --- | --- |
| master | 唯一长期本地工作分支；R3 至 R8、R9.1 至 R9.9、R11 至 R18 及认证、Fontconfig 补充修复均已整合；已快进至 `3ba3f2256c`（当前版本号 21.1.16.2） | 最新取得人工反馈的构建源码 `cda929acaafb96d533ec0beb209635ea356458c8`（R13，本版本实测通过）；随后的整合与来源补证文档提交不改变已验证的生产代码 |
| codex/fontconfig-20260914 | 修复已合入，分支与工作区保留 | 构建源码 `cd444aa641d50355c0d7b47f4a7167b78e313e45`；本版本实际使用正常，逐项未测范围保留 |
| codex/libxml2-20260915 | R5 已合入，分支与工作区保留 | 构建源码 `af0cd70e417d8bce105afe07b59e6b5c8298a396`；本版本实际使用正常，逐项未测范围保留 |
| codex/expat-20260915 | R6 已合入，分支与工作区保留 | 构建源码 `73e74d4bdc69b242d8605d41a7ae9c542312568f`；本版本实际使用正常，逐项未测范围保留 |
| codex/openssl-20260915 | R7 已合入，分支与工作区保留 | 构建源码 `e41de0979d1c842157656c704529a3bf009c6636`；本版本实际使用正常，逐项未测范围保留 |
| codex/r8-20260915 | R8 已合入，分支与工作区保留 | 构建源码 `4f8ddf84ae9f7e1da90a884577c31fa703f04725`；本版本实际使用正常，逐项未测范围保留 |
| codex/r9-libx11-20260915 | R9.1 已合入，分支与工作区保留 | 构建源码 `f1e9330b0d62078e4a3ed5bdb0b0fecce9f2830d`；本版本实际使用正常，逐项未测范围保留 |
| codex/r9-pixman-20260916 | R9.3 已合入，分支与工作区保留 | Pixman 0.46.4；编译源码 `d9117d088`，本版本实际使用正常，合入前后各 442 项通过、0 跳过 |
| codex/r9-fontconfig-20260916 | R9.4 已合入，分支与工作区保留 | Fontconfig 2.18.3；编译源码 `6b2f8aec`，本版本实际使用正常，合入前后各 449 项通过、0 跳过 |
| codex/r9-plink-20260916 | R9.5 已合入，分支与工作区保留 | PuTTY 固定提交已核验，无产品代码改动；逐文件比对明细见 `tools/plink/source-audit.json` |
| codex/r9-putty-20260916 | R9.6 已合入，分支与工作区保留 | PuTTY 0.85；编译源码 `e0cad4dbca`，本版本常规场景使用正常，合入前后各 452 项通过、0 跳过；SSH 转发真实场景未实测 |
| codex/r9-apps-20260916 | R9.7 已合入，分支与工作区保留 | 四组件固定提交已核验，无产品代码改动；明细见各组件 `source-audit.json` |
| codex/r9-xserver-20260917 | R9.8 已合入，分支与工作区保留 | xserver 固定提交已核验，本体逐文件比对无不可解释差异；无产品代码改动，明细见 `src/xorg-server/source-audit.json` |
| codex/r11-xserver-20260917 | R11 已合入，分支与工作区保留 | 104 个未合入提交逐 commit 判定（A 19 / B 15 / C 5 / D 65）；纯评估，无产品代码改动 |
| codex/r9-fragments-20260917 | R9.9 已合入，分支与工作区保留 | 7 个嵌套片段归属全部澄清并更新 SOURCES 清单；无产品代码改动 |
| codex/r12-xserver-20260917 | R12 已合入，分支与工作区保留 | 19 个上游安全补丁 cherry-pick；编译源码 `2fe3f05341`，本版本实测通过，合入前后各 452 项通过、0 跳过 |
| codex/r13-xserver-20260917 | R13 已合入，分支与工作区保留 | 6 个上游补充补丁 cherry-pick（含许可证文本同步）；编译源码 `cda929acaa`，本版本实测通过，合入前后各 452 项通过、0 跳过 |
| codex/r14-release-20260917 | R14 已合入，分支与工作区保留 | Inno Setup 安装包 + 免安装 zip 打包能力；无产品代码改动，产物以 R13 运行目录实测 |
| codex/r15-ci-slim-20260917 | R15 已合入，分支与工作区保留 | slim 简洁版打包（13 项剔除，字体保留）+ GitHub Actions 发布 CI；无产品代码改动 |
| codex/r16-version-20260917 | R16 已合入并推送，分支与工作区保留 | 版本号对齐上游四段式（XWin.rc 21.1.16.1）；合并点本地回归 468 项通过 |
| codex/r17-ci-testfixes-20260919 | R17 已合入并推送，分支与工作区保留 | CI 修复链（windows-2022 固定、8.3 短名、ISCC 绝对路径）+ xlaunch 中文路径真实产品修复；CI run 35421088782 全绿 |
| codex/r18-xkb-noconsole-20260920 | R18 已合入，分支与工作区保留 | xkbcomp 去控制台窗口（CreateProcessA + CREATE_NO_WINDOW），维护者实测"没问题了"；含版本号 21.1.16.2 与 Release 说明修复两个收尾；合并后 469 项回归通过、0 跳过 |
| codex/r9-xcb-20260916 | R9.2 已合入，分支与工作区保留 | 构建源码 `17f39e75cfc44c42b8b1af8225841a643d1c510f`；本版本实际使用正常，合入前后各 433 项通过、0 跳过 |
| codex/r3-final-20260914 | 已合入的临时分支，因自动审批阻止清理而保留 | 工作区及运行目录仍在原路径，未解除 Git 登记 |
| 旧引用和提交 | 已归档；upstream、旧工作分支及旧 tags 已删除 | 通过[整理报告](../validation/2026-09-10-repository-reorganization.md)查映射和归档，不再按旧名称操作 |
| 原输入候选，历史源码 c06e0db16 | 已实测，修复已按当前目录恢复并合入主线 | 旧运行目录继续保留；常用操作正常，剪贴板/OpenGL 等未验证，GUI-001 已关闭，不再跟进 |
| 11 个旧工作目录 | 已解除 Git worktree 登记，源码和运行文件在原路径保留 | 不对这些目录运行 git -C 并假定访问的是原检出 |

输入候选保存在原普通目录，并另存于本机忽略目录的 `.local-validation/reorganize-20260910/pending-input-source.patch` 和 `.local-validation/reorganize-20260910/current-development.bundle`。本次已恢复并整合代码，归档材料继续用于追溯；不要再把它当作未完成候选重复导入。

历史测试数字对应各自源码阶段：初始基线 43 项、GLX 51 项、XFIXES 59 项、输入候选 71 项。它们均不代表本轮重新运行的产品测试。旧报告中提到的分支和标签属于当时语境，当前状态以本页为准。

本机运行目录分别为：

- 初始基线：`D:/File/Program/GitHub/vcxsrv-baseline-20260909-121720/dist/x64/Release`，来源 `a4adc3dc3`。
- 已有用户可用反馈的 GLX 版本：`D:/File/Program/GitHub/vcxsrv-glx-20260909-1625/dist/x64/Release`，来源 `5f6c9a930`。
- 已确认可用并合入的 XFIXES 版本：`D:/File/Program/GitHub/vcxsrv-xfixes-20260909-1800/dist/x64/Release`，来源 `1e4a1cf51`；历史 summary 为 PASS，tests.log 为 59 项通过。
- 输入处理候选：`D:/File/Program/GitHub/vcxsrv-input-20260909-2110/dist/x64/Release`，历史来源 `c06e0db16`；历史完整自动验证 PASS，维护者已明确确认本次测试该版本，逐项范围见兼容性记录。该目录和初版 `vcxsrv-input-20260909-2130` 均已是普通保留目录，后者只保留源码，没有运行候选。
- 主仓库 `dist/x64/Release`：维护者反馈已使用 `scripts/build/buildall.ps1 -Jobs 30` 编译当前主线；本次输入候选反馈明确不属于该目录。输入修复随后已进入源码，但旧主目录产物不会自动更新；本次已验证的新运行目录为 `D:/File/Program/GitHub/zzxsrv-input-20260910/dist/x64/Release`，源码 `e356623330a568afd254aa8804d6fafdfef29d95`。

前组已确认可用的运行目录为 `D:/File/Program/GitHub/zzxsrv-render-record-20260910/dist/x64/Release`，源码 `a8bc1793a2a24617794d46416ce11c4ab3ec6696`，已作为普通目录保留。主仓库源码已更新，原 dist 产物不会自动重编译。

前组已确认并已整合的运行目录为 `D:/File/Program/GitHub/zzxsrv-xkb-20260910/dist/x64/Release`，构建源码 `b9081dd495558c1f0f8ef911179015ae109b4256`。该目录已作为普通目录保留；主仓库源码已合入 XKB，主目录 dist 需自行编译才会更新。

前组认证运行目录 `D:/File/Program/GitHub/zzxsrv-auth-20260911/dist/x64/Release` 继续保留，构建来源 `281ee081e56ca22fe1a7fa55c7c1d3ff16f13c20`；原 SYNC 候选也保留为普通目录。

R3 已确认并整合的运行目录为 `D:/File/Program/GitHub/zzxsrv-r3-final-20260914/dist/x64/Release`，构建来源 `3d373e6c55ddded2984b3bca1fe2c8b27b10681e`，仍有 worktree 登记。

已整合的 R4 运行目录为 `D:/File/Program/GitHub/zzxsrv-fonts-20260914/dist/x64/Release`，构建来源 `b0acf97cab01ff80ac70e96152252e58925aa858`。启动、gitk、中文显示和重启正常，字体／字号切换未确认，传统字体、OpenGL 和双向复制未测试。最新已确认并整合的 Fontconfig 运行目录为 `D:/File/Program/GitHub/zzxsrv-fontconfig-20260914/dist/x64/Release`，构建来源 `cd444aa641d50355c0d7b47f4a7167b78e313e45`；本版本实际使用正常，未提供逐项明细，旧运行目录均保留。

已确认并整合的 R5 运行目录为 `D:/File/Program/GitHub/zzxsrv-libxml2-20260915/dist/x64/Release`，构建来源 `af0cd70e417d8bce105afe07b59e6b5c8298a396`，继续保留。

已确认并整合的 R6 运行目录为 `D:/File/Program/GitHub/zzxsrv-expat-20260915/dist/x64/Release`，构建来源 `73e74d4bdc69b242d8605d41a7ae9c542312568f`，继续保留。

已确认并整合的 R7 运行目录为 `D:/File/Program/GitHub/zzxsrv-openssl-20260915/dist/x64/Release`，构建来源 `e41de0979d1c842157656c704529a3bf009c6636`。最新入口见下方 R9.6；合入源码不会自动重编译主目录旧 dist，既有运行目录均保留。

## 建议的收敛顺序

R9.8 已取得维护者验收并完成主线整合（无产品代码改动，运行目录不变），R9 来源核验主体收官。R11 xserver 上游 21.1 分支 104 个未合入提交的适用性评估已取得维护者验收并快进合入 master（纯评估，无产品代码改动，运行目录不变）。R9.9 嵌套片段归属澄清已取得维护者验收并快进合入 master（纯文档改动，运行目录不变），R9 系列全部完成。R12 上游安全补丁批次（R11 A 档 19 个）已取得维护者"测试通过"的反馈并快进合入 master，合入前后各 452 项回归通过、0 跳过。R13 补充批次（R11 B/C 档精选 6 个）已取得维护者"没问题"的反馈并快进合入 master，合入前后各 452 项回归通过、0 跳过；R11 台账（104 个提交）全部处置完毕（A 档 R12、精选 B/C R13、其余 79 个有明确不导入记录）。已验收入口更新为 `D:/File/Program/GitHub/zzxsrv-r13-xserver-20260917/dist/x64/Release/xlaunch.exe`，编译源码 `cda929acaafb96d533ec0beb209635ea356458c8`；上游 21.1 分支后续新修复的跟进转入常态，出现新批次时按同样流程另行立项。

R3 原清单、R4 依赖升级、Fontconfig 目录枚举修复、R5 原生 XML 依赖、R6 Expat、R7 OpenSSL 及 R8 依赖已完成整合。继续保留 R2/R4/R5 验证补录及 R9 独立维护。临时登记清理因审批限制保留待办。不恢复 upstream 源码分支。GUI-001 按维护者要求关闭，不再跟进，未验证场景继续保留在[兼容性记录](COMPATIBILITY.md)。体验改善、整仓 CMake 迁移、Mesa 整体升级和产品发布保留为独立方向。

今后的状态表统一使用“已合入”“开发草稿”“候选待验收”“待评估”“未立项”“暂缓”“历史已替代”，每项同时记录来源提交、验证报告和剩余动作。这样“代码写完”“构建通过”“用户可用”“合入主线”就不会再合成一个含糊的“完成”。

当前已验收入口：`D:/File/Program/GitHub/zzxsrv-r13-xserver-20260917/dist/x64/Release/xlaunch.exe`（R13，编译源码 `cda929acaafb96d533ec0beb209635ea356458c8`，本版本实测通过）。R9.6 已合入，SSH 转发真实场景未实测（边界见 COMPATIBILITY）；R9.7–R9.9 来源补证与归属澄清、R11 评估、R12/R13 补丁批次均已合入。主仓库 dist 为 2026-09-16 晚按 master `139380a92` 的重建产物（449 项回归通过），后续合入的源码变化（含 R12 的 19 个与 R13 的 6 个补丁）不会自动反映到该目录。

当前待验收候选：无。R14 发布打包（Inno 安装包 + 免安装 zip）已验收并合入 master。GitHub CI 发包接线待维护者后续给方案。
