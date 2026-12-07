from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Resource(str, Enum):
    FILE_SYSTEM = "FILE_SYSTEM"
    MOUNT_TARGET = "MOUNT_TARGET"

    __str__ = str.__str__


ResourceOrStr: TypeAlias = Annotated[Resource | str, open_enum_validator(Resource)]
