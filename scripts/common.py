import sys
import os
from pathlib import Path
import subprocess

results   = []

def fail(path, message):
    results.append({
        "type": "fail",
        "message": f"FAIL: {message}",
        "path": path
    })


def check(path, name, actual, expected):
    if str(actual) != str(expected):
        fail(path, f"{name}: expected {expected!r}, got {actual!r}")
        return

    results.append({
        "type": "success",
        "message": f"OK: {name} = {expected}",
        "path": path
    })


def find_root(path = '.'):
    try:
        root = subprocess.check_output(
            ['git', 'rev-parse', '--show-toplevel'],
            cwd=path,
            stderr=subprocess.DEVNULL,
            text=True
        ).strip()
        return Path(root)
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None


from collections import defaultdict
from pathlib import Path

def report(results):
    grouped = defaultdict(list)

    for result in results:
        grouped[result["path"]].append(result)

    passed = 0
    failed = 0

    print("\nValidation Report")
    print("─" * 60)

    for path, checks in grouped.items():
        file_failed = any(
            check["message"].startswith("FAIL:")
            for check in checks
        )

        status = "FAIL" if file_failed else "PASS"

        print(f"\n{path} [{status}]")

        for check in checks:
            message = check["message"]
            is_failure = message.startswith("FAIL:")

            print(f"  {'✗' if is_failure else '✓'} {message}")

            if is_failure:
                failed += 1
            else:
                passed += 1

    print("\n" + "─" * 60)
    print(f"Results: {passed} passed, {failed} failed")
    print(f"Files:   {sum(all(not c['message'].startswith('FAIL:') for c in checks) for checks in grouped.values())} passed, "
                    f"{sum(any(c['message'].startswith('FAIL:') for c in checks) for checks in grouped.values())} failed")
