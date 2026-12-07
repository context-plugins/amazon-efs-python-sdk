from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AvailabilityZonesMismatchError(SdkBaseModel):
    error_code: Optional[str] = Field(default=UNSET, alias="ErrorCode")
    message: Optional[str] = Field(default=UNSET, alias="Message")


class AvailabilityZonesMismatchErrorDict(TypedDict):
    error_code: NotRequired[str]
    message: NotRequired[str]
