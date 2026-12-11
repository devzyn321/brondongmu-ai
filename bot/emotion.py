
EMOTION_DEFAULTS = {
    "happiness": 50,
    "sadness": 0,
    "anger": 0,
    "shyness": 20,
    "jealousy": 0,
    "excitement": 30,
    "calmness": 70,
    "affection": 20,
}


class Emotion:
    def __init__(self, values=None):
        self.values = EMOTION_DEFAULTS.copy()

        if values:
            for name, value in values.items():
                if name in self.values:
                    self.values[name] = self._clamp(value)

    @staticmethod
    def _clamp(value):
        return max(0, min(100, int(value)))

    def change(self, emotion, amount):
        if emotion not in self.values:
            return False

        self.values[emotion] = self._clamp(
            self.values[emotion] + amount
        )
        return True

    def get_mood(self):
        mood = max(
            self.values,
            key=self.values.get
        )
        return mood

    def get_all(self):
        return self.values.copy()

    def reset(self):
        self.values = EMOTION_DEFAULTS.copy()
