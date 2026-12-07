from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.life_cycle_state_amazon_elastic_file_system_mount_targets_api import (
    LifeCycleStateAmazonElasticFileSystemMountTargetsApiOrStr,
)


class MountTargetDescription(SdkBaseModel):
    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """Amazon Web Services account ID that owns the resource."""

    mount_target_id: str = Field(alias="MountTargetId")
    """System-assigned mount target ID."""

    file_system_id: str = Field(alias="FileSystemId")
    """The ID of the file system for which the mount target is intended."""

    subnet_id: str = Field(alias="SubnetId")
    """The ID of the mount target's subnet."""

    life_cycle_state: LifeCycleStateAmazonElasticFileSystemMountTargetsApiOrStr = Field(alias="LifeCycleState")
    """Lifecycle state of the mount target."""

    ip_address: Optional[str] = Field(default=UNSET, alias="IpAddress")
    """Address at which the file system can be mounted by using the mount target."""

    ipv6_address: Optional[str] = Field(default=UNSET, alias="Ipv6Address")
    """The IPv6 address for the mount target."""

    network_interface_id: Optional[str] = Field(default=UNSET, alias="NetworkInterfaceId")
    """The ID of the network interface that Amazon EFS created when it created the mount target."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The unique and consistent identifier of the Availability Zone that the mount target resides in. For example,
    use1-az1 is an AZ ID for the us-east-1 Region and it has the same location in every Amazon Web Services account."""

    availability_zone_name: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneName")
    """The name of the Availability Zone in which the mount target is located. Availability Zones are independently
    mapped to names for each Amazon Web Services account. For example, the Availability Zone us-east-1a for your Amazon
    Web Services account might not be the same location as us-east-1a for another Amazon Web Services account."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The virtual private cloud (VPC) ID that the mount target is configured in."""


class MountTargetDescriptionDict(TypedDict):
    owner_id: NotRequired[str]
    mount_target_id: str
    file_system_id: str
    subnet_id: str
    life_cycle_state: LifeCycleStateAmazonElasticFileSystemMountTargetsApiOrStr
    ip_address: NotRequired[str]
    ipv6_address: NotRequired[str]
    network_interface_id: NotRequired[str]
    availability_zone_id: NotRequired[str]
    availability_zone_name: NotRequired[str]
    vpc_id: NotRequired[str]
