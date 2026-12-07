from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_amazon_elastic_file_system_operations_api import StatusAmazonElasticFileSystemOperationsApiOrStr


class BackupPolicy(SdkBaseModel):
    status: StatusAmazonElasticFileSystemOperationsApiOrStr = Field(alias="Status")
    """Describes the status of the file system's backup policy. ENABLED – EFS is automatically backing up the file
    system. ENABLING – EFS is turning on automatic backups for the file system. DISABLED – Automatic back ups are turned
    off for the file system. DISABLING – EFS is turning off automatic backups for the file system."""


class BackupPolicyDict(TypedDict):
    status: StatusAmazonElasticFileSystemOperationsApiOrStr
