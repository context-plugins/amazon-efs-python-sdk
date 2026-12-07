from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.life_cycle_state import LifeCycleStateOrStr
from .posix_user import PosixUser, PosixUserDict
from .root_directory import RootDirectory, RootDirectoryDict
from .tag_model import TagModel, TagModelDict


class AccessPointDescription(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """The opaque string specified in the request to ensure idempotent creation."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the access point. This is the value of the Name tag."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags associated with the access point, presented as an array of Tag objects."""

    access_point_id: Optional[str] = Field(default=UNSET, alias="AccessPointId")
    """The ID of the access point, assigned by Amazon EFS."""

    access_point_arn: Optional[str] = Field(default=UNSET, alias="AccessPointArn")
    """The unique Amazon Resource Name (ARN) associated with the access point."""

    file_system_id: Optional[str] = Field(default=UNSET, alias="FileSystemId")
    """The ID of the EFS file system that the access point applies to."""

    posix_user: Optional[PosixUser] = Field(default=UNSET, alias="PosixUser")
    root_directory: Optional[RootDirectory] = Field(default=UNSET, alias="RootDirectory")
    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """Identifies the Amazon Web Services account that owns the access point resource."""

    life_cycle_state: Optional[LifeCycleStateOrStr] = Field(default=UNSET, alias="LifeCycleState")
    """Identifies the lifecycle phase of the access point."""


class AccessPointDescriptionDict(TypedDict):
    client_token: NotRequired[str]
    name: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    access_point_id: NotRequired[str]
    access_point_arn: NotRequired[str]
    file_system_id: NotRequired[str]
    posix_user: NotRequired[PosixUserDict]
    root_directory: NotRequired[RootDirectoryDict]
    owner_id: NotRequired[str]
    life_cycle_state: NotRequired[LifeCycleStateOrStr]
