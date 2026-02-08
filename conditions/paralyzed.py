from conditions.condition import Condition
from conditions.off_guard import OffGuard

HOVER_TEXT = """You're frozen in place. You have the off-guard condition and can't act except to Recall Knowledge and use actions that require only your mind (as determined by the GM). Your senses still function, but only in the areas you can perceive without moving, so you can't Seek.
"""
class Paralyzed(Condition):
    def __init__(self):
        super().__init__("Paralyzed", hover_text=HOVER_TEXT)

    def on_add_condition(self, combatant) -> None:
        self._add_tied_condition(combatant, OffGuard)

    def on_remove_condition(self, combatant) -> None:
        self._remove_tied_condition(combatant, OffGuard)
