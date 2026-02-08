from conditions.condition import Condition

HOVER_TEXT = """You can't see. All terrain is difficult for you.
You can't detect anything using vision.
You automatically critically fail Perception checks that require sight and if vision is your only precise sense, you take a -4 status penalty to Perception checks.
You are immune to visual effects. Blinded overrides dazzled.
"""
class Blinded(Condition):
    def __init__(self):
        super().__init__("Blinded", hover_text=HOVER_TEXT)