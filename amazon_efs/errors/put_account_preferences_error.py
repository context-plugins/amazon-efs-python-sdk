from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.bad_request import BadRequest
from ..models.internal_server_error import InternalServerError

PutAccountPreferencesErrorBody: TypeAlias = BadRequest | InternalServerError | RawError


@dataclass(frozen=True, slots=True)
class _PutAccountPreferencesError:
    def map(self, status_code: int, content: bytes) -> PutAccountPreferencesErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequest](content)
            case 500:
                return decode_json[InternalServerError](content)
            case _:
                return RawError(status_code, content)


put_account_preferences_error_mapper: Final[ErrorMapper[PutAccountPreferencesErrorBody]] = _PutAccountPreferencesError()
