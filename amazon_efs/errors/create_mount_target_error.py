from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.availability_zones_mismatch import AvailabilityZonesMismatch
from ..models.file_system_not_found import FileSystemNotFound
from ..models.incorrect_file_system_life_cycle_state import IncorrectFileSystemLifeCycleState
from ..models.internal_server_error import InternalServerError

CreateMountTargetErrorBody: TypeAlias = (
    AvailabilityZonesMismatch | FileSystemNotFound | IncorrectFileSystemLifeCycleState | InternalServerError | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateMountTargetError:
    def map(self, status_code: int, content: bytes) -> CreateMountTargetErrorBody:
        match status_code:
            case 400:
                return decode_json[AvailabilityZonesMismatch](content)
            case 404:
                return decode_json[FileSystemNotFound](content)
            case 409:
                return decode_json[IncorrectFileSystemLifeCycleState](content)
            case 500:
                return decode_json[InternalServerError](content)
            case _:
                return RawError(status_code, content)


create_mount_target_error_mapper: Final[ErrorMapper[CreateMountTargetErrorBody]] = _CreateMountTargetError()
