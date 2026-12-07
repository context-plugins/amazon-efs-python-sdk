from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.bad_request import BadRequest
from ..models.file_system_already_exists import FileSystemAlreadyExists
from ..models.file_system_limit_exceeded import FileSystemLimitExceeded
from ..models.insufficient_throughput_capacity import InsufficientThroughputCapacity
from ..models.internal_server_error import InternalServerError

CreateFileSystemErrorBody: TypeAlias = (
    BadRequest
    | FileSystemLimitExceeded
    | FileSystemAlreadyExists
    | InternalServerError
    | InsufficientThroughputCapacity
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateFileSystemError:
    def map(self, status_code: int, content: bytes) -> CreateFileSystemErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequest](content)
            case 403:
                return decode_json[FileSystemLimitExceeded](content)
            case 409:
                return decode_json[FileSystemAlreadyExists](content)
            case 500:
                return decode_json[InternalServerError](content)
            case 503:
                return decode_json[InsufficientThroughputCapacity](content)
            case _:
                return RawError(status_code, content)


create_file_system_error_mapper: Final[ErrorMapper[CreateFileSystemErrorBody]] = _CreateFileSystemError()
