from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class DescribeTagsResponse(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """If the request included a Marker, the response returns that value in this field."""

    tags: list[TagModel] = Field(alias="Tags")
    """Returns tags associated with the file system as an array of Tag objects."""

    next_marker: Optional[str] = Field(default=UNSET, alias="NextMarker")
    """If a value is present, there are more tags to return. In a subsequent request, you can provide the value of
    NextMarker as the value of the Marker parameter in your next request to retrieve the next set of tags."""


class DescribeTagsResponseDict(TypedDict):
    marker: NotRequired[str]
    tags: list[TagModelDict]
    next_marker: NotRequired[str]
