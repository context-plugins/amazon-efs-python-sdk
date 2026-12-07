from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource import ResourceOrStr
from .enums.resource_id_type import ResourceIdTypeOrStr


class ResourceIdPreference(SdkBaseModel):
    resource_id_type: Optional[ResourceIdTypeOrStr] = Field(default=UNSET, alias="ResourceIdType")
    """Identifies the EFS resource ID preference, either LONG_ID (17 characters) or SHORT_ID (8 characters)."""

    resources: Optional[list[ResourceOrStr]] = Field(default=UNSET, alias="Resources")
    """Identifies the Amazon EFS resources to which the ID preference setting applies, FILE_SYSTEM and MOUNT_TARGET."""


class ResourceIdPreferenceDict(TypedDict):
    resource_id_type: NotRequired[ResourceIdTypeOrStr]
    resources: NotRequired[list[ResourceOrStr]]
