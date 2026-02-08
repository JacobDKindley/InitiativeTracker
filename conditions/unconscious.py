from conditions.condition import Condition
from conditions.blinded import Blinded
from conditions.off_guard import OffGuard
from conditions.prone import Prone

HOVER_TEXT = """You can't act. You take a –4 status penalty to AC, Perception, and Reflex saves, and you have the blinded and off-guard conditions. When you gain this condition, you fall prone and drop items you're holding unless the effect states otherwise or the GM determines you're positioned so you wouldn't.

Lookup condition for more details.
"""
class Unconscious(Condition):
    def __init__(self):
        super().__init__("Unconscious", hover_text=HOVER_TEXT)

    def on_add_condition(self, combatant) -> None:
        combatant.add_condition(Prone())
        self._add_tied_condition(combatant, Blinded)
        self._add_tied_condition(combatant, OffGuard)

    def on_remove_condition(self, combatant) -> None:
        self._remove_tied_condition(combatant, Blinded)
        self._remove_tied_condition(combatant, OffGuard)