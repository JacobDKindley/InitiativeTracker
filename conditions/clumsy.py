from conditions.condition import Condition

HOVER_TEXT = """You take a status penalty equal to the condition value to Dexterity-based rolls and DCs, including AC, Reflex saves, ranged attack rolls, and skill checks using Acrobatics, Stealth, and Thievery.
"""
class Clumsy(Condition):
    def __init__(self):
        super().__init__("Clumsy", has_value=True, hover_text=HOVER_TEXT)
