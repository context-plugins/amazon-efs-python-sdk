from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TransitionToArchive(str, Enum):
    """The number of days after files were last accessed in primary storage (the Standard storage class) at which to
    move them to Archive storage. Metadata operations such as listing the contents of a directory don't count as file
    access events."""

    AFTER_1_DAY = "AFTER_1_DAY"
    AFTER_7_DAYS = "AFTER_7_DAYS"
    AFTER_14_DAYS = "AFTER_14_DAYS"
    AFTER_30_DAYS = "AFTER_30_DAYS"
    AFTER_60_DAYS = "AFTER_60_DAYS"
    AFTER_90_DAYS = "AFTER_90_DAYS"
    AFTER_180_DAYS = "AFTER_180_DAYS"
    AFTER_270_DAYS = "AFTER_270_DAYS"
    AFTER_365_DAYS = "AFTER_365_DAYS"

    __str__ = str.__str__


TransitionToArchiveOrStr: TypeAlias = Annotated[TransitionToArchive | str, open_enum_validator(TransitionToArchive)]
