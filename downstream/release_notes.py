import json
import pathlib

root = pathlib.Path(__file__).resolve().parents[1]
state = json.loads((root / 'downstream/state.json').read_text())
print(f'''同步 [NullMoth 1401 {state["driver_version"]}](https://github.com/nullmoth/1401/commit/{state["upstream_sha"]})。

- 本机页按硬件和安装状态显示 Intel Xe、旧款显卡和代码签名检查提示。开启代码签名检查前，1401 会确认本机的 NMTrust 状态。
- 「实验 → 测试驱动」加入适用显卡的 AMD RDNA 4 和旧款显卡驱动安装入口。「实验 → 功能开关」按 PCI 设备显示上游新增的 AMD 和 Intel 图形测试选项。
- 纳入上游管理员操作环境加固，以及显卡驱动、音频和视频编码诊断改进。
- 继续支持简体中文、繁體中文和 English，并遵循 macOS 的语言与「减少动态效果」设置。

Synced with NullMoth 1401 {state["driver_version"]}.

- The System page shows Intel Xe, older GPU and code-signing guidance when relevant. Restoring code-signing checks requires the upstream NMTrust readiness check.
- Experimental → Test Drivers offers AMD RDNA 4 and older GPU driver kits on eligible hardware. Feature Switches shows new AMD and Intel tests based on PCI device IDs.
- Includes upstream hardening for administrator commands and improved GPU, audio and video encode diagnostics.
- Supports macOS language selection (English, Simplified Chinese and Traditional Chinese) and Reduce Motion.

现有用户可通过「检查更新」升级。手动安装可下载 ZIP 或 DMG。App 使用 ad-hoc 签名，未经过 Apple 公证。驱动继续由上游提供。

Use Check for Updates to upgrade, or download the ZIP or DMG for a manual install. The app is ad-hoc signed and has not been notarized by Apple. Driver packages are supplied by upstream.''')
