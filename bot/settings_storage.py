
class SettingsStorage:
    MODES = ("exclusive", "mention_only", "all_channels")

    def __init__(self, database):
        self.database = database

    async def initialize(self):
        await self.database.db.execute("""
            CREATE TABLE IF NOT EXISTS guild_settings (
                guild_id TEXT PRIMARY KEY,
                channel_mode TEXT NOT NULL DEFAULT 'exclusive'
            )
        """)
        await self.database.db.commit()

    async def get_mode(self, guild_id):
        cursor = await self.database.db.execute(
            """
            SELECT channel_mode FROM guild_settings
            WHERE guild_id = ?
            """,
            (str(guild_id),)
        )
        row = await cursor.fetchone()

        return row["channel_mode"] if row else "exclusive"

    async def set_mode(self, guild_id, mode):
        if mode not in self.MODES:
            raise ValueError("Mode tidak dikenal.")

        await self.database.db.execute(
            """
            INSERT INTO guild_settings (guild_id, channel_mode)
            VALUES (?, ?)
            ON CONFLICT(guild_id)
            DO UPDATE SET channel_mode = excluded.channel_mode
            """,
            (str(guild_id), mode)
        )
        await self.database.db.commit()

    async def can_respond(
        self, guild_id, channel_id, is_mentioned
    ):
        mode = await self.get_mode(guild_id)

        if mode == "all_channels":
            return True

        if mode == "mention_only":
            return is_mentioned

        allowed_channels = await self.database.db.execute(
            """
            SELECT 1 FROM guild_channels
            WHERE guild_id = ? AND channel_id = ?
            """,
            (str(guild_id), str(channel_id))
        )

        return await allowed_channels.fetchone() is not None
