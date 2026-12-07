<!-- Generated file — do not edit; regenerated with the SDK. -->

# MountTargets — operations

Accessor: `client.mount_targets` · Source: `amazon_efs/apis/mount_targets.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.mount_targets.create_mount_target

- **Route**: `POST /2015-02-01/mount-targets`
- **Auth**: `sigv4`
- **Signature**: `def create_mount_target(*, body: MountTargets201521Request | MountTargets201521RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `MountTargetDescription`
- **Returns (raw)**: `ApiResult[MountTargetDescription, CreateMountTargetErrorBody]`
- **Error**: `CreateMountTargetErrorBody` — **Case A (typed)**
- **Error arms**: `AvailabilityZonesMismatch` [400] · `FileSystemNotFound` [404] · `IncorrectFileSystemLifeCycleState` [409] · `InternalServerError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MountTargets201521Request` | `amazon_efs/models/mount_targets201521_request.py` |
| `MountTargets201521RequestDict` | `amazon_efs/models/mount_targets201521_request.py` |
| `MountTargetDescription` | `amazon_efs/models/mount_target_description.py` |
| `CreateMountTargetErrorBody` | `amazon_efs/errors/create_mount_target_error.py` |
| `AvailabilityZonesMismatch` | `amazon_efs/models/availability_zones_mismatch.py` |
| `FileSystemNotFound` | `amazon_efs/models/file_system_not_found.py` |
| `IncorrectFileSystemLifeCycleState` | `amazon_efs/models/incorrect_file_system_life_cycle_state.py` |
| `InternalServerError` | `amazon_efs/models/internal_server_error.py` |

### client.mount_targets.delete_mount_target

- **Route**: `DELETE /2015-02-01/mount-targets/{MountTargetId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_mount_target(mount_target_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `mount_target_id`
- **Params**: `mount_target_id` — path `MountTargetId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteMountTargetErrorBody]`
- **Error**: `DeleteMountTargetErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequest` [400] · `MountTargetNotFound` [404] · `InternalServerError` [500] · `DependencyTimeout` [504] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteMountTargetErrorBody` | `amazon_efs/errors/delete_mount_target_error.py` |
| `BadRequest` | `amazon_efs/models/bad_request.py` |
| `MountTargetNotFound` | `amazon_efs/models/mount_target_not_found.py` |
| `InternalServerError` | `amazon_efs/models/internal_server_error.py` |
| `DependencyTimeout` | `amazon_efs/models/dependency_timeout.py` |

### client.mount_targets.describe_mount_targets

- **Route**: `GET /2015-02-01/mount-targets`
- **Auth**: `sigv4`
- **Signature**: `def describe_mount_targets(*, max_items: int | None = None, marker: str | None = None, file_system_id: str | None = None, mount_target_id: str | None = None, access_point_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_items` — query `MaxItems` · `marker` — query `Marker` · `file_system_id` — query `FileSystemId` · `mount_target_id` — query `MountTargetId` · `access_point_id` — query `AccessPointId`
- **Returns (parsed)**: `DescribeMountTargetsResponse`
- **Returns (raw)**: `ApiResult[DescribeMountTargetsResponse, DescribeMountTargetsErrorBody]`
- **Error**: `DescribeMountTargetsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequest` [400] · `AccessPointNotFound` [404] · `InternalServerError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeMountTargetsResponse` | `amazon_efs/models/describe_mount_targets_response.py` |
| `DescribeMountTargetsErrorBody` | `amazon_efs/errors/describe_mount_targets_error.py` |
| `BadRequest` | `amazon_efs/models/bad_request.py` |
| `AccessPointNotFound` | `amazon_efs/models/access_point_not_found.py` |
| `InternalServerError` | `amazon_efs/models/internal_server_error.py` |

