from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_server_error import InternalServerError

DescribeAccountPreferencesErrorBody: TypeAlias = InternalServerError | RawError


@dataclass(frozen=True, slots=True)
class _DescribeAccountPreferencesError:
    def map(self, status_code: int, content: bytes) -> DescribeAccountPreferencesErrorBody:
        match status_code:
            case 500:
                return decode_json[InternalServerError](content)
            case _:
                return RawError(status_code, content)


describe_account_preferences_error_mapper: Final[
    ErrorMapper[DescribeAccountPreferencesErrorBody]
] = _DescribeAccountPreferencesError()
