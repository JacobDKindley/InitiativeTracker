from conditions.condition import Condition
from conditions.off_guard import OffGuard
from conditions.immobilized import Immobilized

HOVER_TEXT = """You're tied up and can barely move, or a creature has you pinned. You have the off-guard and immobilized conditions, and you can't use any attack or manipulate actions except to attempt to Escape or Force Open your bonds. Restrained overrides grabbed.
"""
class Restrained(Condition):
    def __init__(self):
        super().__init__("Restrained", hover_text=HOVER_TEXT)

    def on_add_condition(self, combatant) -> None:
        self._add_tied_condition(combatant, OffGuard)
        self._add_tied_condition(combatant, Immobilized)

    def on_remove_condition(self, combatant) -> None:
        self._remove_tied_condition(combatant, OffGuard)
        self._remove_tied_condition(combatant, Immobilized)