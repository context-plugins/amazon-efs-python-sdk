from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.bad_request import BadRequest
from ..models.file_system_not_found import FileSystemNotFound
from ..models.incorrect_file_system_life_cycle_state import IncorrectFileSystemLifeCycleState
from ..models.insufficient_throughput_capacity import InsufficientThroughputCapacity
from ..models.internal_server_error import InternalServerError
from ..models.too_many_requests import TooManyRequests

UpdateFileSystemProtectionErrorBody: TypeAlias = (
    BadRequest
    | FileSystemNotFound
    | IncorrectFileSystemLifeCycleState
    | TooManyRequests
    | InternalServerError
    | InsufficientThroughputCapacity
    | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdateFileSystemProtectionError:
    def map(self, status_code: int, content: bytes) -> UpdateFileSystemProtectionErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequest](content)
            case 404:
                return decode_json[FileSystemNotFound](content)
            case 409:
                return decode_json[IncorrectFileSystemLifeCycleState](content)
            case 429:
                return decode_json[TooManyRequests](content)
            case 500:
                return decode_json[InternalServerError](content)
            case 503:
                return decode_json[InsufficientThroughputCapacity](content)
            case _:
                return RawError(status_code, content)


update_file_system_protection_error_mapper: Final[
    ErrorMapper[UpdateFileSystemProtectionErrorBody]
] = _UpdateFileSystemProtectionError()
