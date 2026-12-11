
import re


class Memory:
    def __init__(self):
        self.memories = []

    def add(self, content: str):
        content = content.strip()

        if not content:
            return False

        if content.lower() in [
            item.lower() for item in self.memories
        ]:
            return False

        self.memories.append(content)
        return True

    def remove(self, keyword: str):
        keyword = keyword.lower()
        old_count = len(self.memories)

        self.memories = [
            item for item in self.memories
            if keyword not in item.lower()
        ]

        return old_count - len(self.memories)

    def search(self, keyword: str):
        keyword = keyword.lower()

        return [
            item for item in self.memories
            if keyword in item.lower()
        ]

    def get_all(self):
        return self.memories.copy()

    def clear(self):
        self.memories.clear()

    def build_context(self):
        if not self.memories:
            return "Belum ada ingatan tentang pengguna."

        return "\n".join(
            f"- {item}" for item in self.memories
        )
