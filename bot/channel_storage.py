
class ChannelStorage:
    def __init__(self, database):
        self.database = database

    async def add_channel(self, guild_id, channel_id):
        await self.database.db.execute(
            """
            INSERT OR IGNORE INTO guild_channels
            (guild_id, channel_id)
            VALUES (?, ?)
            """,
            (str(guild_id), str(channel_id))
        )
        await self.database.db.commit()

    async def remove_channel(self, guild_id, channel_id):
        await self.database.db.execute(
            """
            DELETE FROM guild_channels
            WHERE guild_id = ? AND channel_id = ?
            """,
            (str(guild_id), str(channel_id))
        )
        await self.database.db.commit()

    async def get_channels(self, guild_id):
        cursor = await self.database.db.execute(
            """
            SELECT channel_id FROM guild_channels
            WHERE guild_id = ?
            """,
            (str(guild_id),)
        )
        rows = await cursor.fetchall()
        return [row["channel_id"] for row in rows]

    async def clear_channels(self, guild_id):
        await self.database.db.execute(
            "DELETE FROM guild_channels WHERE guild_id = ?",
            (str(guild_id),)
        )
        await self.database.db.commit()
