<!-- Generated file — do not edit; regenerated with the SDK. -->

# ResourceTags — operations

Accessor: `client.resource_tags` · Source: `amazon_efs/apis/resource_tags.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.resource_tags.list_tags_for_resource

- **Route**: `GET /2015-02-01/resource-tags/{ResourceId}`
- **Auth**: `sigv4`
- **Signature**: `def list_tags_for_resource(resource_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_id`
- **Params**: `resource_id` — path `ResourceId` · `max_results` — query `MaxResults` · `next_token` — query `NextToken`
- **Returns (parsed)**: `ListTagsForResourceResponse`
- **Returns (raw)**: `ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequest` [400] · `AccessPointNotFound` [404] · `InternalServerError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTagsForResourceResponse` | `amazon_efs/models/list_tags_for_resource_response.py` |
| `ListTagsForResourceErrorBody` | `amazon_efs/errors/list_tags_for_resource_error.py` |
| `BadRequest` | `amazon_efs/models/bad_request.py` |
| `AccessPointNotFound` | `amazon_efs/models/access_point_not_found.py` |
| `InternalServerError` | `amazon_efs/models/internal_server_error.py` |

### client.resource_tags.tag_resource

- **Route**: `POST /2015-02-01/resource-tags/{ResourceId}`
- **Auth**: `sigv4`
- **Signature**: `def tag_resource(resource_id: str, *, body: ResourceTags201521Request | ResourceTags201521RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_id`
- **Params**: `resource_id` — path `ResourceId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequest` [400] · `AccessPointNotFound` [404] · `InternalServerError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceTags201521Request` | `amazon_efs/models/resource_tags201521_request.py` |
| `ResourceTags201521RequestDict` | `amazon_efs/models/resource_tags201521_request.py` |
| `TagResourceErrorBody` | `amazon_efs/errors/tag_resource_error.py` |
| `BadRequest` | `amazon_efs/models/bad_request.py` |
| `AccessPointNotFound` | `amazon_efs/models/access_point_not_found.py` |
| `InternalServerError` | `amazon_efs/models/internal_server_error.py` |

### client.resource_tags.untag_resource

- **Route**: `DELETE /2015-02-01/resource-tags/{ResourceId}`
- **Auth**: `sigv4`
- **Signature**: `def untag_resource(resource_id: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_id`, `tag_keys`
- **Params**: `resource_id` — path `ResourceId` · `tag_keys` — query `tagKeys`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequest` [400] · `AccessPointNotFound` [404] · `InternalServerError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UntagResourceErrorBody` | `amazon_efs/errors/untag_resource_error.py` |
| `BadRequest` | `amazon_efs/models/bad_request.py` |
| `AccessPointNotFound` | `amazon_efs/models/access_point_not_found.py` |
| `InternalServerError` | `amazon_efs/models/internal_server_error.py` |

