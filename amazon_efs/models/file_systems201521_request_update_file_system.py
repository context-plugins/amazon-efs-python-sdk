from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.throughput_mode_file_systems201521_request_update_file_system import (
    ThroughputModeFileSystems201521RequestUpdateFileSystemOrStr,
)


class FileSystems201521RequestUpdateFileSystem(SdkBaseModel):
    throughput_mode: Optional[ThroughputModeFileSystems201521RequestUpdateFileSystemOrStr] = Field(
        default=UNSET, alias="ThroughputMode"
    )
    """(Optional) Updates the file system's throughput mode. If you're not updating your throughput mode, you don't need
    to provide this value in your request. If you are changing the ThroughputMode to provisioned, you must also set a
    value for ProvisionedThroughputInMibps."""

    provisioned_throughput_in_mibps: Optional[float] = Field(default=UNSET, alias="ProvisionedThroughputInMibps")
    """(Optional) The throughput, measured in mebibytes per second (MiBps), that you want to provision for a file system
    that you're creating. Required if ThroughputMode is set to provisioned. Valid values are 1-3414 MiBps, with the
    upper limit depending on Region. To increase this limit, contact Amazon Web Services Support. For more information,
    see Amazon EFS quotas that you can increase in the Amazon EFS User Guide."""


class FileSystems201521RequestUpdateFileSystemDict(TypedDict):
    throughput_mode: NotRequired[ThroughputModeFileSystems201521RequestUpdateFileSystemOrStr]
    provisioned_throughput_in_mibps: NotRequired[float]
