from .blinded import Blinded
from .clumsy import Clumsy
from .confused import Confused
from .controlled import Controlled
from .dazzled import Dazzled
from .deafened import Deafened
from .doomed import Doomed
from .drained import Drained
from .dying import Dying
from .encumbered import Encumbered
from .enfeebled import Enfeebled
from .fascinated import Fascinated
from .fatigued import Fatigued
from .fleeing import Fleeing
from .frightened import Frightened
from .grabbed import Grabbed
from .hidden import Hidden
from .immobilized import Immobilized
from .invisible import Invisible
from .off_guard import OffGuard
from .paralyzed import Paralyzed
from .prone import Prone
from .quickened import Quickened
from .restrained import Restrained
from .sickened import Sickened
from .slowed import Slowed
from .stunned import Stunned
from .stupefied import Stupefied
from .unconscious import Unconscious
from .undetected import Undetected
from .wounded import Wounded

conditions_registry = {
    "Blinded": Blinded,
    "Clumsy": Clumsy,
    "Confused": Confused,
    "Controlled": Controlled,
    "Dazzled": Dazzled,
    "Deafened": Deafened,
    "Doomed": Doomed,
    "Drained": Drained,
    "Dying": Dying,
    "Encumbered": Encumbered,
    "Enfeebled": Enfeebled,
    "Fascinated": Fascinated,
    "Fatigued": Fatigued,
    "Fleeing": Fleeing,
    "Frightened": Frightened,
    "Grabbed": Grabbed,
    "Hidden": Hidden,
    "Immobilized": Immobilized,
    "Invisible": Invisible,
    "Off-Guard": OffGuard,
    "Paralyzed": Paralyzed,
    "Prone": Prone,
    "Quickened": Quickened,
    "Restrained": Restrained,
    "Sickened": Sickened,
    "Slowed": Slowed,
    "Stunned": Stunned,
    "Stupefied": Stupefied,
    "Unconscious": Unconscious,
    "Undetected": Undetected,
    "Wounded": Wounded
}