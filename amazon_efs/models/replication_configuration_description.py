from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .destination import Destination, DestinationDict


class ReplicationConfigurationDescription(SdkBaseModel):
    source_file_system_id: str = Field(alias="SourceFileSystemId")
    """The ID of the source Amazon EFS file system that is being replicated."""

    source_file_system_region: str = Field(alias="SourceFileSystemRegion")
    """The Amazon Web Services Region in which the source EFS file system is located."""

    source_file_system_arn: str = Field(alias="SourceFileSystemArn")
    """The Amazon Resource Name (ARN) of the current source file system in the replication configuration."""

    original_source_file_system_arn: str = Field(alias="OriginalSourceFileSystemArn")
    """The Amazon Resource Name (ARN) of the original source EFS file system in the replication configuration."""

    creation_time: RFC3339DateTime = Field(alias="CreationTime")
    """Describes when the replication configuration was created."""

    destinations: list[Destination] = Field(alias="Destinations")
    """An array of destination objects. Only one destination object is supported."""

    source_file_system_owner_id: Optional[str] = Field(default=UNSET, alias="SourceFileSystemOwnerId")
    """ID of the Amazon Web Services account in which the source file system resides."""


class ReplicationConfigurationDescriptionDict(TypedDict):
    source_file_system_id: str
    source_file_system_region: str
    source_file_system_arn: str
    original_source_file_system_arn: str
    creation_time: RFC3339DateTime
    destinations: list[DestinationDict]
    source_file_system_owner_id: NotRequired[str]
