from flask import Flask, render_template, request, redirect, url_for
from combatant import Combatant
from random import randint
from conditions import conditions_registry
import json
import os

from light_controller_adapter import LightController

app = Flask(__name__)
combatants = []
current_turn = 0
current_round = 1
enemy_names = ["Red", "Orange", "Yellow", "Green", "Blue", "Purple", "Black", "White", "Gray"]

light_controller = LightController()

@app.route('/player_view')
def player_view():
    return render_template('player_view.html.jinja2', 
                         combatants=combatants, 
                         current_turn=current_turn, 
                         current_round=current_round,
                         conditions_registry=conditions_registry)


@app.route('/')
def main():
    return render_template('main.html.jinja2', 
                         combatants=combatants, 
                         current_turn=current_turn, 
                         current_round=current_round,
                         conditions_registry=conditions_registry)


@app.route('/partial-main')
def partial_main():
    return render_template('_main_fragment.html.jinja2', 
                         combatants=combatants, 
                         current_turn=current_turn, 
                         current_round=current_round,
                         conditions_registry=conditions_registry)

@app.route('/new-combatant', methods=['GET', 'POST'])
def new_combatant():
    if request.method == 'POST':
        name = request.form['name']
        initiative = int(request.form['initiative'])
        ac = int(request.form.get('ac', 0))
        max_hp = int(request.form.get('max_hp', 0))
        player_name = request.form.get('player_name')
        add_combatant(name, initiative, player_name=player_name, ac=ac, max_hp=max_hp, sort=True)

        return redirect(url_for('main'))
    return render_template('new-combatant.html')

@app.route('/modify-condition/<int:combatant_index>/<condition_name>/<action>', methods=['POST'])
def modify_condition(combatant_index, condition_name, action):
    if 0 <= combatant_index < len(combatants):
        combatant = combatants[combatant_index]
        condition_class = conditions_registry.get(condition_name)
        
        if condition_class:
            # Find existing condition or create new one
            existing_condition = next((c for c in combatant.conditions if isinstance(c, condition_class)), None)
            
            if action == 'increase':
                if existing_condition:
                    existing_condition.increase()
                else:
                    new_condition = condition_class()
                    combatant.add_condition(new_condition)
            elif action == 'decrease' and existing_condition:
                existing_condition.decrease()
                # Remove condition if value is 0 or less
                if existing_condition.value <= 0:
                    combatant.remove_condition(existing_condition)
                    
    return redirect(url_for('main'))

@app.route('/next-turn', methods=['POST'])
def next_turn():
    global current_turn, current_round
    if combatants:
        # Process end of turn effects for current combatant
        if combatants[current_turn].conditions:
            combatants[current_turn].on_turn_end()
        
        current_turn = (current_turn + 1) % len(combatants)
        # If we've wrapped around to the start, increment the round
        if current_turn == 0:
            current_round += 1

    light_controller.next()
    return redirect(url_for('main'))

@app.route('/remove/<int:combatant_turn>', methods=['POST'])
def remove_combatant(combatant_turn):
    global current_turn
    if 0 <= combatant_turn < len(combatants):
        combatants.pop(combatant_turn)
        # Adjust current_turn if needed
        if combatant_turn < current_turn and current_turn > 0:
            current_turn -= 1
    light_controller.set_turn_order(combatants)
    return redirect(url_for('main'))

@app.route('/clear-all', methods=['POST'])
def clear_all():
    global current_turn, combatants, current_round
    combatants.clear()
    current_turn = 0
    current_round = 1
    light_controller.clear_turn_order()
    return redirect(url_for('main'))

@app.route('/jump-to/<int:index>', methods=['POST'])
def jump_to(index):
    global current_turn
    if 0 <= index < len(combatants):
        current_turn = index
        light_controller.set_turn(index)
    return redirect(url_for('main'))

@app.route('/update-initiative/<int:combatant_index>/<int:new_initiative>', methods=['POST'])
def update_initiative(combatant_index, new_initiative):
    if 0 <= combatant_index < len(combatants):
        combatants[combatant_index].initiative = new_initiative
        sort_combatants() 
    return redirect(url_for('main'))


@app.route('/update-name/<int:combatant_index>', methods=['POST'])
def update_name(combatant_index):
    if 0 <= combatant_index < len(combatants):
        data = request.get_json(silent=True) or {}
        new_name = data.get('name')
        if new_name is not None:
            combatants[combatant_index].name = new_name
    return ('', 204)


