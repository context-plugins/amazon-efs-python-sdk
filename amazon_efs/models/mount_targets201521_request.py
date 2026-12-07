from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ip_address_type import IpAddressTypeOrStr


class MountTargets201521Request(SdkBaseModel):
    file_system_id: str = Field(alias="FileSystemId")
    """The ID of the file system for which to create the mount target."""

    subnet_id: str = Field(alias="SubnetId")
    """The ID of the subnet to add the mount target in. For One Zone file systems, use the subnet that is associated
    with the file system's Availability Zone."""

    ip_address: Optional[str] = Field(default=UNSET, alias="IpAddress")
    """If the IP address type for the mount target is IPv4, then specify the IPv4 address within the address range of
    the specified subnet."""

    ipv6_address: Optional[str] = Field(default=UNSET, alias="Ipv6Address")
    """If the IP address type for the mount target is IPv6, then specify the IPv6 address within the address range of
    the specified subnet."""

    ip_address_type: Optional[IpAddressTypeOrStr] = Field(default=UNSET, alias="IpAddressType")
    """Specify the type of IP address of the mount target you are creating. Options are IPv4, dual stack, or IPv6. If
    you don’t specify an IpAddressType, then IPv4 is used. IPV4_ONLY – Create mount target with IPv4 only subnet or
    dual-stack subnet. DUAL_STACK – Create mount target with dual-stack subnet. IPV6_ONLY – Create mount target with
    IPv6 only subnet. Creating IPv6 mount target only ENI in dual-stack subnet is not supported."""

    security_groups: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroups")
    """VPC security group IDs, of the form sg-xxxxxxxx. These must be for the same VPC as the subnet specified. The
    maximum number of security groups depends on account quota. For more information, see Amazon VPC Quotas in the
    Amazon VPC User Guide (see the Security Groups table)."""


class MountTargets201521RequestDict(TypedDict):
    file_system_id: str
    subnet_id: str
    ip_address: NotRequired[str]
    ipv6_address: NotRequired[str]
    ip_address_type: NotRequired[IpAddressTypeOrStr]
    security_groups: NotRequired[list[str]]
