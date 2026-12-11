
RELATIONSHIP_LEVELS = [
    (0, "Stranger"),
    (20, "Acquaintance"),
    (50, "Friend"),
    (100, "Close Friend"),
    (180, "Special Someone"),
    (300, "Lover"),
]


class Relationship:
    def __init__(self, points=0):
        self.points = max(0, int(points))

    def add_points(self, amount=1):
        self.points = max(0, self.points + int(amount))

    def get_level(self):
        current = RELATIONSHIP_LEVELS[0][1]

        for required, name in RELATIONSHIP_LEVELS:
            if self.points >= required:
                current = name
            else:
                break

        return current

    def get_next_level(self):
        for required, name in RELATIONSHIP_LEVELS:
            if self.points < required:
                return {
                    "name": name,
                    "required_points": required,
                    "remaining": required - self.points
                }

        return None

    def get_profile(self):
        return {
            "points": self.points,
            "level": self.get_level(),
            "next_level": self.get_next_level()
        }
