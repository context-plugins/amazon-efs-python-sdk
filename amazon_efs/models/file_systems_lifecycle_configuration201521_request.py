from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .lifecycle_policy import LifecyclePolicy, LifecyclePolicyDict


class FileSystemsLifecycleConfiguration201521Request(SdkBaseModel):
    lifecycle_policies: list[LifecyclePolicy] = Field(alias="LifecyclePolicies")
    """An array of LifecyclePolicy objects that define the file system's LifecycleConfiguration object. A
    LifecycleConfiguration object informs lifecycle management of the following: TransitionToIA – When to move files in
    the file system from primary storage (Standard storage class) into the Infrequent Access (IA) storage.
    TransitionToArchive – When to move files in the file system from their current storage class (either IA or Standard
    storage) into the Archive storage. File systems cannot transition into Archive storage before transitioning into IA
    storage. Therefore, TransitionToArchive must eithe"""


class FileSystemsLifecycleConfiguration201521RequestDict(TypedDict):
    lifecycle_policies: list[LifecyclePolicyDict]
