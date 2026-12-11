
import re


def clean_text(text, max_length=4000):
    if not isinstance(text, str):
        return ""

    text = re.sub(r"<@!?\d+>", "", text)
    text = re.sub(r"<@&\d+>", "", text)
    text = re.sub(r"<#\d+>", "", text)

    text = text.replace("\x00", "")
    text = re.sub(r"\s+", " ", text)

    return text.strip()[:max_length]


def safe_username(username):
    username = str(username or "User")
    username = re.sub(r"[^a-zA-Z0-9_. -]", "", username)

    return username[:50] or "User"


def is_valid_message(text):
    if not isinstance(text, str):
        return False

    return bool(text.strip()) and len(text) <= 4000


def is_admin(member):
    permissions = getattr(member, "guild_permissions", None)

    if permissions is None:
        return False

    return permissions.administrator or permissions.manage_guild
