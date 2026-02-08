from conditions.condition import Condition
HOVER_TEXT = """You gain 1 additional action at the start of your turn each round. Many effects that make you quickened require you use this extra action only in certain ways. If you become quickened from multiple sources, you can use the extra action you've been granted for any single action allowed by any of the effects that made you quickened. Because quickened has its effect at the start of your turn, you don't immediately gain actions if you become quickened during your turn.
"""
class Quickened(Condition):
    def __init__(self):
        super().__init__("Quickened", hover_text=HOVER_TEXT)
