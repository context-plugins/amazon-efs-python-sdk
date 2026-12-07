from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FileSystemsPolicy201521Request(SdkBaseModel):
    policy: str = Field(alias="Policy")
    """The FileSystemPolicy that you're creating. Accepts a JSON formatted policy definition. EFS file system policies
    have a 20,000 character limit. To find out more about the elements that make up a file system policy, see
    Resource-based policies within Amazon EFS."""

    bypass_policy_lockout_safety_check: Optional[bool] = Field(default=UNSET, alias="BypassPolicyLockoutSafetyCheck")
    """(Optional) A boolean that specifies whether or not to bypass the FileSystemPolicy lockout safety check. The
    lockout safety check determines whether the policy in the request will lock out, or prevent, the IAM principal that
    is making the request from making future PutFileSystemPolicy requests on this file system. Set
    BypassPolicyLockoutSafetyCheck to True only when you intend to prevent the IAM principal that is making the request
    from making subsequent PutFileSystemPolicy requests on this file system. The default value is False."""


class FileSystemsPolicy201521RequestDict(TypedDict):
    policy: str
    bypass_policy_lockout_safety_check: NotRequired[bool]
