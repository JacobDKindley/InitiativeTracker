from conditions.condition import Condition
class Combatant:
    def __init__(self, name: str, initiative: int):
        self.name = name
        self.initiative = initiative
        # Health and defenses
        self.current_hp = 0
        self.max_hp = 0
        self.tmp_hp = 0
        self.ac = 0
        self.conditions = []

    def add_condition(self, condition: Condition):
        self.conditions.append(condition)
        condition.on_add_condition(self)
        self.conditions.sort(key=lambda c: c.name)

    def remove_condition(self, condition: Condition):
        self.conditions.remove(condition)
        condition.on_remove_condition(self)

    def on_turn_end(self):
        for condition in self.conditions[:]:
            if condition.on_turn_end():
                self.remove_condition(condition)