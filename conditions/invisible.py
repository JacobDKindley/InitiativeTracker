from conditions.condition import Condition
from conditions.hidden import Hidden 

HOVER_TEXT = """You can't be seen. You're undetected to everyone. Creatures can Seek to detect you; if a creature succeeds at its Perception check against your Stealth DC, you become hidden to that creature until you Sneak to become undetected again. If you become invisible while someone can already see you, you start out hidden to them (instead of undetected) until you successfully Sneak. You can't become observed while invisible except via special abilities or magic.
"""
class Invisible(Condition):
    def __init__(self):
        super().__init__("Invisible", hover_text=HOVER_TEXT)

    def on_add_condition(self, combatant) -> None:
        self._add_tied_condition(combatant, Hidden)
    
    def on_remove_condition(self, combatant) -> None:
        self._remove_tied_condition(combatant, Hidden)