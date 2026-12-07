from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .file_system_description import FileSystemDescription, FileSystemDescriptionDict


class DescribeFileSystemsResponse(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Present if provided by caller in the request (String)."""

    file_systems: Optional[list[FileSystemDescription]] = Field(default=UNSET, alias="FileSystems")
    """An array of file system descriptions."""

    next_marker: Optional[str] = Field(default=UNSET, alias="NextMarker")
    """Present if there are more file systems than returned in the response (String). You can use the NextMarker in the
    subsequent request to fetch the descriptions."""


class DescribeFileSystemsResponseDict(TypedDict):
    marker: NotRequired[str]
    file_systems: NotRequired[list[FileSystemDescriptionDict]]
    next_marker: NotRequired[str]
