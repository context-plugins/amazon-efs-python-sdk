from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.bad_request import BadRequest
from ..models.dependency_timeout import DependencyTimeout
from ..models.internal_server_error import InternalServerError
from ..models.mount_target_not_found import MountTargetNotFound

DeleteMountTargetErrorBody: TypeAlias = (
    BadRequest | MountTargetNotFound | InternalServerError | DependencyTimeout | RawError
)


@dataclass(frozen=True, slots=True)
class _DeleteMountTargetError:
    def map(self, status_code: int, content: bytes) -> DeleteMountTargetErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequest](content)
            case 404:
                return decode_json[MountTargetNotFound](content)
            case 500:
                return decode_json[InternalServerError](content)
            case 504:
                return decode_json[DependencyTimeout](content)
            case _:
                return RawError(status_code, content)


delete_mount_target_error_mapper: Final[ErrorMapper[DeleteMountTargetErrorBody]] = _DeleteMountTargetError()
