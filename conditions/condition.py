class Condition:
    def __init__(self, name: str, value: int = 1, has_value: bool = False, hover_text: str = ""):
        self.name = name
        self.value = value
        self.has_value = has_value
        self.hover_text = hover_text
        self.tied_to = []

    def increase(self):
        if len(self.tied_to) > 0:
            return self.value
        
        if self.has_value:
            self.value += 1
        else:
            self.has_value = True
        return self.value

    def decrease(self):
        if len(self.tied_to) > 0:
            return self.value
        self.value -= 1
        return self.value

    def on_turn_end(self) -> bool:
        """Called at the end of a combatant's turn. Returns True if the condition should be removed."""
        return False
    
    def __str__(self):
        display_name = self.name
        if self.has_value:
            display_name = f"{self.name} ({self.value})"
        if len(self.tied_to) > 0:
            display_name += " [Tied to: " + ", ".join([condition.name for condition in self.tied_to]) + "]"
        return display_name

    def on_add_condition(self, combatant) -> None:
        """Called when the condition is added to a combatant."""
        pass

    def on_remove_condition(self, combatant) -> None:
        """Called when the condition is removed from a combatant."""
        pass

    def _add_tied_condition(self, combatant, condition_class) -> None:
        """Adds self as a tied condition to the specified condition. Will create the condition if it doesn't exist."""
        condition = next((c for c in combatant.conditions if isinstance(c, condition_class)), None)
        if not condition:
            condition = condition_class()
            combatant.add_condition(condition)
        condition.tied_to.append(self)

    def _remove_tied_condition(self, combatant, condition_class) -> None:
        """Removes self from the tied conditions of the specified condition. Will remove the condition if no tied conditions remain."""
        for condition in combatant.conditions[:]:
            if isinstance(condition, condition_class) and self in condition.tied_to:
                condition.tied_to.remove(self)
                if len(condition.tied_to) == 0:
                    combatant.remove_condition(condition)