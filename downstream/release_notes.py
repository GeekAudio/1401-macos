import argparse
import json
import pathlib

parser = argparse.ArgumentParser()
parser.add_argument('--manual', action='store_true', help='Use manual prerelease download instructions')
args = parser.parse_args()
root = pathlib.Path(__file__).resolve().parents[1]
state = json.loads((root / 'downstream/state.json').read_text())
print(f'''同步 [NullMoth 1401 {state["driver_version"]}](https://github.com/nullmoth/1401/commit/{state["upstream_sha"]})。

- 安装、更新和移除驱动时显示实时日志和已运行时间。部分操作在一段时间内没有新日志时，界面会显示上次输出距今多久。
- 报告页加入「清除旧报告」。同步上游的增量日志、整机诊断、个人信息脱敏以及网络超时处理。
- 同步驱动设置保存修复。旧款显卡已有 Metal 加速时，1401 不再提示重复安装；由 1401 安装的套件仍可管理。

Synced with NullMoth 1401 {state["driver_version"]}.

- Driver installation, updating and removal display live logs and elapsed time.
- The Reports tab can clear old reports. This build includes incremental log collection, machine-wide diagnostics, personal data redaction and request timeouts.
- Driver settings save again. Older GPU kits are offered only where needed, and existing kits remain manageable.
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
