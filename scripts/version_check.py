import plistlib
import subprocess
import sys
import platform
from pathlib import Path
import darwin
import windows
import linux
import common
import argparse

default_platform = {
    'darwin': 'macos',
    'windows': 'windows',
    'linux': 'linux',
}.get(platform.system().lower(), 'windows')

default_executable_path = {
    'darwin': 'bin/projman.app',
    'windows': '<unknown>',
    'linux': '<unknown>'
}.get(platform.system().lower(), 'windows')

def main():
    sys = platform.system()
    parser = argparse.ArgumentParser(
                    prog='ProgramName',
                    description='What the program does',
                    epilog='Text at the bottom of help')
    parser.add_argument('-p', '--platform'  , nargs='?', help=(
        'platform to run check for (default: %(default)s)'
    ), default=default_platform)
    parser.add_argument('-e', '--executable', nargs='?', help=(
        'customize path to executable (default %(default)s)\n'
    ), default=default_executable_path)
    parser.add_argument('-v', '--version-check', nargs='?', help=(
        'version to check'
    ), required=True)
    args = parser.parse_args()

    expected = args.version_check.removeprefix("v")
    plat = args.platform
    executable = args.executable

    root = Path(common.find_root())
    executable = Path(executable)
    if plat.lower() == 'macos':
        darwin.verify(root, executable, expected)
    if plat.lower() == 'windows':
        windows.verify(root, executable, expected)
    if plat.lower() == 'linux':
        linux.verify(root, executable, expected)

    common.report(common.results)

if __name__ == "__main__":
    main()
