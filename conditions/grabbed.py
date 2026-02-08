from conditions.condition import Condition
from conditions.off_guard import OffGuard
from conditions.immobilized import Immobilized

HOVER_TEXT = """You're held in place by another creature, giving you the off-guard and immobilized conditions. 
If you attempt a manipulate action while grabbed, you must succeed at a DC 5 flat check or it is lost; roll the check after spending the action, but before any effects are applied.
"""
class Grabbed(Condition):
    def __init__(self):
        super().__init__("Grabbed", hover_text=HOVER_TEXT)

    def on_add_condition(self, combatant) -> None:
        self._add_tied_condition(combatant, OffGuard)
        self._add_tied_condition(combatant, Immobilized)
    
    def on_remove_condition(self, combatant) -> None:
        self._remove_tied_condition(combatant, OffGuard)
        self._remove_tied_condition(combatant, Immobilized)