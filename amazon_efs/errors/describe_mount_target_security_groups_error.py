from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.bad_request import BadRequest
from ..models.incorrect_mount_target_state import IncorrectMountTargetState
from ..models.internal_server_error import InternalServerError
from ..models.mount_target_not_found import MountTargetNotFound

DescribeMountTargetSecurityGroupsErrorBody: TypeAlias = (
    BadRequest | MountTargetNotFound | IncorrectMountTargetState | InternalServerError | RawError
)


@dataclass(frozen=True, slots=True)
class _DescribeMountTargetSecurityGroupsError:
    def map(self, status_code: int, content: bytes) -> DescribeMountTargetSecurityGroupsErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequest](content)
            case 404:
                return decode_json[MountTargetNotFound](content)
            case 409:
                return decode_json[IncorrectMountTargetState](content)
            case 500:
                return decode_json[InternalServerError](content)
            case _:
                return RawError(status_code, content)


describe_mount_target_security_groups_error_mapper: Final[
    ErrorMapper[DescribeMountTargetSecurityGroupsErrorBody]
] = _DescribeMountTargetSecurityGroupsError()
