from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LifeCycleStateAmazonElasticFileSystemFilesystemsApi(str, Enum):
    """The lifecycle phase of the file system."""

    CREATING = "creating"
    AVAILABLE = "available"
    UPDATING = "updating"
    DELETING = "deleting"
    DELETED = "deleted"
    ERROR = "error"

    __str__ = str.__str__


LifeCycleStateAmazonElasticFileSystemFilesystemsApiOrStr: TypeAlias = Annotated[
    LifeCycleStateAmazonElasticFileSystemFilesystemsApi | str,
    open_enum_validator(LifeCycleStateAmazonElasticFileSystemFilesystemsApi),
]
