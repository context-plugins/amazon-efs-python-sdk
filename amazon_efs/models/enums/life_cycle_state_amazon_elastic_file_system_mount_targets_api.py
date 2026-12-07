from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LifeCycleStateAmazonElasticFileSystemMountTargetsApi(str, Enum):
    """Lifecycle state of the mount target."""

    CREATING = "creating"
    AVAILABLE = "available"
    UPDATING = "updating"
    DELETING = "deleting"
    DELETED = "deleted"
    ERROR = "error"

    __str__ = str.__str__


LifeCycleStateAmazonElasticFileSystemMountTargetsApiOrStr: TypeAlias = Annotated[
    LifeCycleStateAmazonElasticFileSystemMountTargetsApi | str,
    open_enum_validator(LifeCycleStateAmazonElasticFileSystemMountTargetsApi),
]
