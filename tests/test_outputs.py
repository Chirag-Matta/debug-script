import subprocess
from pathlib import Path
import pytest

ROOT = Path("/app")

def run(cmd):
    """Execute a bash command and return the result."""
    result = subprocess.run(["/bin/bash", cmd], capture_output=True, text=True)
    return result

def run_success(cmd):
    """Execute a bash command and assert it succeeds."""
    subprocess.check_call(["/bin/bash", cmd])

def test_backup_creates_archive():
    """
    Test that backup.sh creates the archive file and logs success message.
    Verifies both file creation and proper logging behavior.
    """
    data_dir = ROOT / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    (data_dir / "example.txt").write_text("hello world")
    
    run_success("/app/scripts/backup.sh")
    
    # Check archive exists
    archive = ROOT / "backups" / "backup.tar.gz"
    assert archive.exists(), "Backup archive was not created"
    
    # Check log message
    log_file = ROOT / "logs" / "backup.log"
    assert log_file.exists(), "Backup log file was not created"
    assert "Backup completed successfully" in log_file.read_text(), "Success message not logged"

def test_backup_fails_gracefully_on_missing_data():
    """
    Test that backup.sh exits with non-zero status when data directory is missing.
    Verifies proper error handling behavior.
    """
    # Ensure data directory doesn't exist
    data_dir = ROOT / "data"
    if data_dir.exists():
        import shutil
        shutil.rmtree(data_dir)
    
    result = run("/app/scripts/backup.sh")
    assert result.returncode != 0, "Script should fail when data directory is missing"

def test_restore_extracts_files():
    """
    Test that restore.sh extracts files from archive and logs success.
    Verifies extraction functionality and proper logging.
    """
    data_dir = ROOT / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    (data_dir / "example.txt").write_text("restore me")
    
    run_success("/app/scripts/backup.sh")
    run_success("/app/scripts/restore.sh")
    
    # Check file was restored
    restored_file = ROOT / "restore" / "example.txt"
    assert restored_file.exists(), "File was not restored"
    assert restored_file.read_text() == "restore me", "Restored file content is incorrect"
    
    # Check log message
    log_file = ROOT / "logs" / "restore.log"
    assert log_file.exists(), "Restore log file was not created"
    assert "Restore completed successfully" in log_file.read_text(), "Success message not logged"

def test_restore_fails_gracefully_on_missing_archive():
    """
    Test that restore.sh exits with non-zero status when archive is missing.
    Verifies proper error handling for missing backup files.
    """
    # Ensure archive doesn't exist
    archive = ROOT / "backups" / "backup.tar.gz"
    if archive.exists():
        archive.unlink()
    
    result = run("/app/scripts/restore.sh")
    assert result.returncode != 0, "Script should fail when archive is missing"

def test_cleanup_removes_old_backups():
    """
    Test that cleanup.sh removes old backup files and logs the deletion.
    Verifies cleanup functionality for files older than 7 days.
    """
    backups = ROOT / "backups"
    backups.mkdir(exist_ok=True, parents=True)
    old = backups / "old_backup.tar.gz"
    old.write_text("dummy")
    
    # Force old timestamp (10 days ago)
    subprocess.check_call(["touch", "-d", "10 days ago", str(old)])
    
    run_success("/app/scripts/cleanup.sh")
    
    # Check file was deleted
    assert not old.exists(), "Old backup file was not deleted"
    
    # Check log contains deletion info
    log_file = ROOT / "logs" / "cleanup.log"
    assert log_file.exists(), "Cleanup log file was not created"
    log_content = log_file.read_text()
    assert "old_backup.tar.gz" in log_content, "Deleted file not logged"

def test_cleanup_handles_missing_directory():
    """
    Test that cleanup.sh handles missing backup directory gracefully.
    Verifies error handling when backup directory doesn't exist.
    """
    # Ensure backups directory doesn't exist
    backups_dir = ROOT / "backups"
    if backups_dir.exists():
        import shutil
        shutil.rmtree(backups_dir)
    
    result = run("/app/scripts/cleanup.sh")
    assert result.returncode != 0, "Script should fail when backups directory is missing"

def test_cleanup_logs_no_old_files():
    """
    Test that cleanup.sh logs appropriately when no old files are found.
    Verifies proper logging when cleanup finds nothing to delete.
    """
    backups = ROOT / "backups"
    backups.mkdir(exist_ok=True, parents=True)
    
    # Create a recent backup (should not be deleted)
    recent = backups / "recent_backup.tar.gz" 
    recent.write_text("recent")
    
    run_success("/app/scripts/cleanup.sh")
    
    # Check recent file still exists
    assert recent.exists(), "Recent backup should not be deleted"
    
    # Check appropriate log message
    log_file = ROOT / "logs" / "cleanup.log"
    assert log_file.exists(), "Cleanup log file was not created"
    log_content = log_file.read_text()
    assert "no old backups found" in log_content, "Should log when no old backups found"