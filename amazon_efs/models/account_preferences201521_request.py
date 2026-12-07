from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.resource_id_type_account_preferences201521_request import ResourceIdTypeAccountPreferences201521RequestOrStr


class AccountPreferences201521Request(SdkBaseModel):
    resource_id_type: ResourceIdTypeAccountPreferences201521RequestOrStr = Field(alias="ResourceIdType")
    """Specifies the EFS resource ID preference to set for the user's Amazon Web Services account, in the current Amazon
    Web Services Region, either LONG_ID (17 characters), or SHORT_ID (8 characters). Starting in October, 2021, you will
    receive an error when setting the account preference to SHORT_ID. Contact Amazon Web Services support if you receive
    an error and must use short IDs for file system and mount target resources."""


class AccountPreferences201521RequestDict(TypedDict):
    resource_id_type: ResourceIdTypeAccountPreferences201521RequestOrStr
