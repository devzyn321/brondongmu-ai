
import time


class CooldownManager:
    def __init__(self, cooldown_seconds=3):
        self.cooldown_seconds = cooldown_seconds
        self.last_messages = {}

    def check(self, user_id, channel_id):
        key = (str(user_id), str(channel_id))
        now = time.monotonic()

        last_time = self.last_messages.get(key)

        if last_time is not None:
            elapsed = now - last_time
            remaining = self.cooldown_seconds - elapsed

            if remaining > 0:
                return False, round(remaining, 1)

        self.last_messages[key] = now
        return True, 0

    def reset(self, user_id, channel_id):
        key = (str(user_id), str(channel_id))
        self.last_messages.pop(key, None)

    def clear(self):
        self.last_messages.clear()
