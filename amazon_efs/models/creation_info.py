from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreationInfo(SdkBaseModel):
    owner_uid: int = Field(alias="OwnerUid")
    """Specifies the POSIX user ID to apply to the RootDirectory. Accepts values from 0 to 2^32 (4294967295)."""

    owner_gid: int = Field(alias="OwnerGid")
    """Specifies the POSIX group ID to apply to the RootDirectory. Accepts values from 0 to 2^32 (4294967295)."""

    permissions: str = Field(alias="Permissions")
    """Specifies the POSIX permissions to apply to the RootDirectory, in the format of an octal number representing the
    file's mode bits."""


class CreationInfoDict(TypedDict):
    owner_uid: int
    owner_gid: int
    permissions: str
