from conditions.condition import Condition

HOVER_TEXT = """You're frightened. You take a status penalty equal to this value to all your checks and DCs. 
Unless specified otherwise, at the end of each of your turns, the value of your frightened condition decreases by 1.
"""
class Frightened(Condition):
    def __init__(self):
        super().__init__("Frightened", has_value=True, hover_text=HOVER_TEXT)

    def on_turn_end(self) -> bool:
        """
        At the end of each turn, decrease the frightened value.
        Returns True if the frightened value is 0 or less, indicating the condition should be removed.
        """
        self.decrease()
        return self.value <= 0