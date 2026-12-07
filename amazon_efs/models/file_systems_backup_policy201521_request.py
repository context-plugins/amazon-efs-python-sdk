from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .backup_policy import BackupPolicy, BackupPolicyDict


class FileSystemsBackupPolicy201521Request(SdkBaseModel):
    backup_policy: BackupPolicy = Field(alias="BackupPolicy")


class FileSystemsBackupPolicy201521RequestDict(TypedDict):
    backup_policy: BackupPolicyDict
