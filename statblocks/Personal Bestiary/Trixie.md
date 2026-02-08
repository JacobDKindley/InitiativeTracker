```statblock
columns: 2
forcecolumns: true
layout: Basic Pathfinder 2e Layout
source: "Pathfinder Bestiary 2"
name: "Trixie"
level: "Creature 3"

alignment: ""
size: "Large"
trait_01: [[beast]]
trail_02: [[undead]]
modifier: 11
perception:
  - name: "Perception"
    desc: "+11; Darkvision"
languages: "Common"
skills:
  - name: "Skills"
    desc: "Acrobatics: +9, Athletics +10, Intimidation: +9, Stealth: +11"
abilityMods: [4, 3, 2, 0, 5, 3]
speed: 25 feet,  fly 50 feet
sourcebook: "_Pathfinder Bestiary 2_"
ac: 21
armorclass:
  - name: AC
    desc: "19; __Fort__ +11, __Ref__ +9, __Will__ +6"
hp: 45
health:
  - name: ""
  - name: HP
    desc: "45"
abilities_top:
  - name: ""

abilities_mid:
  - name: ""
  - name: "Yank"
    desc: "`pf2:r` (manipulate) **Trigger** An enemy targets the patchwork with an attack\n* * *\n\n**Effect** The patchwork tries to pull a creature it has [[Conditions/Grabbed|Grabbed]] or [[Conditions/Restrained|Restrained]] into the path of the attack. The patchwork attempts an Athletics check, including its bonus to [[Actions/Grapple|Grapple]]. If it succeeds against the grabbed or restrained creature's Fortitude DC, the patchwork redirects the attack to that creature, and the attacker compares its attack roll result against the new target's AC. The choker must move the creature into a space adjacent to itself. The creature must also be moved within the attacker's reach against a melee attack or into a space between itself and the attacker against a ranged attack. The choker can't use this ability to make the attacker target itself, even if it's grabbing or restraining the attacker."

attacks:
  - name: ""

  - name: "**Melee** `pf2:1` Jaw"
    desc: "+12 (deadly d8)\n__Damage__  1d12 + 5 piercing"

  - name: "**Melee** `pf2:1` Claws"
    desc: "+12 (agile)\n__Damage__  1d8 + 5 slashing"
    
  - name: "**Melee** `pf2:1` Tentacle"
    desc: "+12 (agile, reach 10ft)\n__Damage__  1d6 + 5 bludgeoning + Strangling Tentacles"
    
  - name: "Strangling Tentacles"
    desc: "  Any creature hit by a patchwork's tentacle Strike is automatically [[Conditions/Grabbed|Grabbed]], and the patchwork begins to strangle the target. The creature is suffocating and can't speak as long as it's strangled. This prevents it from casting spells with a verbal component or activating items with a command component."
    

  - name: "Heart Ripper"
    desc: "`pf2:1` (attack,emotion,fear,visual) The patchwork rips out the heart of an adjacent corpse with their jaws. The creature must have died in the last minute. As the patchwork rips the heart free and swallows it whole, they regain 2d6 healing HP, and any non-patchwork that witnesses this event must succeed at a DC 19 Will check save or become [[Conditions/Frightened|Frightened 1]] (or [[Conditions/Frightened|Frightened 2]] on a critical failure)."

  - name: "[[Bestiary Ability Glossary/Swallow Whole|Swallow Whole]]"
    desc: "`pf2:1` (attack) Medium, 1d6+4 bludgeoning, Rupture 10, DC 20 to escape\n* * *\n\nThe monster attempts to swallow a creature of the listed size or smaller that it has grabbed or restrained in its jaws or mouth. If a swallowed creature is of the maximum size listed, the monster can't use Swallow Whole again. If the creature is smaller than the maximum, the monster can usually swallow more creatures; the GM determines the maximum. The monster attempts an Athletics check check opposed by the grabbed creature's Reflex DC. If it succeeds, it swallows the creature. The monster's mouth or jaws no longer grab a creature it has swallowed, so the monster is free to use them to Strike or Grab once again. The monster can't attack creatures it has swallowed.\n\nA swallowed creature is [[Conditions/Grabbed|Grabbed]], is [[Conditions/Slowed|Slowed 1]], and has to hold its breath or start suffocating. The swallowed creature takes the listed amount of damage when first swallowed and at the end of each of its turns while it's swallowed. If the victim [[Actions/Escape|Escapes]] this ability's grabbed condition, it exits through the monster's mouth. This frees any other creature grabbed in the monster's mouth or jaws. A swallowed creature can attack the monster that has swallowed it, but only with unarmed attacks or with weapons of light Bulk or less. The swallowing creature is [[Conditions/Off-Guard|Off-Guard]] against the attack. If the monster takes piercing or slashing damage equaling or exceeding the listed Rupture value from a single attack or spell, the swallowed creature cuts itself free. A creature that gets free by either Escaping or cutting itself free can immediately breathe and exits the swallowing monster's space.\n\nIf the monster dies, a swallowed creature can be freed by creatures adjacent to the corpse if they spend a combined total of 3 actions cutting the monster open with a weapon or unarmed attack that deals piercing or slashing damage."
    
```
