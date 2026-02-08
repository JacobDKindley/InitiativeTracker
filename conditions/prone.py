from conditions.condition import Condition
from conditions.off_guard import OffGuard

HOVER_TEXT = """You're lying on the ground. You are off-guard and take a –2 circumstance penalty to attack rolls. The only move actions you can use while you're prone are Crawl and Stand. Standing up ends the prone condition. You can Take Cover while prone to hunker down and gain greater cover against ranged attacks, even if you don't have an object to get behind, which grants you a +4 circumstance bonus to AC against ranged attacks (but you remain off-guard).

If you would be knocked prone while you're Climbing or Flying, you fall. You can't be knocked prone when Swimming.
"""
class Prone(Condition):
    def __init__(self):
        super().__init__("Prone", hover_text=HOVER_TEXT)

    def on_add_condition(self, combatant) -> None:
        self._add_tied_condition(combatant, OffGuard)

    def on_remove_condition(self, combatant) -> None:
        self._remove_tied_condition(combatant, OffGuard)