from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.transition_to_archive import TransitionToArchiveOrStr
from .enums.transition_to_ia import TransitionToIaOrStr
from .enums.transition_to_primary_storage_class import TransitionToPrimaryStorageClassOrStr


class LifecyclePolicy(SdkBaseModel):
    transition_to_ia: Optional[TransitionToIaOrStr] = Field(default=UNSET, alias="TransitionToIA")
    """The number of days after files were last accessed in primary storage (the Standard storage class) at which to
    move them to Infrequent Access (IA) storage. Metadata operations such as listing the contents of a directory don't
    count as file access events."""

    transition_to_primary_storage_class: Optional[TransitionToPrimaryStorageClassOrStr] = Field(
        default=UNSET, alias="TransitionToPrimaryStorageClass"
    )
    """Whether to move files back to primary (Standard) storage after they are accessed in IA or Archive storage.
    Metadata operations such as listing the contents of a directory don't count as file access events."""

    transition_to_archive: Optional[TransitionToArchiveOrStr] = Field(default=UNSET, alias="TransitionToArchive")
    """The number of days after files were last accessed in primary storage (the Standard storage class) at which to
    move them to Archive storage. Metadata operations such as listing the contents of a directory don't count as file
    access events."""


class LifecyclePolicyDict(TypedDict):
    transition_to_ia: NotRequired[TransitionToIaOrStr]
    transition_to_primary_storage_class: NotRequired[TransitionToPrimaryStorageClassOrStr]
    transition_to_archive: NotRequired[TransitionToArchiveOrStr]
