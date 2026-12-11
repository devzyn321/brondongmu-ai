
import discord
from discord.ext import commands

from .config import Config
from .database import Database
from .storage import Storage
from .gemini_client import GeminiClient
from .conversation import ConversationManager
from .channel_storage import ChannelStorage
from .settings_storage import SettingsStorage
from .channel_commands import ChannelCommands
from .settings_commands import SettingsCommands
from .cooldown import CooldownManager
from .security import clean_text, is_valid_message


class BrondongmuBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        intents.members = True

        super().__init__(
            command_prefix="!",
            intents=intents,
            help_command=None
        )

        self.database = None
        self.storage = None
        self.gemini = None
        self.conversation = None
        self.channel_storage = None
        self.settings_storage = None
        self.cooldown = CooldownManager(3)

    async def setup_hook(self):
        Config.validate()

        self.database = Database(Config.DATA_DIR)
        await self.database.connect()

        self.storage = Storage(self.database)

        self.channel_storage = ChannelStorage(self.database)
        self.settings_storage = SettingsStorage(self.database)
        await self.settings_storage.initialize()

        self.gemini = GeminiClient()
        self.conversation = ConversationManager(self.gemini)

        await self.add_cog(
            ChannelCommands(self, self.channel_storage)
        )
        await self.add_cog(
            SettingsCommands(self, self.settings_storage)
        )

        synced = await self.tree.sync()
        print(f"Slash commands tersinkron: {len(synced)}")

    async def on_ready(self):
        print(f"BRONDONGMU ONLINE: {self.user}")

    async def on_message(self, message):
        if message.author.bot:
            return

        await self.process_commands(message)

        if message.guild:
            mentioned = self.user in message.mentions if self.user else False

            allowed = await self.settings_storage.can_respond(
                message.guild.id,
                message.channel.id,
                mentioned
            )

            if not allowed:
                return

        if not message.guild:
            mentioned = True

        if not self.cooldown.check(
            message.author.id,
            message.channel.id
        )[0]:
            return

        user_message = clean_text(message.content)

        if not is_valid_message(user_message):
            return

        await self.storage.save_user(
            message.author.id,
            message.author.display_name
        )

        async with message.channel.typing():
            reply = await self.conversation.chat(
                message.author.id,
                message.author.display_name,
                user_message
            )

        if reply:
            await message.reply(
                reply[:1900],
                mention_author=False,
                allowed_mentions=discord.AllowedMentions.none()
            )

    @commands.command(name="ping")
    async def ping(self, ctx):
        await ctx.send("BRONDONGMU hadir! 💜")

    async def close(self):
        if self.gemini:
            await self.gemini.close()

        if self.database:
            await self.database.close()

        await super().close()


bot = BrondongmuBot()


def main():
    if not Config.DISCORD_TOKEN:
        raise RuntimeError("DISCORD_TOKEN belum diatur!")

    bot.run(Config.DISCORD_TOKEN)


if __name__ == "__main__":
    main()
