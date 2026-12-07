from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ThroughputModeFileSystems201521Request(str, Enum):
    """Specifies the throughput mode for the file system. The mode can be bursting, provisioned, or elastic. If you set
    ThroughputMode to provisioned, you must also set a value for ProvisionedThroughputInMibps. After you create the file
    system, you can decrease your file system's Provisioned throughput or change between the throughput modes, with
    certain time restrictions. For more information, see Specifying throughput with provisioned mode in the Amazon EFS
    User Guide. Default is bursting."""

    BURSTING = "bursting"
    PROVISIONED = "provisioned"
    ELASTIC = "elastic"

    __str__ = str.__str__


ThroughputModeFileSystems201521RequestOrStr: TypeAlias = Annotated[
    ThroughputModeFileSystems201521Request | str, open_enum_validator(ThroughputModeFileSystems201521Request)
]
