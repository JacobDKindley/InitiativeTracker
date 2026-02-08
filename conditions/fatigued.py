from conditions.condition import Condition

HOVER_TEXT = """You're tired and can't summon much energy. You take a –1 status penalty to AC and saving throws. You can't use exploration activities performed while traveling, such as those on pages 438–439.

You recover from fatigue after a full night's rest.
"""
class Fatigued(Condition):
    def __init__(self):
        super().__init__("Fatigued", hover_text=HOVER_TEXT)
