
import discord
from discord import app_commands
from discord.ext import commands

from .security import is_admin


class SettingsCommands(commands.Cog):
    def __init__(self, bot, settings_storage):
        self.bot = bot
        self.settings_storage = settings_storage

    @app_commands.command(
        name="channelmode",
        description="Atur cara BRONDONGMU merespons pesan."
    )
    @app_commands.choices(mode=[
        app_commands.Choice(
            name="Exclusive - Channel pilihan",
            value="exclusive"
        ),
        app_commands.Choice(
            name="Mention Only - Harus mention bot",
            value="mention_only"
        ),
        app_commands.Choice(
            name="All Channels - Semua channel",
            value="all_channels"
        )
    ])
    async def channelmode(
        self,
        interaction: discord.Interaction,
        mode: app_commands.Choice[str]
    ):
        if not interaction.guild:
            await interaction.response.send_message(
                "Command ini hanya bisa digunakan di server.",
                ephemeral=True
            )
            return

        if not is_admin(interaction.user):
            await interaction.response.send_message(
                "Khusus admin server ya! 💜",
                ephemeral=True
            )
            return

        await self.settings_storage.set_mode(
            interaction.guild_id,
            mode.value
        )

        descriptions = {
            "exclusive": "Hanya channel yang dipilih.",
            "mention_only": "Hanya ketika bot di-mention.",
            "all_channels": "Semua channel server."
        }

        await interaction.response.send_message(
            f"Mode BRONDONGMU berhasil diubah!\n"
            f"**Mode:** {mode.name}\n"
            f"**Keterangan:** {descriptions[mode.value]}",
            ephemeral=True
        )


async def setup(bot, settings_storage):
    await bot.add_cog(SettingsCommands(bot, settings_storage))
