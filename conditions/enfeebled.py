from conditions.condition import Condition

HOVER_TEXT = """When you are enfeebled, you take a status penalty equal to the condition value to Strength-based rolls and DCs, including Strength-based melee attack rolls, Strength-based damage rolls, and Athletics checks.
"""
class Enfeebled(Condition):
    def __init__(self):
        super().__init__("Enfeebled", has_value=True, hover_text=HOVER_TEXT)
