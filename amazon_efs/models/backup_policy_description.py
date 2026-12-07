from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .backup_policy import BackupPolicy, BackupPolicyDict


class BackupPolicyDescription(SdkBaseModel):
    backup_policy: Optional[BackupPolicy] = Field(default=UNSET, alias="BackupPolicy")


class BackupPolicyDescriptionDict(TypedDict):
    backup_policy: NotRequired[BackupPolicyDict]
