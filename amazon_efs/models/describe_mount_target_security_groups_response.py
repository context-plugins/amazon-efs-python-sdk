from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeMountTargetSecurityGroupsResponse(SdkBaseModel):
    security_groups: list[str] = Field(alias="SecurityGroups")
    """An array of security groups."""


class DescribeMountTargetSecurityGroupsResponseDict(TypedDict):
    security_groups: list[str]
