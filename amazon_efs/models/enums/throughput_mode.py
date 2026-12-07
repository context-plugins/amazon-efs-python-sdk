from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ThroughputMode(str, Enum):
    """Displays the file system's throughput mode. For more information, see Throughput modes in the Amazon EFS User
    Guide."""

    BURSTING = "bursting"
    PROVISIONED = "provisioned"
    ELASTIC = "elastic"

    __str__ = str.__str__


ThroughputModeOrStr: TypeAlias = Annotated[ThroughputMode | str, open_enum_validator(ThroughputMode)]
