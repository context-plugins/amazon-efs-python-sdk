from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class FileSystemSize(SdkBaseModel):
    value: int = Field(alias="Value")
    """The latest known metered size (in bytes) of data stored in the file system."""

    timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Timestamp")
    """The time at which the size of data, returned in the Value field, was determined. The value is the integer number
    of seconds since 1970-01-01T00:00:00Z."""

    value_in_ia: Optional[int] = Field(default=UNSET, alias="ValueInIA")
    """The latest known metered size (in bytes) of data stored in the Infrequent Access storage class."""

    value_in_standard: Optional[int] = Field(default=UNSET, alias="ValueInStandard")
    """The latest known metered size (in bytes) of data stored in the Standard storage class."""

    value_in_archive: Optional[int] = Field(default=UNSET, alias="ValueInArchive")
    """The latest known metered size (in bytes) of data stored in the Archive storage class."""


class FileSystemSizeDict(TypedDict):
    value: int
    timestamp: NotRequired[RFC3339DateTime]
    value_in_ia: NotRequired[int]
    value_in_standard: NotRequired[int]
    value_in_archive: NotRequired[int]
