from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_point_already_exists import AccessPointAlreadyExists
from ..models.access_point_limit_exceeded import AccessPointLimitExceeded
from ..models.bad_request import BadRequest
from ..models.file_system_not_found import FileSystemNotFound
from ..models.internal_server_error import InternalServerError
from ..models.throttling_exception import ThrottlingException

CreateAccessPointErrorBody: TypeAlias = (
    BadRequest
    | AccessPointLimitExceeded
    | FileSystemNotFound
    | AccessPointAlreadyExists
    | ThrottlingException
    | InternalServerError
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateAccessPointError:
    def map(self, status_code: int, content: bytes) -> CreateAccessPointErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequest](content)
            case 403:
                return decode_json[AccessPointLimitExceeded](content)
            case 404:
                return decode_json[FileSystemNotFound](content)
            case 409:
                return decode_json[AccessPointAlreadyExists](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerError](content)
            case _:
                return RawError(status_code, content)


create_access_point_error_mapper: Final[ErrorMapper[CreateAccessPointErrorBody]] = _CreateAccessPointError()
