import requests

from combatant import Combatant

class LightController:
    def __init__(self):
        self.endpoint = "http://10.0.0.69" 

    def is_available(self):
        try:
            response = requests.get(f"{self.endpoint}", timeout=2)
            response.raise_for_status()
            return True
        except requests.RequestException:
            return False
    def clear_turn_order(self):
        url = f"{self.endpoint}/clear-turn-order"
        try:
            response = requests.get(url, timeout=2)
            response.raise_for_status()
        except requests.RequestException as e:
            print(f"Error clearing light controller turn order: {e}")

    def set_turn_order(self, combatants: list):
        if not combatants or len(combatants) == 0:
            self.clear_turn_order()
            return
        
        url = f"{self.endpoint}/set-turn-order"
        payload = {}
        for i, combatant in enumerate(combatants):
            payload[f"position{i}"] = combatant.player_name
        try:
            response = requests.get(url, timeout=2, params=payload)
            response.raise_for_status()
        except requests.RequestException as e:
            print(f"Error updating light controller turn order: {e}")
        
    def next(self):
        url = f"{self.endpoint}/next"
        try:
            response = requests.get(url, timeout=2)
            response.raise_for_status()
        except requests.RequestException as e:
            print(f"Error advancing light controller to next turn: {e}")

    def set_turn(self, turn_number: int):
        url = f"{self.endpoint}/set-turn"
        payload = {'turn': turn_number}
        try:
            response = requests.get(url, timeout=2, params=payload)
            response.raise_for_status()
        except requests.RequestException as e:
            print(f"Error setting light controller to turn {turn_number}: {e}")
    
    def add_player(self, combatant: Combatant):
        url = f"{self.endpoint}/add-player"
        payload = {
            'name': combatant.player_name,
            'color': combatant.color,
            'ledStart': combatant.led_range[0],
            'ledEnd': combatant.led_range[1]
        }
        try:
            response = requests.get(url, timeout=2, params=payload)
            response.raise_for_status()
        except requests.RequestException as e:
            print(f"Error adding player {combatant.player_name} to light controller: {e}")