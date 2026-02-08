from conditions.condition import Condition
HOVER_TEXT = """You have fewer actions. Slowed always includes a value. When you regain your actions, reduce the number of actions regained by your slowed value. Because you regain actions at the start of your turn, you don't immediately lose actions if you become slowed during your turn.
"""
class Slowed(Condition):
    def __init__(self):
        super().__init__("Slowed", has_value=True, hover_text=HOVER_TEXT)
