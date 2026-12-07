from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceIdTypeAccountPreferences201521Request(str, Enum):
    """Specifies the EFS resource ID preference to set for the user's Amazon Web Services account, in the current Amazon
    Web Services Region, either LONG_ID (17 characters), or SHORT_ID (8 characters). Starting in October, 2021, you will
    receive an error when setting the account preference to SHORT_ID. Contact Amazon Web Services support if you receive
    an error and must use short IDs for file system and mount target resources."""

    LONG_ID = "LONG_ID"
    SHORT_ID = "SHORT_ID"

    __str__ = str.__str__


ResourceIdTypeAccountPreferences201521RequestOrStr: TypeAlias = Annotated[
    ResourceIdTypeAccountPreferences201521Request | str,
    open_enum_validator(ResourceIdTypeAccountPreferences201521Request),
]
