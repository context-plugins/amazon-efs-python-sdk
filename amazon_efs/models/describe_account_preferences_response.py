from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_id_preference import ResourceIdPreference, ResourceIdPreferenceDict


class DescribeAccountPreferencesResponse(SdkBaseModel):
    resource_id_preference: Optional[ResourceIdPreference] = Field(default=UNSET, alias="ResourceIdPreference")
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Present if there are more records than returned in the response. You can use the NextToken in the subsequent
    request to fetch the additional descriptions."""


class DescribeAccountPreferencesResponseDict(TypedDict):
    resource_id_preference: NotRequired[ResourceIdPreferenceDict]
    next_token: NotRequired[str]
