from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.performance_mode_file_systems201521_request import PerformanceModeFileSystems201521RequestOrStr
from .enums.throughput_mode_file_systems201521_request import ThroughputModeFileSystems201521RequestOrStr
from .tag_model import TagModel, TagModelDict


class FileSystems201521Request(SdkBaseModel):
    creation_token: str = Field(alias="CreationToken")
    """A string of up to 64 ASCII characters. Amazon EFS uses this to ensure idempotent creation."""

    performance_mode: Optional[PerformanceModeFileSystems201521RequestOrStr] = Field(
        default=UNSET, alias="PerformanceMode"
    )
    """The performance mode of the file system. We recommend generalPurpose performance mode for all file systems. File
    systems using the maxIO performance mode can scale to higher levels of aggregate throughput and operations per
    second with a tradeoff of slightly higher latencies for most file operations. The performance mode can't be changed
    after the file system has been created. The maxIO mode is not supported on One Zone file systems. Due to the higher
    per-operation latencies with Max I/O, we recommend using General Purpose performance mode for all file systems.
    Default is generalPurpose."""

    encrypted: Optional[bool] = Field(default=UNSET, alias="Encrypted")
    """A Boolean value that, if true, creates an encrypted file system. When creating an encrypted file system, you have
    the option of specifying an existing Key Management Service key (KMS key). If you don't specify a KMS key, then the
    default KMS key for Amazon EFS, /aws/elasticfilesystem, is used to protect the encrypted file system."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The ID of the KMS key that you want to use to protect the encrypted file system. This parameter is required only
    if you want to use a non-default KMS key. If this parameter is not specified, the default KMS key for Amazon EFS is
    used. You can specify a KMS key ID using the following formats: Key ID - A unique identifier of the key, for example
    1234abcd-12ab-34cd-56ef-1234567890ab. ARN - An Amazon Resource Name (ARN) for the key, for example
    arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab. Key alias - A previously created
    display name for a key, for example alias/pro"""

    throughput_mode: Optional[ThroughputModeFileSystems201521RequestOrStr] = Field(
        default=UNSET, alias="ThroughputMode"
    )
    """Specifies the throughput mode for the file system. The mode can be bursting, provisioned, or elastic. If you set
    ThroughputMode to provisioned, you must also set a value for ProvisionedThroughputInMibps. After you create the file
    system, you can decrease your file system's Provisioned throughput or change between the throughput modes, with
    certain time restrictions. For more information, see Specifying throughput with provisioned mode in the Amazon EFS
    User Guide. Default is bursting."""

    provisioned_throughput_in_mibps: Optional[float] = Field(default=UNSET, alias="ProvisionedThroughputInMibps")
    """The throughput, measured in mebibytes per second (MiBps), that you want to provision for a file system that
    you're creating. Required if ThroughputMode is set to provisioned. Valid values are 1-3414 MiBps, with the upper
    limit depending on Region. To increase this limit, contact Amazon Web Services Support. For more information, see
    Amazon EFS quotas that you can increase in the Amazon EFS User Guide."""

    availability_zone_name: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneName")
    """For One Zone file systems, specify the Amazon Web Services Availability Zone in which to create the file system.
    Use the format us-east-1a to specify the Availability Zone. For more information about One Zone file systems, see
    EFS file system types in the Amazon EFS User Guide. One Zone file systems are not available in all Availability
    Zones in Amazon Web Services Regions where Amazon EFS is available."""

    backup: Optional[bool] = Field(default=UNSET, alias="Backup")
    """Specifies whether automatic backups are enabled on the file system that you are creating. Set the value to true
    to enable automatic backups. If you are creating a One Zone file system, automatic backups are enabled by default.
    For more information, see Automatic backups in the Amazon EFS User Guide. Default is false. However, if you specify
    an AvailabilityZoneName, the default is true. Backup is not available in all Amazon Web Services Regions where
    Amazon EFS is available."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Use to create one or more tags associated with the file system. Each tag is a user-defined key-value pair. Name
    your file system on creation by including a "Key":"Name","Value":"{value}" key-value pair. Each key must be unique.
    For more information, see Tagging Amazon Web Services resources in the Amazon Web Services General Reference
    Guide."""


class FileSystems201521RequestDict(TypedDict):
    creation_token: str
    performance_mode: NotRequired[PerformanceModeFileSystems201521RequestOrStr]
    encrypted: NotRequired[bool]
    kms_key_id: NotRequired[str]
    throughput_mode: NotRequired[ThroughputModeFileSystems201521RequestOrStr]
    provisioned_throughput_in_mibps: NotRequired[float]
    availability_zone_name: NotRequired[str]
    backup: NotRequired[bool]
    tags: NotRequired[list[TagModelDict]]