@app.route('/update-ac/<int:combatant_index>/<int:new_ac>', methods=['POST'])
def update_ac(combatant_index, new_ac):
    if 0 <= combatant_index < len(combatants):
        combatants[combatant_index].ac = new_ac
    return ('', 204)


@app.route('/update-health/<int:combatant_index>', methods=['POST'])
def update_health(combatant_index):
    if not (0 <= combatant_index < len(combatants)):
        return ('', 404)
    data = request.get_json(silent=True) or {}
    raw = str(data.get('input', '')).strip()
    if raw == '':
        return ('', 204)
    s = raw.lower().replace(' ', '')
    c = combatants[combatant_index]
    try:
        if s.startswith('m'):
            # set max hp
            val = int(s[1:]) if s[1:] else 0
            c.max_hp = max(0, val)
        elif s.startswith('t'):
            val = int(s[1:]) if s[1:] else 0
            c.tmp_hp = max(0, val)
        elif s.startswith('+'):
            val = int(s[1:]) if s[1:] else 0
            c.current_hp = min(c.current_hp + max(0, val), c.max_hp)
        else:
            # treat as damage number
            val = int(s)
            damage = max(0, val)
            if c.tmp_hp >= damage:
                c.tmp_hp -= damage
            else:
                damage -= c.tmp_hp
                c.tmp_hp = 0
                c.current_hp = max(0, c.current_hp - damage)
    except ValueError:
        # invalid input - ignore
        pass
    return ('', 204)

@app.route('/new-combatants', methods=['GET', 'POST'])
def new_combatants():
    if request.method == 'POST':
        global current_turn
        count = int(request.form['count'])
        initiative_modifier = int(request.form['initiative_modifier'])
        ac = int(request.form.get('ac', 0))
        max_hp = int(request.form.get('max_hp', 0))
        
        for _ in range(count):
            name = first_available_name(enemy_names)
            random_initiative = randint(1, 20) + initiative_modifier
            add_combatant(name, random_initiative, player_name="Jake", ac=ac, max_hp=max_hp)

        sort_combatants()
        return redirect(url_for('main'))
    return render_template('new-combatants.html')


def add_combatant(name: str, initiative: int, player_name: str, ac: int = 0, max_hp: int = 0, led_range: list = [220, 250], color: int = 0x888888, sort=False) -> Combatant:
    global current_turn
    new_combatant = Combatant(name, initiative, player_name=player_name, ac=ac, max_hp=max_hp, led_range=led_range, player_color=color)
    if len(combatants) > 0 and combatants[current_turn].initiative < initiative:
        current_turn += 1
    combatants.append(new_combatant)
    light_controller.add_player(new_combatant)
    if sort:
        sort_combatants()
    return new_combatant

def sort_combatants():
    global current_turn
    if combatants:
        current_combatant = combatants[current_turn]
        combatants.sort(key=lambda x: x.initiative, reverse=True)
        # Update current_turn to point to the same combatant after sorting
        current_turn = combatants.index(current_combatant)
        # Update the light controller with the new turn order
        light_controller.set_turn_order(combatants)

@app.route('/add-party', methods=['GET', 'POST'])
def add_party():
    # Load the predefined party JSON and add each member with initiative 0
    path = os.path.join(app.root_path, 'statblocks', 'PCs', 'VanishingsInVice.json')
    try:
        with open(path, 'r', encoding='utf-8') as f:
            party = json.load(f)
    except Exception:
        return redirect(url_for('main'))

    for name, info in party.items():
        if not isinstance(info, dict):
            continue  # Skip if info is not a dictionary
        hp = info.get('HP', 0)
        ac = info.get('AC', 0)
        led_range = info.get('led_range', [220, 250])
        player_name = info.get('player_name', name)
        color = info.get('color', 0x888888)
        add_combatant(name, 0, player_name, ac=ac, max_hp=hp, led_range=led_range, color=color, sort=False)
    sort_combatants()
    return redirect(url_for('main'))

@app.route('/sync-light-controller', methods=['POST'])
def sync_light_controller():
    light_controller.clear_turn_order()
    for combatant in combatants:
        light_controller.add_player(combatant)

    
    light_controller.set_turn_order(combatants)
    return redirect(url_for('main'))

def first_available_name(name_list):
    existing_names = {c.name for c in combatants}
    for name in name_list:
        if name not in existing_names:
            return name
        
    base_name = "RENAME ME"
    i = 1
    while f"{base_name}{i}" in existing_names:
        i += 1
    return f"{base_name}{i}"

if __name__ == '__main__':
    app.run(debug=True)