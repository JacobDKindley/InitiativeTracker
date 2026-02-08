from conditions.condition import Condition

HOVER_TEXT = """Your eyes are overstimulated or your vision is swimming. If vision is your only precise sense, all creatures and objects are concealed from you.
"""
class Dazzled(Condition):
    def __init__(self):
        super().__init__("Dazzled", hover_text=HOVER_TEXT)

