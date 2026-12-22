from pathlib import Path
import subprocess
from common import yml, plist
import sys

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
        values.append({"path": plist_path, "CFBundleVersion":            plist.get("CFBundleVersion")}),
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