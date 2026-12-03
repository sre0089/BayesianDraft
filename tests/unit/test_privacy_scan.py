import subprocess
from pathlib import Path

from scripts.privacy_scan import LOCAL_NAMES, scan_repo


def test_privacy_scan_finds_no_repo_matches() -> None:
    assert scan_repo() == []


def test_scan_rejects_a_personal_label_without_a_local_list(tmp_path: Path) -> None:
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    config = Path("configs/leagues/espn_2026.yaml")
    (tmp_path / config).parent.mkdir(parents=True)
    (tmp_path / config).write_text(config.read_text().replace("Manager 01", "Example Captain"))

    assert scan_repo(tmp_path) == [f"{config}: unexpected manager label in draft slot 1"]


def test_local_list_scans_public_files_and_skips_ignored_data(tmp_path: Path) -> None:
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    (tmp_path / ".gitignore").write_text(f"{LOCAL_NAMES}\ndata/\n")
    (tmp_path / LOCAL_NAMES).parent.mkdir()
    (tmp_path / LOCAL_NAMES).write_text("Example Captain\n")
    (tmp_path / "data").mkdir()
    (tmp_path / "data/local.txt").write_text("Example Captain\n")
    (tmp_path / "notes.txt").write_text("Draft owner\nexample captain\n")

    assert scan_repo(tmp_path) == ["notes.txt:2"]
