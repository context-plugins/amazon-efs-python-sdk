from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.replication_overwrite_protection_file_systems_protection201521_request import (
    ReplicationOverwriteProtectionFileSystemsProtection201521RequestOrStr,
)


class FileSystemsProtection201521Request(SdkBaseModel):
    replication_overwrite_protection: Optional[
        ReplicationOverwriteProtectionFileSystemsProtection201521RequestOrStr
    ] = Field(default=UNSET, alias="ReplicationOverwriteProtection")
    """The status of the file system's replication overwrite protection. ENABLED – The file system cannot be used as the
    destination file system in a replication configuration. The file system is writeable. Replication overwrite
    protection is ENABLED by default. DISABLED – The file system can be used as the destination file system in a
    replication configuration. The file system is read-only and can only be modified by EFS replication. REPLICATING –
    The file system is being used as the destination file system in a replication configuration. The file system is
    read-only and is only modified only by EFS"""


class FileSystemsProtection201521RequestDict(TypedDict):
    replication_overwrite_protection: NotRequired[ReplicationOverwriteProtectionFileSystemsProtection201521RequestOrStr]
