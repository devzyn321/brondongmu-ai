
import aiosqlite
from pathlib import Path


class Database:
    def __init__(self, data_dir="./data"):
        self.data_dir = Path(data_dir)
        self.db_path = self.data_dir / "brondongmu.db"

    async def connect(self):
        self.data_dir.mkdir(parents=True, exist_ok=True)

        self.db = await aiosqlite.connect(self.db_path)
        self.db.row_factory = aiosqlite.Row

        await self.db.execute("PRAGMA journal_mode=WAL")
        await self.db.execute("PRAGMA foreign_keys=ON")

        await self.create_tables()

    async def create_tables(self):
        await self.db.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            user_id TEXT PRIMARY KEY,
            username TEXT,
            relationship_points INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS memories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(user_id)
                ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS guild_channels (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            guild_id TEXT NOT NULL,
            channel_id TEXT NOT NULL,
            UNIQUE(guild_id, channel_id)
        );
        """)

        await self.db.commit()

    async def close(self):
        if hasattr(self, "db"):
            await self.db.close()
