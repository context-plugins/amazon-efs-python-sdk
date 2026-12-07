from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .destination_to_create import DestinationToCreate, DestinationToCreateDict


class FileSystemsReplicationConfiguration201521Request(SdkBaseModel):
    destinations: list[DestinationToCreate] = Field(alias="Destinations")
    """An array of destination configuration objects. Only one destination configuration object is supported."""


class FileSystemsReplicationConfiguration201521RequestDict(TypedDict):
    destinations: list[DestinationToCreateDict]
