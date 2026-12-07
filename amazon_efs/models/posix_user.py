from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PosixUser(SdkBaseModel):
    uid: int = Field(alias="Uid")
    """The POSIX user ID used for all file system operations using this access point."""

    gid: int = Field(alias="Gid")
    """The POSIX group ID used for all file system operations using this access point."""

    secondary_gids: Optional[list[int]] = Field(default=UNSET, alias="SecondaryGids")
    """Secondary POSIX group IDs used for all file system operations using this access point."""


class PosixUserDict(TypedDict):
    uid: int
    gid: int
    secondary_gids: NotRequired[list[int]]
