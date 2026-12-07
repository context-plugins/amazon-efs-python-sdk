from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.life_cycle_state_amazon_elastic_file_system_filesystems_api import (
    LifeCycleStateAmazonElasticFileSystemFilesystemsApiOrStr,
)
from .enums.performance_mode import PerformanceModeOrStr
from .enums.throughput_mode import ThroughputModeOrStr
from .file_system_protection_description import FileSystemProtectionDescription, FileSystemProtectionDescriptionDict
from .file_system_size import FileSystemSize, FileSystemSizeDict
from .tag_model import TagModel, TagModelDict


class FileSystemDescription(SdkBaseModel):
    owner_id: str = Field(alias="OwnerId")
    """The Amazon Web Services account that created the file system."""

    creation_token: str = Field(alias="CreationToken")
    """The opaque string specified in the request."""

    file_system_id: str = Field(alias="FileSystemId")
    """The ID of the file system, assigned by Amazon EFS."""

    file_system_arn: Optional[str] = Field(default=UNSET, alias="FileSystemArn")
    """The Amazon Resource Name (ARN) for the EFS file system, in the format
    arn:aws:elasticfilesystem:region:account-id:file-system/file-system-id . Example with sample data:
    arn:aws:elasticfilesystem:us-west-2:1111333322228888:file-system/fs-01234567"""

    creation_time: RFC3339DateTime = Field(alias="CreationTime")
    """The time that the file system was created, in seconds (since 1970-01-01T00:00:00Z)."""

    life_cycle_state: LifeCycleStateAmazonElasticFileSystemFilesystemsApiOrStr = Field(alias="LifeCycleState")
    """The lifecycle phase of the file system."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """You can add tags to a file system, including a Name tag. For more information, see CreateFileSystem. If the file
    system has a Name tag, Amazon EFS returns the value in this field."""

    number_of_mount_targets: int = Field(alias="NumberOfMountTargets")
    """The current number of mount targets that the file system has. For more information, see CreateMountTarget."""

    size_in_bytes: FileSystemSize = Field(alias="SizeInBytes")
    performance_mode: PerformanceModeOrStr = Field(alias="PerformanceMode")
    """The performance mode of the file system."""

    encrypted: Optional[bool] = Field(default=UNSET, alias="Encrypted")
    """A Boolean value that, if true, indicates that the file system is encrypted."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The ID of an KMS key used to protect the encrypted file system."""

    throughput_mode: Optional[ThroughputModeOrStr] = Field(default=UNSET, alias="ThroughputMode")
    """Displays the file system's throughput mode. For more information, see Throughput modes in the Amazon EFS User
    Guide."""

    provisioned_throughput_in_mibps: Optional[float] = Field(default=UNSET, alias="ProvisionedThroughputInMibps")
    """The amount of provisioned throughput, measured in MiBps, for the file system. Valid for file systems using
    ThroughputMode set to provisioned."""

    availability_zone_name: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneName")
    """Describes the Amazon Web Services Availability Zone in which the file system is located, and is valid only for
    One Zone file systems. For more information, see Using EFS storage classes in the Amazon EFS User Guide."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The unique and consistent identifier of the Availability Zone in which the file system is located, and is valid
    only for One Zone file systems. For example, use1-az1 is an Availability Zone ID for the us-east-1 Amazon Web
    Services Region, and it has the same location in every Amazon Web Services account."""

    tags: list[TagModel] = Field(alias="Tags")
    """The tags associated with the file system, presented as an array of Tag objects."""

    file_system_protection: Optional[FileSystemProtectionDescription] = Field(
        default=UNSET, alias="FileSystemProtection"
    )


class FileSystemDescriptionDict(TypedDict):
    owner_id: str
    creation_token: str
    file_system_id: str
    file_system_arn: NotRequired[str]
    creation_time: RFC3339DateTime
    life_cycle_state: LifeCycleStateAmazonElasticFileSystemFilesystemsApiOrStr
    name: NotRequired[str]
    number_of_mount_targets: int
    size_in_bytes: FileSystemSizeDict
    performance_mode: PerformanceModeOrStr
    encrypted: NotRequired[bool]
    kms_key_id: NotRequired[str]
    throughput_mode: NotRequired[ThroughputModeOrStr]
    provisioned_throughput_in_mibps: NotRequired[float]
    availability_zone_name: NotRequired[str]
    availability_zone_id: NotRequired[str]
    tags: list[TagModelDict]
    file_system_protection: NotRequired[FileSystemProtectionDescriptionDict]
