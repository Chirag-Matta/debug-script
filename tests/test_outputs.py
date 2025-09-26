import subprocess
from pathlib import Path

ROOT = Path("/app")

def run(cmd):
    subprocess.check_call(["/bin/bash", cmd])

def test_backup_creates_archive(tmp_path):
    data_dir = ROOT / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    (data_dir / "example.txt").write_text("hello world")
    run("/app/scripts/backup.sh")
    archive = ROOT / "backups" / "backup.tar.gz"
    assert archive.exists()

def test_restore_extracts_files(tmp_path):
    data_dir = ROOT / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    (data_dir / "example.txt").write_text("restore me")
    run("/app/scripts/backup.sh")
    run("/app/scripts/restore.sh")
    restored_file = ROOT / "restore" / "example.txt"
    assert restored_file.exists()
    log_file = ROOT / "logs" / "restore.log"
    assert "Restore completed successfully" in log_file.read_text()

def test_cleanup_removes_old_backups(tmp_path):
    backups = ROOT / "backups"
    backups.mkdir(exist_ok=True, parents=True)
    old = backups / "old_backup.tar.gz"
    old.write_text("dummy")
    # force old timestamp
    subprocess.check_call(["touch", "-d", "10 days ago", str(old)])
    run("/app/scripts/cleanup.sh")
    assert not old.exists()
    log_file = ROOT / "logs" / "cleanup.log"
    assert "old_backup.tar.gz" in log_file.read_text()
