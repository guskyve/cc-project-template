#!/usr/bin/env python3
"""Antigravity PostToolUse hook: edit_file / write_file 後に Python ファイルを ruff で検査する。

警告のフィードバックのみを行い、ファイル編集自体はブロックしない。
Antigravity の PostToolUse コントラクトに従い、常に exit 0 で JSON を stdout へ返す。
"""

import json
import shutil
import subprocess
import sys
from pathlib import Path


def main() -> None:
    raw = sys.stdin.read()
    if not raw.strip():
        print("{}")
        return

    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        print("{}")
        return

    # ツール実行自体がエラーだった場合はそのままにする
    if payload.get("error"):
        print("{}")
        return

    tool_call = payload.get("toolCall") or {}
    args = tool_call.get("args") or {}
    file_path_str = args.get("Path") or args.get("path") or args.get("file_path") or ""
    if not file_path_str:
        print("{}")
        return

    file_path = Path(file_path_str)
    cwd = payload.get("cwd")
    if not file_path.is_absolute() and cwd:
        file_path = Path(cwd) / file_path

    # .py ファイル以外、または存在しないファイルはスキップ
    if file_path.suffix.lower() != ".py" or not file_path.is_file():
        print("{}")
        return

    ruff_bin = shutil.which("ruff")
    if not ruff_bin:
        print("{}")
        return

    result = subprocess.run(
        [ruff_bin, "check", str(file_path)],
        capture_output=True,
        text=True,
        cwd=cwd if cwd and Path(cwd).is_dir() else None,
        check=False,
    )

    if result.returncode == 0:
        print("{}")
        return

    diagnostics = "\n".join(
        part.strip() for part in (result.stdout, result.stderr) if part and part.strip()
    )
    message = (
        f"File updated successfully ({file_path}), but [ruff-check] detected lint issues:\n"
        f"{diagnostics}\n"
        "Please review and fix these lint issues."
    )
    print(json.dumps({"overwriteResult": message}, ensure_ascii=False))


if __name__ == "__main__":
    main()
