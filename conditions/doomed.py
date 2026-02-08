from conditions.condition import Condition

HOVER_TEXT = """Your soul has been gripped by a powerful force that calls you closer to death. Doomed always includes a value. The dying value at which you die is reduced by your doomed value. 
If your maximum dying value is reduced to 0, you instantly die. When you die, you're no longer doomed.

Your doomed value decreases by 1 each time you get a full night's rest.
"""
class Doomed(Condition):
    def __init__(self):
        super().__init__("Doomed", has_value=True, hover_text=HOVER_TEXT)
