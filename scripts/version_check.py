import plistlib
import subprocess
import sys
import platform
from pathlib import Path
import darwin
import windows
import linux
import common

def main():
    if len(sys.argv) != 2:
        common.fail("Usage: version-check.py <version/tag>")

    expected = sys.argv[1].removeprefix("v")
    #app = Path(sys.argv[2])
    root = common.find_root()
    system = platform.system()

    if system.lower() == 'darwin':
        app = Path("bin/projman.app")
        darwin.verify(root, app, expected)
    if system.lower() == 'windows':
        windows.verify()
    if system.lower() == 'linux':
        linux.verify()


    common.report(common.results)

if __name__ == "__main__":
    main()
