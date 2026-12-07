from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_id_preference import ResourceIdPreference, ResourceIdPreferenceDict


class PutAccountPreferencesResponse(SdkBaseModel):
    resource_id_preference: Optional[ResourceIdPreference] = Field(default=UNSET, alias="ResourceIdPreference")


class PutAccountPreferencesResponseDict(TypedDict):
    resource_id_preference: NotRequired[ResourceIdPreferenceDict]
