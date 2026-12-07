from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .mount_target_description import MountTargetDescription, MountTargetDescriptionDict


class DescribeMountTargetsResponse(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """If the request included the Marker, the response returns that value in this field."""

    mount_targets: Optional[list[MountTargetDescription]] = Field(default=UNSET, alias="MountTargets")
    """Returns the file system's mount targets as an array of MountTargetDescription objects."""

    next_marker: Optional[str] = Field(default=UNSET, alias="NextMarker")
    """If a value is present, there are more mount targets to return. In a subsequent request, you can provide Marker in
    your request with this value to retrieve the next set of mount targets."""


class DescribeMountTargetsResponseDict(TypedDict):
    marker: NotRequired[str]
    mount_targets: NotRequired[list[MountTargetDescriptionDict]]
    next_marker: NotRequired[str]
