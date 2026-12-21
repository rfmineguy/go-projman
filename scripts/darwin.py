from pathlib import Path
import yaml
import plistlib
import subprocess
import common
import sys

def plist(path, check):
    try:
        with path.open("rb") as f:
            #print(f.read())
            plist = plistlib.load(f)
            return check(plist)
    except plistlib.InvalidFileException as e:
        common.fail(path, f'Failed plist check: {path} - Could not parse file')
    except Exception as e:
        common.fail(path, f'Failed plist check: {path} - {e}')

def yml(path, check):
    with path.open() as f:
        yml = yaml.safe_load(f)
        check(yml)

def collect(root, app):
    values = []
    config_path = root / "build" / "config.yml"
    yml(config_path, lambda yml: 
        values.append({"path": config_path, "version": yml['info']['version']}),
    )

    plist_path = root / "build" / "darwin" / "Info.plist"
    plist(plist_path, lambda plist: (
       values.append({"path": plist_path, "CFBundleShortVersionString": plist.get("CFBundleShortVersionString")}),
       values.append({"path": plist_path, "CFBundleVersion":            plist.get("CFBundleVersion")}),
    ))

    plist_path = root / "build" / "darwin" / "Info.dev.plist"
    plist(plist_path, lambda plist: (
        values.append({"path": plist_path, "CFBundleShortVersionString": plist.get("CFBundleShortVersionString")}),
        values.append({"path": plist_path, "CFBundleVersion":            plist.get("CFBundleVersion")}),
    ))

    plist_path = app / "Contents" / "Info.plist"
    plist(plist_path, lambda plist: (
        values.append({"path": plist_path, "CFBundleShortVersionString": plist.get("CFBundleShortVersionString")}),
        values.append({"path": plist_path, "CFBundleShortVersionString": plist.get("CFBundleShortVersionString")}),
        executable := app / "Contents/MacOS" / plist["CFBundleExecutable"],
        result := subprocess.run(
            [str(executable), "--version"],
            capture_output=True,
            text=True,
            check=True,
        ),
        values.append({"path": executable, f"--version": result})
    ))

    return values

def validate(values):
    pass