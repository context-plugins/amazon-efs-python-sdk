from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccessPointLimitExceeded(SdkBaseModel):
    error_code: str = Field(alias="ErrorCode")
    message: Optional[str] = Field(default=UNSET, alias="Message")


class AccessPointLimitExceededDict(TypedDict):
    error_code: str
    message: NotRequired[str]
