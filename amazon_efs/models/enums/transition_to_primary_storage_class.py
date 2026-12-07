from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TransitionToPrimaryStorageClass(str, Enum):
    """Whether to move files back to primary (Standard) storage after they are accessed in IA or Archive storage.
    Metadata operations such as listing the contents of a directory don't count as file access events."""

    AFTER_1_ACCESS = "AFTER_1_ACCESS"

    __str__ = str.__str__


TransitionToPrimaryStorageClassOrStr: TypeAlias = Annotated[
    TransitionToPrimaryStorageClass | str, open_enum_validator(TransitionToPrimaryStorageClass)
]
