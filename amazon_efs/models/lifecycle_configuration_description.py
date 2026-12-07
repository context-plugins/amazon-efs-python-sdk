from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lifecycle_policy import LifecyclePolicy, LifecyclePolicyDict


class LifecycleConfigurationDescription(SdkBaseModel):
    lifecycle_policies: Optional[list[LifecyclePolicy]] = Field(default=UNSET, alias="LifecyclePolicies")
    """An array of lifecycle management policies. EFS supports a maximum of one policy per file system."""


class LifecycleConfigurationDescriptionDict(TypedDict):
    lifecycle_policies: NotRequired[list[LifecyclePolicyDict]]
