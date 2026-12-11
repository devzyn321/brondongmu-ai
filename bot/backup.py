
import shutil
from pathlib import Path
from datetime import datetime, timezone


class BackupManager:
    def __init__(self, database_path, backup_dir="./backups"):
        self.database_path = Path(database_path)
        self.backup_dir = Path(backup_dir)

    async def create_backup(self):
        if not self.database_path.exists():
            return None

        self.backup_dir.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now(timezone.utc).strftime(
            "%Y%m%d_%H%M%S"
        )

        backup_path = self.backup_dir / (
            f"brondongmu_{timestamp}.db"
        )

        shutil.copy2(self.database_path, backup_path)

        return str(backup_path)

    def list_backups(self):
        self.backup_dir.mkdir(parents=True, exist_ok=True)

        return sorted(
            self.backup_dir.glob("brondongmu_*.db"),
            reverse=True
        )

    def cleanup(self, keep=10):
        backups = self.list_backups()

        for old_backup in backups[keep:]:
            old_backup.unlink()
