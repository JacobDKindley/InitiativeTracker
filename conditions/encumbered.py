from conditions.condition import Condition
from conditions.clumsy import Clumsy
HOVER_TEXT = """You are carrying more weight than you can manage. While you're encumbered, you're clumsy 1 and take a 10-foot penalty to all your Speeds. As with all penalties to your Speed, this can't reduce your Speed below 5 feet.
"""
class Encumbered(Condition):
    def __init__(self):
        super().__init__("Encumbered", hover_text=HOVER_TEXT)

    def on_add_condition(self, combatant) -> None:
        self._add_tied_condition(combatant, Clumsy)

    def on_remove_condition(self, combatant) -> None:
        self._remove_tied_condition(combatant, Clumsy)