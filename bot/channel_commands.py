
import discord
from discord import app_commands
from discord.ext import commands

from .security import is_admin


class ChannelCommands(commands.Cog):
    def __init__(self, bot, channel_storage):
        self.bot = bot
        self.channel_storage = channel_storage

    async def admin_check(self, interaction):
        if not interaction.guild:
            return False

        if not is_admin(interaction.user):
            await interaction.response.send_message(
                "Khusus admin server ya! 💜",
                ephemeral=True
            )
            return False

        return True

    @app_commands.command(
        name="addchannel",
        description="Izinkan BRONDONGMU ngobrol di channel."
    )
    async def addchannel(
        self,
        interaction: discord.Interaction,
        channel: discord.TextChannel
    ):
        if not await self.admin_check(interaction):
            return

        await self.channel_storage.add_channel(
            interaction.guild_id, channel.id
        )

        await interaction.response.send_message(
            f"Berhasil! BRONDONGMU diizinkan ngobrol di {channel.mention} 💜",
            ephemeral=True
        )

    @app_commands.command(
        name="removechannel",
        description="Hapus izin channel BRONDONGMU."
    )
    async def removechannel(
        self,
        interaction: discord.Interaction,
        channel: discord.TextChannel
    ):
        if not await self.admin_check(interaction):
            return

        await self.channel_storage.remove_channel(
            interaction.guild_id, channel.id
        )

        await interaction.response.send_message(
            f"Izin {channel.mention} sudah dihapus.",
            ephemeral=True
        )

    @app_commands.command(
        name="listchannels",
        description="Lihat daftar channel yang diizinkan."
    )
    async def listchannels(self, interaction: discord.Interaction):
        if not await self.admin_check(interaction):
            return

        channel_ids = await self.channel_storage.get_channels(
            interaction.guild_id
        )

        if not channel_ids:
            result = "Belum ada channel yang diatur."
        else:
            result = "\n".join(
                f"• <#{channel_id}>" for channel_id in channel_ids
            )

        await interaction.response.send_message(
            f"**Channel BRONDONGMU**\n{result}",
            ephemeral=True
        )

    @app_commands.command(
        name="clearchannels",
        description="Hapus semua izin channel BRONDONGMU."
    )
    async def clearchannels(self, interaction: discord.Interaction):
        if not await self.admin_check(interaction):
            return

        await self.channel_storage.clear_channels(
            interaction.guild_id
        )

        await interaction.response.send_message(
            "Semua pengaturan channel sudah dihapus.",
            ephemeral=True
        )


async def setup(bot, channel_storage):
    await bot.add_cog(ChannelCommands(bot, channel_storage))
