from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication_configuration_description import (
    ReplicationConfigurationDescription,
    ReplicationConfigurationDescriptionDict,
)


class DescribeReplicationConfigurationsResponse(SdkBaseModel):
    replications: Optional[list[ReplicationConfigurationDescription]] = Field(default=UNSET, alias="Replications")
    """The collection of replication configurations that is returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """You can use the NextToken from the previous response in a subsequent request to fetch the additional
    descriptions."""


class DescribeReplicationConfigurationsResponseDict(TypedDict):
    replications: NotRequired[list[ReplicationConfigurationDescriptionDict]]
    next_token: NotRequired[str]
