from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonElasticFileSystemOperationsApi(str, Enum):
    """Describes the status of the file system's backup policy. ENABLED – EFS is automatically backing up the file
    system. ENABLING – EFS is turning on automatic backups for the file system. DISABLED – Automatic back ups are turned
    off for the file system. DISABLING – EFS is turning off automatic backups for the file system."""

    ENABLED = "ENABLED"
    ENABLING = "ENABLING"
    DISABLED = "DISABLED"
    DISABLING = "DISABLING"

    __str__ = str.__str__


StatusAmazonElasticFileSystemOperationsApiOrStr: TypeAlias = Annotated[
    StatusAmazonElasticFileSystemOperationsApi | str, open_enum_validator(StatusAmazonElasticFileSystemOperationsApi)
]
