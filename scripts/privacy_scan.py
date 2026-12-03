import os
import re
import subprocess
from pathlib import Path

from bayesiandraft.config import load_league_config

LOCAL_NAMES = Path("configs/private-manager-names.txt")


def scan_repo(root: str | Path = ".") -> list[str]:
    root = Path(root)
    files = subprocess.check_output(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"], cwd=root
    )
    local_names = root / LOCAL_NAMES
    names = local_names.read_text(encoding="utf-8").splitlines() if local_names.exists() else []
    patterns = [
        re.compile(rf"\b{re.escape(name.strip())}\b", re.IGNORECASE)
        for name in names
        if name.strip()
    ]
    findings = []
    for entry in files.split(b"\0"):
        if not entry:
            continue
        relative = Path(os.fsdecode(entry))
        path = root / relative
        if path.is_symlink() or not path.is_file() or relative == LOCAL_NAMES:
            continue
        if relative.parent == Path("configs/leagues") and relative.suffix == ".yaml":
            league = load_league_config(path)
            for slot, manager in enumerate(league.draft_order, start=1):
                if manager.name != f"Manager {slot:02d}":
                    findings.append(f"{relative}: unexpected manager label in draft slot {slot}")
        if patterns:
            try:
                lines = path.read_text(encoding="utf-8").splitlines()
            except UnicodeDecodeError:
                continue
            for number, line in enumerate(lines, start=1):
                if any(pattern.search(line) for pattern in patterns):
                    findings.append(f"{relative}:{number}")
    return findings


def main() -> None:
    findings = scan_repo()
    for finding in findings:
        print(finding)
    raise SystemExit(1 if findings else 0)


if __name__ == "__main__":
    main()
