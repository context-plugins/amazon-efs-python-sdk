from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TooManyRequestsError(SdkBaseModel):
    error_code: str = Field(alias="ErrorCode")
    message: Optional[str] = Field(default=UNSET, alias="Message")


class TooManyRequestsErrorDict(TypedDict):
    error_code: str
    message: NotRequired[str]
