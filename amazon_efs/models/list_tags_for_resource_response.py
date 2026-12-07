from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ListTagsForResourceResponse(SdkBaseModel):
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """An array of the tags for the specified EFS resource."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """NextToken is present if the response payload is paginated. You can use NextToken in a subsequent request to fetch
    the next page of access point descriptions."""


class ListTagsForResourceResponseDict(TypedDict):
    tags: NotRequired[list[TagModelDict]]
    next_token: NotRequired[str]
