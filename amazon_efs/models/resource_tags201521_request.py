from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ResourceTags201521Request(SdkBaseModel):
    tags: list[TagModel] = Field(alias="Tags")
    """An array of Tag objects to add. Each Tag object is a key-value pair."""


class ResourceTags201521RequestDict(TypedDict):
    tags: list[TagModelDict]
