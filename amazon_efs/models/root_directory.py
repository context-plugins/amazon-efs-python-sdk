from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .creation_info import CreationInfo, CreationInfoDict


class RootDirectory(SdkBaseModel):
    path: Optional[str] = Field(default=UNSET, alias="Path")
    """Specifies the path on the EFS file system to expose as the root directory to NFS clients using the access point
    to access the EFS file system. A path can have up to four subdirectories. If the specified path does not exist, you
    are required to provide the CreationInfo."""

    creation_info: Optional[CreationInfo] = Field(default=UNSET, alias="CreationInfo")


class RootDirectoryDict(TypedDict):
    path: NotRequired[str]
    creation_info: NotRequired[CreationInfoDict]
