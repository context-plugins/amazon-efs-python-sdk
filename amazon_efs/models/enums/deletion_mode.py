from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeletionMode(str, Enum):
    ALL_CONFIGURATIONS = "ALL_CONFIGURATIONS"
    LOCAL_CONFIGURATION_ONLY = "LOCAL_CONFIGURATION_ONLY"

    __str__ = str.__str__


DeletionModeOrStr: TypeAlias = Annotated[DeletionMode | str, open_enum_validator(DeletionMode)]
