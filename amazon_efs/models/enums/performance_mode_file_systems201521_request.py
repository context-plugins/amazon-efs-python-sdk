from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PerformanceModeFileSystems201521Request(str, Enum):
    """The performance mode of the file system. We recommend generalPurpose performance mode for all file systems. File
    systems using the maxIO performance mode can scale to higher levels of aggregate throughput and operations per
    second with a tradeoff of slightly higher latencies for most file operations. The performance mode can't be changed
    after the file system has been created. The maxIO mode is not supported on One Zone file systems. Due to the higher
    per-operation latencies with Max I/O, we recommend using General Purpose performance mode for all file systems.
    Default is generalPurpose."""

    GENERAL_PURPOSE = "generalPurpose"
    MAX_IO = "maxIO"

    __str__ = str.__str__


PerformanceModeFileSystems201521RequestOrStr: TypeAlias = Annotated[
    PerformanceModeFileSystems201521Request | str, open_enum_validator(PerformanceModeFileSystems201521Request)
]
