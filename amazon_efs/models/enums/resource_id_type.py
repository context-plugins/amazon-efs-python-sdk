from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceIdType(str, Enum):
    """Identifies the EFS resource ID preference, either LONG_ID (17 characters) or SHORT_ID (8 characters)."""

    LONG_ID = "LONG_ID"
    SHORT_ID = "SHORT_ID"

    __str__ = str.__str__


ResourceIdTypeOrStr: TypeAlias = Annotated[ResourceIdType | str, open_enum_validator(ResourceIdType)]
