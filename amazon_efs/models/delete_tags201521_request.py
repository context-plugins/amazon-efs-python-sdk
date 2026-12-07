from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteTags201521Request(SdkBaseModel):
    tag_keys: list[str] = Field(alias="TagKeys")
    """A list of tag keys to delete."""


class DeleteTags201521RequestDict(TypedDict):
    tag_keys: list[str]
