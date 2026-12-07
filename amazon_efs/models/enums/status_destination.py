from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDestination(str, Enum):
    """Describes the status of the replication configuration. For more information about replication status, see Viewing
    replication details in the Amazon EFS User Guide."""

    ENABLED = "ENABLED"
    ENABLING = "ENABLING"
    DELETING = "DELETING"
    ERROR = "ERROR"
    PAUSED = "PAUSED"
    PAUSING = "PAUSING"

    __str__ = str.__str__


StatusDestinationOrStr: TypeAlias = Annotated[StatusDestination | str, open_enum_validator(StatusDestination)]
