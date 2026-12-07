from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MountTargetsSecurityGroups201521Request(SdkBaseModel):
    security_groups: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroups")
    """An array of VPC security group IDs."""


class MountTargetsSecurityGroups201521RequestDict(TypedDict):
    security_groups: NotRequired[list[str]]
