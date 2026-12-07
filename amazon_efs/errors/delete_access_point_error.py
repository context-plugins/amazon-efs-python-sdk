from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_point_not_found import AccessPointNotFound
from ..models.bad_request import BadRequest
from ..models.internal_server_error import InternalServerError

DeleteAccessPointErrorBody: TypeAlias = BadRequest | AccessPointNotFound | InternalServerError | RawError


@dataclass(frozen=True, slots=True)
class _DeleteAccessPointError:
    def map(self, status_code: int, content: bytes) -> DeleteAccessPointErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequest](content)
            case 404:
                return decode_json[AccessPointNotFound](content)
            case 500:
                return decode_json[InternalServerError](content)
            case _:
                return RawError(status_code, content)


delete_access_point_error_mapper: Final[ErrorMapper[DeleteAccessPointErrorBody]] = _DeleteAccessPointError()
