from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReplicationOverwriteProtectionFileSystemsProtection201521Request(str, Enum):
    """The status of the file system's replication overwrite protection. ENABLED – The file system cannot be used as the
    destination file system in a replication configuration. The file system is writeable. Replication overwrite
    protection is ENABLED by default. DISABLED – The file system can be used as the destination file system in a
    replication configuration. The file system is read-only and can only be modified by EFS replication. REPLICATING –
    The file system is being used as the destination file system in a replication configuration. The file system is
    read-only and is only modified only by EFS"""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"
    REPLICATING = "REPLICATING"

    __str__ = str.__str__


ReplicationOverwriteProtectionFileSystemsProtection201521RequestOrStr: TypeAlias = Annotated[
    ReplicationOverwriteProtectionFileSystemsProtection201521Request | str,
    open_enum_validator(ReplicationOverwriteProtectionFileSystemsProtection201521Request),
]
