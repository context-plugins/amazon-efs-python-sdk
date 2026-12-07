<!-- Generated file — do not edit; regenerated with the SDK. -->

# Policy — operations

Accessor: `client.policy` · Source: `amazon_efs/apis/policy.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.policy.delete_file_system_policy

- **Route**: `DELETE /2015-02-01/file-systems/{FileSystemId}/policy`
- **Auth**: `sigv4`
- **Signature**: `def delete_file_system_policy(file_system_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `file_system_id`
- **Params**: `file_system_id` — path `FileSystemId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteFileSystemPolicyErrorBody]`
- **Error**: `DeleteFileSystemPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequest` [400] · `FileSystemNotFound` [404] · `IncorrectFileSystemLifeCycleState` [409] · `InternalServerError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteFileSystemPolicyErrorBody` | `amazon_efs/errors/delete_file_system_policy_error.py` |
| `BadRequest` | `amazon_efs/models/bad_request.py` |
| `FileSystemNotFound` | `amazon_efs/models/file_system_not_found.py` |
| `IncorrectFileSystemLifeCycleState` | `amazon_efs/models/incorrect_file_system_life_cycle_state.py` |
| `InternalServerError` | `amazon_efs/models/internal_server_error.py` |

### client.policy.describe_file_system_policy

- **Route**: `GET /2015-02-01/file-systems/{FileSystemId}/policy`
- **Auth**: `sigv4`
- **Signature**: `def describe_file_system_policy(file_system_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `file_system_id`
- **Params**: `file_system_id` — path `FileSystemId`
- **Returns (parsed)**: `FileSystemPolicyDescription`
- **Returns (raw)**: `ApiResult[FileSystemPolicyDescription, DescribeFileSystemPolicyErrorBody]`
- **Error**: `DescribeFileSystemPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequest` [400] · `FileSystemNotFound` [404] · `InternalServerError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FileSystemPolicyDescription` | `amazon_efs/models/file_system_policy_description.py` |
| `DescribeFileSystemPolicyErrorBody` | `amazon_efs/errors/describe_file_system_policy_error.py` |
| `BadRequest` | `amazon_efs/models/bad_request.py` |
| `FileSystemNotFound` | `amazon_efs/models/file_system_not_found.py` |
| `InternalServerError` | `amazon_efs/models/internal_server_error.py` |

### client.policy.put_file_system_policy

- **Route**: `PUT /2015-02-01/file-systems/{FileSystemId}/policy`
- **Auth**: `sigv4`
- **Signature**: `def put_file_system_policy(file_system_id: str, *, body: FileSystemsPolicy201521Request | FileSystemsPolicy201521RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `file_system_id`
- **Params**: `file_system_id` — path `FileSystemId` · `body` — JSON body
- **Returns (parsed)**: `FileSystemPolicyDescription`
- **Returns (raw)**: `ApiResult[FileSystemPolicyDescription, PutFileSystemPolicyErrorBody]`
- **Error**: `PutFileSystemPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequest` [400] · `FileSystemNotFound` [404] · `IncorrectFileSystemLifeCycleState` [409] · `InternalServerError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FileSystemsPolicy201521Request` | `amazon_efs/models/file_systems_policy201521_request.py` |
| `FileSystemsPolicy201521RequestDict` | `amazon_efs/models/file_systems_policy201521_request.py` |
| `FileSystemPolicyDescription` | `amazon_efs/models/file_system_policy_description.py` |
| `PutFileSystemPolicyErrorBody` | `amazon_efs/errors/put_file_system_policy_error.py` |
| `BadRequest` | `amazon_efs/models/bad_request.py` |
| `FileSystemNotFound` | `amazon_efs/models/file_system_not_found.py` |
| `IncorrectFileSystemLifeCycleState` | `amazon_efs/models/incorrect_file_system_life_cycle_state.py` |
| `InternalServerError` | `amazon_efs/models/internal_server_error.py` |

