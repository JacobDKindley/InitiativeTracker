import requests
from conditions.condition import Condition

class Combatant:
    def __init__(self, name: str, initiative: int, player_name: str, ac: int = 0, max_hp: int = 0, player_color: int = 0x888888, led_range: list = [220, 250]):
        self.name = name
        self.initiative = initiative
        self.player_name = player_name
        # Health and defenses
        self.current_hp = 0
        self.max_hp = max_hp
        self.tmp_hp = 0
        self.ac = ac
        self.conditions = []
        # integration to table lights, default to GM color/position
        self.color = player_color
        self.led_range = led_range
        self.add_to_light_controller()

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

    def add_to_light_controller(self):
        # Update the light controller with the combatant's color and LED range
        # It does this by calling 10.0.0.69/add-player?name=Jake&color=123456&&ledStart=150&ledEnd=200
        payload = {
            'name': self.player_name,
            'color': f"{self.color:06x}",
            'ledStart': self.led_range[0],
            'ledEnd': self.led_range[1]
        }
        url = f"http://10.0.0.69/add-player"
        try:
            response = requests.get(url, timeout=2, params=payload)
            response.raise_for_status()
        except requests.RequestException as e:
            print(f"Error updating light controller for {self.player_name}: {e}")