from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_destination import StatusDestinationOrStr


class DestinationAmazonElasticFileSystemOperationsApi(SdkBaseModel):
    status: StatusDestinationOrStr = Field(alias="Status")
    """Describes the status of the replication configuration. For more information about replication status, see Viewing
    replication details in the Amazon EFS User Guide."""

    file_system_id: str = Field(alias="FileSystemId")
    """The ID of the destination Amazon EFS file system."""

    region: str = Field(alias="Region")
    """The Amazon Web Services Region in which the destination file system is located."""

    last_replicated_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastReplicatedTimestamp")
    """The time when the most recent sync was successfully completed on the destination file system. Any changes to data
    on the source file system that occurred before this time have been successfully replicated to the destination file
    system. Any changes that occurred after this time might not be fully replicated."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """ID of the Amazon Web Services account in which the destination file system resides."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """Message that provides details about the PAUSED or ERRROR state of the replication destination configuration. For
    more information about replication status messages, see Viewing replication details in the Amazon EFS User Guide."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """Amazon Resource Name (ARN) of the IAM role in the source account that allows Amazon EFS to perform replication on
    its behalf. This is optional for same-account replication and required for cross-account replication."""


class DestinationAmazonElasticFileSystemOperationsApiDict(TypedDict):
    status: StatusDestinationOrStr
    file_system_id: str
    region: str
    last_replicated_timestamp: NotRequired[RFC3339DateTime]
    owner_id: NotRequired[str]
    status_message: NotRequired[str]
    role_arn: NotRequired[str]
