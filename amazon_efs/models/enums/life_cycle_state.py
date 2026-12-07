from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LifeCycleState(str, Enum):
    """Identifies the lifecycle phase of the access point."""

    CREATING = "creating"
    AVAILABLE = "available"
    UPDATING = "updating"
    DELETING = "deleting"
    DELETED = "deleted"
    ERROR = "error"

    __str__ = str.__str__


LifeCycleStateOrStr: TypeAlias = Annotated[LifeCycleState | str, open_enum_validator(LifeCycleState)]
