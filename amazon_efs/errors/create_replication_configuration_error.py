from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.bad_request import BadRequest
from ..models.conflict_exception import ConflictException
from ..models.file_system_limit_exceeded import FileSystemLimitExceeded
from ..models.file_system_not_found import FileSystemNotFound
from ..models.insufficient_throughput_capacity import InsufficientThroughputCapacity
from ..models.internal_server_error import InternalServerError

CreateReplicationConfigurationErrorBody: TypeAlias = (
    BadRequest
    | FileSystemLimitExceeded
    | FileSystemNotFound
    | ConflictException
    | InternalServerError
    | InsufficientThroughputCapacity
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateReplicationConfigurationError:
    def map(self, status_code: int, content: bytes) -> CreateReplicationConfigurationErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequest](content)
            case 403:
                return decode_json[FileSystemLimitExceeded](content)
            case 404:
                return decode_json[FileSystemNotFound](content)
            case 409:
                return decode_json[ConflictException](content)
            case 500:
                return decode_json[InternalServerError](content)
            case 503:
                return decode_json[InsufficientThroughputCapacity](content)
            case _:
                return RawError(status_code, content)


create_replication_configuration_error_mapper: Final[
    ErrorMapper[CreateReplicationConfigurationErrorBody]
] = _CreateReplicationConfigurationError()
