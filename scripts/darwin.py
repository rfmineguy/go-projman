from pathlib import Path
import yaml
import plistlib
import subprocess
import common
import sys

def check_plist(path, check):
    try:
        with path.open("rb") as f:
            #print(f.read())
            plist = plistlib.load(f)
            return check(plist)
    except plistlib.InvalidFileException as e:
        common.fail(path, f'Failed plist check: {path} - Could not parse file')
    except Exception as e:
        common.fail(path, f'Failed plist check: {path} - {e}')

def check_yml(path, check):
    with path.open() as f:
        yml = yaml.safe_load(f)
        check(yml)

def verify(root, app, expected):
    config_path = root / "build" / "config.yml"
    check_yml(config_path, lambda yml: (
        common.check(config_path, "build/config.yml", yml["info"]["version"], expected)
    ))

    plist_path = root / "build" / "darwin" / "Info.plist"
    check_plist(plist_path, lambda plist: (
        common.check(plist_path, "CFBundleShortVersionString", plist.get("CFBundleShortVersionString"), expected),
        common.check(plist_path, "CFBundleVersion",            plist.get("CFBundleVersion"),            expected)
    ))

    plist_path = root / "build" / "darwin" / "Info.dev.plist"
    check_plist(plist_path, lambda plist: (
        common.check(plist_path, "CFBundleShortVersionString", plist.get("CFBundleShortVersionString"), expected),
        common.check(plist_path, "CFBundleVersion",            plist.get("CFBundleVersion"),            expected)
    ))

    plist_path = app / "Contents" / "Info.plist"
    check_plist(plist_path, lambda plist: (
        common.check(plist_path, "CFBundleShortVersionString", plist.get("CFBundleShortVersionString"), expected),
        common.check(plist_path, "CFBundleVersion",            plist.get("CFBundleVersion"),            expected),
        executable := app / "Contents/MacOS" / plist["CFBundleExecutable"],
        result := subprocess.run(
            [str(executable), "--version"],
            capture_output=True,
            text=True,
            check=True,
        ),
        common.check(plist_path, "Go executable", result.stdout.strip(), expected)
    ))

    pass