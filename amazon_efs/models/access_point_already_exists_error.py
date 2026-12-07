from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccessPointAlreadyExistsError(SdkBaseModel):
    error_code: str = Field(alias="ErrorCode")
    message: Optional[str] = Field(default=UNSET, alias="Message")
    access_point_id: str = Field(alias="AccessPointId")


class AccessPointAlreadyExistsErrorDict(TypedDict):
    error_code: str
    message: NotRequired[str]
    access_point_id: str
