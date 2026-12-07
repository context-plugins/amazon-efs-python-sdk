from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_point_description import AccessPointDescription, AccessPointDescriptionDict


class DescribeAccessPointsResponse(SdkBaseModel):
    access_points: Optional[list[AccessPointDescription]] = Field(default=UNSET, alias="AccessPoints")
    """An array of access point descriptions."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Present if there are more access points than returned in the response. You can use the NextMarker in the
    subsequent request to fetch the additional descriptions."""


class DescribeAccessPointsResponseDict(TypedDict):
    access_points: NotRequired[list[AccessPointDescriptionDict]]
    next_token: NotRequired[str]
