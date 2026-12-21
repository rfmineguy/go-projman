import plistlib
import subprocess
import sys
import os
import platform
from pathlib import Path
import darwin
import windows
import linux
import common
import argparse
import pprint

default_platform = {
    'darwin': 'macos',
    'windows': 'windows',
    'linux': 'linux',
}.get(platform.system().lower(), 'windows')

def main():
    system = platform.system()
    parser = argparse.ArgumentParser(
                    prog='ProgramName',
                    description='What the program does',
                    epilog='Text at the bottom of help')
    parser.add_argument('-p', '--platform'  , nargs='?', help=(
        'platform to run check for (default: %(default)s)'
    ), default=default_platform)
    parser.add_argument('-e', '--executable', nargs='?', help=(
        'customize path to executable\n',
    ))
    parser.add_argument('-v', '--version-check', action='store_true', help=(
        'perform version check\n'
        '  Without --tag this only verifies that all version numbers agree\n'
        '  With    --tag, also verifies that they match the specified tag'
    ))
    parser.add_argument('-t', '--tag', help=(
        'version tag to check against'
    ))
    args = parser.parse_args()

    root = Path(common.find_root())
    plat = args.platform
    executable = Path(args.executable)
    expected = args.tag
    results = None
    if plat.lower() == 'macos':
        results = darwin.collect(root, executable)
    if plat.lower() == 'windows':
        results = windows.collect(root, executable)
    if plat.lower() == 'linux':
        results = linux.collect(root, executable)

    version = results[0]
    versions = {
        value
        for result in results
        for key, value in result.items()
        if key != 'path'
    }
    if len(versions) == 1:
        print(f"✓ Version Check: All versions match... {list(versions)[0]}")
        sys.exit(0)
    else:
        print(f"𐄂 Version Check: Not all versions match")
        versions = [list(x.values())[1] for x in results]
        paths = [list(x.values())[0] for x in results]
        commonpath = os.path.commonpath(paths)
        for path, version in zip(paths, versions):
            print(f"{os.path.relpath(path, root):<40} - {version}")
        sys.exit(1)

if __name__ == "__main__":
    main()
