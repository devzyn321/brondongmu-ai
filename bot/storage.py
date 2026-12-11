
class Storage:
    def __init__(self, database):
        self.database = database

    async def save_user(self, user_id, username):
        await self.database.db.execute(
            """
            INSERT INTO users (user_id, username)
            VALUES (?, ?)
            ON CONFLICT(user_id)
            DO UPDATE SET username = excluded.username
            """,
            (str(user_id), username)
        )
        await self.database.db.commit()

    async def add_memory(self, user_id, content):
        await self.database.db.execute(
            "INSERT INTO users (user_id) VALUES (?) "
            "ON CONFLICT(user_id) DO NOTHING",
            (str(user_id),)
        )

        await self.database.db.execute(
            """
            INSERT INTO memories (user_id, content)
            VALUES (?, ?)
            """,
            (str(user_id), content)
        )
        await self.database.db.commit()

    async def get_memories(self, user_id, limit=20):
        cursor = await self.database.db.execute(
            """
            SELECT content FROM memories
            WHERE user_id = ?
            ORDER BY id DESC
            LIMIT ?
            """,
            (str(user_id), limit)
        )
        rows = await cursor.fetchall()
        return [row["content"] for row in reversed(rows)]

    async def forget_memories(self, user_id):
        await self.database.db.execute(
            "DELETE FROM memories WHERE user_id = ?",
            (str(user_id),)
        )
        await self.database.db.commit()

    async def add_relationship_points(self, user_id, points):
        await self.database.db.execute(
            """
            UPDATE users
            SET relationship_points =
                MAX(0, relationship_points + ?)
            WHERE user_id = ?
            """,
            (points, str(user_id))
        )
        await self.database.db.commit()

    async def get_relationship_points(self, user_id):
        cursor = await self.database.db.execute(
            "SELECT relationship_points FROM users WHERE user_id = ?",
            (str(user_id),)
        )
        row = await cursor.fetchone()
        return row["relationship_points"] if row else 0
