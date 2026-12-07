from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .posix_user import PosixUser, PosixUserDict
from .root_directory import RootDirectory, RootDirectoryDict
from .tag_model import TagModel, TagModelDict


class AccessPoints201521Request(SdkBaseModel):
    client_token: str = Field(alias="ClientToken")
    """A string of up to 64 ASCII characters that Amazon EFS uses to ensure idempotent creation."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Creates tags associated with the access point. Each tag is a key-value pair, each key must be unique. For more
    information, see Tagging Amazon Web Services resources in the Amazon Web Services General Reference Guide."""

    file_system_id: str = Field(alias="FileSystemId")
    """The ID of the EFS file system that the access point provides access to."""

    posix_user: Optional[PosixUser] = Field(default=UNSET, alias="PosixUser")
    root_directory: Optional[RootDirectory] = Field(default=UNSET, alias="RootDirectory")


class AccessPoints201521RequestDict(TypedDict):
    client_token: str
    tags: NotRequired[list[TagModelDict]]
    file_system_id: str
    posix_user: NotRequired[PosixUserDict]
    root_directory: NotRequired[RootDirectoryDict]
