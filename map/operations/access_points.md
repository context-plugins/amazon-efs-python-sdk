<!-- Generated file — do not edit; regenerated with the SDK. -->

# AccessPoints — operations

Accessor: `client.access_points` · Source: `amazon_efs/apis/access_points.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.access_points.create_access_point

- **Route**: `POST /2015-02-01/access-points`
- **Auth**: `sigv4`
- **Signature**: `def create_access_point(*, body: AccessPoints201521Request | AccessPoints201521RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AccessPointDescription`
- **Returns (raw)**: `ApiResult[AccessPointDescription, CreateAccessPointErrorBody]`
- **Error**: `CreateAccessPointErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequest` [400] · `AccessPointLimitExceeded` [403] · `FileSystemNotFound` [404] · `AccessPointAlreadyExists` [409] · `ThrottlingException` [429] · `InternalServerError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AccessPoints201521Request` | `amazon_efs/models/access_points201521_request.py` |
| `AccessPoints201521RequestDict` | `amazon_efs/models/access_points201521_request.py` |
| `AccessPointDescription` | `amazon_efs/models/access_point_description.py` |
| `CreateAccessPointErrorBody` | `amazon_efs/errors/create_access_point_error.py` |
| `BadRequest` | `amazon_efs/models/bad_request.py` |
| `AccessPointLimitExceeded` | `amazon_efs/models/access_point_limit_exceeded.py` |
| `FileSystemNotFound` | `amazon_efs/models/file_system_not_found.py` |
| `AccessPointAlreadyExists` | `amazon_efs/models/access_point_already_exists.py` |
| `ThrottlingException` | `amazon_efs/models/throttling_exception.py` |
| `InternalServerError` | `amazon_efs/models/internal_server_error.py` |

### client.access_points.delete_access_point

- **Route**: `DELETE /2015-02-01/access-points/{AccessPointId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_access_point(access_point_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `access_point_id`
- **Params**: `access_point_id` — path `AccessPointId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteAccessPointErrorBody]`
- **Error**: `DeleteAccessPointErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequest` [400] · `AccessPointNotFound` [404] · `InternalServerError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAccessPointErrorBody` | `amazon_efs/errors/delete_access_point_error.py` |
| `BadRequest` | `amazon_efs/models/bad_request.py` |
| `AccessPointNotFound` | `amazon_efs/models/access_point_not_found.py` |
| `InternalServerError` | `amazon_efs/models/internal_server_error.py` |

### client.access_points.describe_access_points

- **Route**: `GET /2015-02-01/access-points`
- **Auth**: `sigv4`
- **Signature**: `def describe_access_points(*, max_results: int | None = None, next_token: str | None = None, access_point_id: str | None = None, file_system_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `MaxResults` · `next_token` — query `NextToken` · `access_point_id` — query `AccessPointId` · `file_system_id` — query `FileSystemId`
- **Returns (parsed)**: `DescribeAccessPointsResponse`
- **Returns (raw)**: `ApiResult[DescribeAccessPointsResponse, DescribeAccessPointsErrorBody]`
- **Error**: `DescribeAccessPointsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequest` [400] · `AccessPointNotFound` [404] · `InternalServerError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeAccessPointsResponse` | `amazon_efs/models/describe_access_points_response.py` |
| `DescribeAccessPointsErrorBody` | `amazon_efs/errors/describe_access_points_error.py` |
| `BadRequest` | `amazon_efs/models/bad_request.py` |
| `AccessPointNotFound` | `amazon_efs/models/access_point_not_found.py` |
| `InternalServerError` | `amazon_efs/models/internal_server_error.py` |

