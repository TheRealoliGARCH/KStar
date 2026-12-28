"""KStar research package."""
from .institutions import FIVE_INSTITUTION_ARCHITECTURE, InstitutionalArchitecture
from .wonder import Wonder, WonderRegistry, WonderRelation

__all__ = [
    "FIVE_INSTITUTION_ARCHITECTURE",
    "InstitutionalArchitecture",
    "Wonder",
    "WonderRegistry",
    "WonderRelation",
]
