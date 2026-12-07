from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.bad_request import BadRequest
from ..models.file_system_in_use import FileSystemInUse
from ..models.file_system_not_found import FileSystemNotFound
from ..models.internal_server_error import InternalServerError

DeleteFileSystemErrorBody: TypeAlias = (
    BadRequest | FileSystemNotFound | FileSystemInUse | InternalServerError | RawError
)


@dataclass(frozen=True, slots=True)
class _DeleteFileSystemError:
    def map(self, status_code: int, content: bytes) -> DeleteFileSystemErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequest](content)
            case 404:
                return decode_json[FileSystemNotFound](content)
            case 409:
                return decode_json[FileSystemInUse](content)
            case 500:
                return decode_json[InternalServerError](content)
            case _:
                return RawError(status_code, content)


delete_file_system_error_mapper: Final[ErrorMapper[DeleteFileSystemErrorBody]] = _DeleteFileSystemError()
