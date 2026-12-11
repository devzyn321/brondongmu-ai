
class ChannelManager:
    MODES = ("exclusive", "mention_only", "all_channels")

    def __init__(self):
        self.servers = {}

    def _get_server(self, guild_id):
        guild_id = str(guild_id)

        if guild_id not in self.servers:
            self.servers[guild_id] = {
                "channels": [],
                "mode": "exclusive"
            }

        return self.servers[guild_id]

    def set_channel(self, guild_id, channel_id):
        server = self._get_server(guild_id)
        server["channels"] = [str(channel_id)]
        return True

    def add_channel(self, guild_id, channel_id):
        server = self._get_server(guild_id)
        channel_id = str(channel_id)

        if channel_id in server["channels"]:
            return False

        server["channels"].append(channel_id)
        return True

    def remove_channel(self, guild_id, channel_id):
        server = self._get_server(guild_id)
        channel_id = str(channel_id)

        if channel_id not in server["channels"]:
            return False

        server["channels"].remove(channel_id)
        return True

    def list_channels(self, guild_id):
        return self._get_server(guild_id)["channels"].copy()

    def clear_channels(self, guild_id):
        self._get_server(guild_id)["channels"] = []

    def set_mode(self, guild_id, mode):
        if mode not in self.MODES:
            return False

        self._get_server(guild_id)["mode"] = mode
        return True

    def get_mode(self, guild_id):
        return self._get_server(guild_id)["mode"]

    def can_respond(self, guild_id, channel_id, mentioned=False):
        server = self._get_server(guild_id)

        mode = server["mode"]
        channels = server["channels"]
        selected = str(channel_id) in channels

        if mode == "exclusive":
            return selected

        if mode == "mention_only":
            return selected or mentioned

        if mode == "all_channels":
            return True

        return False
