from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PerformanceMode(str, Enum):
    """The performance mode of the file system."""

    GENERAL_PURPOSE = "generalPurpose"
    MAX_IO = "maxIO"

    __str__ = str.__str__


PerformanceModeOrStr: TypeAlias = Annotated[PerformanceMode | str, open_enum_validator(PerformanceMode)]
