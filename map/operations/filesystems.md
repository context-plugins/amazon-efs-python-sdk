<!-- Generated file — do not edit; regenerated with the SDK. -->

# Filesystems — operations

Accessor: `client.filesystems` · Source: `amazon_efs/apis/filesystems.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.filesystems.create_file_system

- **Route**: `POST /2015-02-01/file-systems`
- **Auth**: `sigv4`
- **Signature**: `def create_file_system(*, body: FileSystems201521Request | FileSystems201521RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `FileSystemDescription`
- **Returns (raw)**: `ApiResult[FileSystemDescription, CreateFileSystemErrorBody]`
- **Error**: `CreateFileSystemErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequest` [400] · `FileSystemLimitExceeded` [403] · `FileSystemAlreadyExists` [409] · `InternalServerError` [500] · `InsufficientThroughputCapacity` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FileSystems201521Request` | `amazon_efs/models/file_systems201521_request.py` |
| `FileSystems201521RequestDict` | `amazon_efs/models/file_systems201521_request.py` |
| `FileSystemDescription` | `amazon_efs/models/file_system_description.py` |
| `CreateFileSystemErrorBody` | `amazon_efs/errors/create_file_system_error.py` |
| `BadRequest` | `amazon_efs/models/bad_request.py` |
| `FileSystemLimitExceeded` | `amazon_efs/models/file_system_limit_exceeded.py` |
| `FileSystemAlreadyExists` | `amazon_efs/models/file_system_already_exists.py` |
| `InternalServerError` | `amazon_efs/models/internal_server_error.py` |
| `InsufficientThroughputCapacity` | `amazon_efs/models/insufficient_throughput_capacity.py` |

### client.filesystems.delete_file_system

- **Route**: `DELETE /2015-02-01/file-systems/{FileSystemId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_file_system(file_system_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `file_system_id`
- **Params**: `file_system_id` — path `FileSystemId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteFileSystemErrorBody]`
- **Error**: `DeleteFileSystemErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequest` [400] · `FileSystemNotFound` [404] · `FileSystemInUse` [409] · `InternalServerError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteFileSystemErrorBody` | `amazon_efs/errors/delete_file_system_error.py` |
| `BadRequest` | `amazon_efs/models/bad_request.py` |
| `FileSystemNotFound` | `amazon_efs/models/file_system_not_found.py` |
| `FileSystemInUse` | `amazon_efs/models/file_system_in_use.py` |
| `InternalServerError` | `amazon_efs/models/internal_server_error.py` |

### client.filesystems.describe_file_systems

- **Route**: `GET /2015-02-01/file-systems`
- **Auth**: `sigv4`
- **Signature**: `def describe_file_systems(*, max_items: int | None = None, marker: str | None = None, creation_token: str | None = None, file_system_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_items` — query `MaxItems` · `marker` — query `Marker` · `creation_token` — query `CreationToken` · `file_system_id` — query `FileSystemId`
- **Returns (parsed)**: `DescribeFileSystemsResponse`
- **Returns (raw)**: `ApiResult[DescribeFileSystemsResponse, DescribeFileSystemsErrorBody]`
- **Error**: `DescribeFileSystemsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequest` [400] · `FileSystemNotFound` [404] · `InternalServerError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeFileSystemsResponse` | `amazon_efs/models/describe_file_systems_response.py` |
| `DescribeFileSystemsErrorBody` | `amazon_efs/errors/describe_file_systems_error.py` |
| `BadRequest` | `amazon_efs/models/bad_request.py` |
| `FileSystemNotFound` | `amazon_efs/models/file_system_not_found.py` |
| `InternalServerError` | `amazon_efs/models/internal_server_error.py` |

### client.filesystems.describe_replication_configurations

- **Route**: `GET /2015-02-01/file-systems/replication-configurations`
- **Auth**: `sigv4`
- **Signature**: `def describe_replication_configurations(*, file_system_id: str | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `file_system_id` — query `FileSystemId` · `next_token` — query `NextToken` · `max_results` — query `MaxResults`
- **Returns (parsed)**: `DescribeReplicationConfigurationsResponse`
- **Returns (raw)**: `ApiResult[DescribeReplicationConfigurationsResponse, DescribeReplicationConfigurationsErrorBody]`
- **Error**: `DescribeReplicationConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequest` [400] · `FileSystemNotFound` [404] · `InternalServerError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeReplicationConfigurationsResponse` | `amazon_efs/models/describe_replication_configurations_response.py` |
| `DescribeReplicationConfigurationsErrorBody` | `amazon_efs/errors/describe_replication_configurations_error.py` |
| `BadRequest` | `amazon_efs/models/bad_request.py` |
| `FileSystemNotFound` | `amazon_efs/models/file_system_not_found.py` |
| `InternalServerError` | `amazon_efs/models/internal_server_error.py` |

### client.filesystems.update_file_system

- **Route**: `PUT /2015-02-01/file-systems/{FileSystemId}`
- **Auth**: `sigv4`
- **Signature**: `def update_file_system(file_system_id: str, *, body: FileSystems201521RequestUpdateFileSystem | FileSystems201521RequestUpdateFileSystemDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `file_system_id`
- **Params**: `file_system_id` — path `FileSystemId` · `body` — JSON body
- **Returns (parsed)**: `FileSystemDescription`
- **Returns (raw)**: `ApiResult[FileSystemDescription, UpdateFileSystemErrorBody]`
- **Error**: `UpdateFileSystemErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequest` [400] · `FileSystemNotFound` [404] · `IncorrectFileSystemLifeCycleState` [409] · `TooManyRequests` [429] · `InternalServerError` [500] · `InsufficientThroughputCapacity` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FileSystems201521RequestUpdateFileSystem` | `amazon_efs/models/file_systems201521_request_update_file_system.py` |
| `FileSystems201521RequestUpdateFileSystemDict` | `amazon_efs/models/file_systems201521_request_update_file_system.py` |
| `FileSystemDescription` | `amazon_efs/models/file_system_description.py` |
| `UpdateFileSystemErrorBody` | `amazon_efs/errors/update_file_system_error.py` |
| `BadRequest` | `amazon_efs/models/bad_request.py` |
| `FileSystemNotFound` | `amazon_efs/models/file_system_not_found.py` |
| `IncorrectFileSystemLifeCycleState` | `amazon_efs/models/incorrect_file_system_life_cycle_state.py` |
| `TooManyRequests` | `amazon_efs/models/too_many_requests.py` |
| `InternalServerError` | `amazon_efs/models/internal_server_error.py` |
| `InsufficientThroughputCapacity` | `amazon_efs/models/insufficient_throughput_capacity.py` |

