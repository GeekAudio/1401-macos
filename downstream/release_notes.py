import argparse
import json
import pathlib

parser = argparse.ArgumentParser()
parser.add_argument('--manual', action='store_true', help='Use manual prerelease download instructions')
args = parser.parse_args()
root = pathlib.Path(__file__).resolve().parents[1]
state = json.loads((root / 'downstream/state.json').read_text())
print(f'''同步 [NullMoth 1401 {state["driver_version"]}](https://github.com/nullmoth/1401/commit/{state["upstream_sha"]})。

- 遇到尚未包含所选实验驱动的 OpenCore EFI 时，1401 会从 NullMoth 镜像下载对应驱动，核验 SHA-256 后补装。适用于上游支持的 AMD RDNA 3、Navi 22／24、RDNA 2 与 Vega 核显，以及 Intel Rocket Lake。
- 安装流程会把排在 Lilu.kext 前面的 AMFIPass.kext 移至 Lilu.kext 后方。

Synced with NullMoth 1401 {state["driver_version"]}.

- When OpenCore lacks the selected experimental graphics driver, 1401 fetches it from the NullMoth mirror, verifies its SHA-256, and adds it.
- Setup moves AMFIPass.kext after Lilu.kext when their order is reversed.
''')
if args.manual:
    print('''此预发行版提供手动下载。下载 ZIP 或 DMG 后，按 SHA256SUMS.txt 核验文件并将 App 放到「应用程序」。现有 App 自动更新继续使用上一份带更新签名的正式 Release。

This prerelease is available as a manual download. Check the ZIP or DMG against SHA256SUMS.txt and move the app to Applications. In-app updates continue to use the current signed stable release.''')
else:
    print('''现有用户可通过「检查更新」升级，也可下载 ZIP 或 DMG 手动安装。

Use Check for Updates to upgrade, or download the ZIP or DMG for a manual install.''')
print('''
App 使用 ad-hoc 签名。驱动继续由上游提供。

The app is ad-hoc signed. Driver packages are supplied by upstream.''')
