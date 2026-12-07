from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ThroughputModeFileSystems201521RequestUpdateFileSystem(str, Enum):
    """(Optional) Updates the file system's throughput mode. If you're not updating your throughput mode, you don't need
    to provide this value in your request. If you are changing the ThroughputMode to provisioned, you must also set a
    value for ProvisionedThroughputInMibps."""

    BURSTING = "bursting"
    PROVISIONED = "provisioned"
    ELASTIC = "elastic"

    __str__ = str.__str__


ThroughputModeFileSystems201521RequestUpdateFileSystemOrStr: TypeAlias = Annotated[
    ThroughputModeFileSystems201521RequestUpdateFileSystem | str,
    open_enum_validator(ThroughputModeFileSystems201521RequestUpdateFileSystem),
]
