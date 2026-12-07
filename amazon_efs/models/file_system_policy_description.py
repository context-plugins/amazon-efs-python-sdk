from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FileSystemPolicyDescription(SdkBaseModel):
    file_system_id: Optional[str] = Field(default=UNSET, alias="FileSystemId")
    """Specifies the EFS file system to which the FileSystemPolicy applies."""

    policy: Optional[str] = Field(default=UNSET, alias="Policy")
    """The JSON formatted FileSystemPolicy for the EFS file system."""


class FileSystemPolicyDescriptionDict(TypedDict):
    file_system_id: NotRequired[str]
    policy: NotRequired[str]
