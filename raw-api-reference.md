# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonEfsClient](amazon_efs/client.py)

## AccessPoints

> Source: [AccessPoints](amazon_efs/apis/access_points.py)

<details>
<summary><code>def create_access_point(*, body: AccessPoints201521Request | AccessPoints201521RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AccessPointDescription, CreateAccessPointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an EFS access point. An access point is an application-specific view into an EFS file system that applies an operating system user and group, and a file system path, to any file system request made through the access point. The operating system user and group override any identity information provided by the NFS client. The file system path is exposed as the access point's root directory. Applications using the access point can only access data in the application's own directory and any subdirectories. A file system can have a maximum of 10,000 access points unless you request an increase. To learn more, see Mounting a file system using EFS access points. If multiple requests to create access points on the same file system are sent in quick succession, and the file system is near the limit of access points, you may experience a throttling response for these requests. This is to ensure that the file system does not exceed the stated access point limit. This operation requires permissions for the elasticfilesystem:CreateAccessPoint action. Access points can be tagged on creation. If tags are specified in the creation action, IAM performs additional authorization on the elasti

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_points.with_raw_response.create_access_point()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AccessPointDescription
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAccessPointErrorBody
```

**Async**

```python
result = await async_client.access_points.with_raw_response.create_access_point()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AccessPointDescription
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAccessPointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AccessPoints201521Request](amazon_efs/models/access_points201521_request.py) \| [AccessPoints201521RequestDict](amazon_efs/models/access_points201521_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_efs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_efs/core/results.py)&#91;[AccessPointDescription](amazon_efs/models/access_point_description.py), [CreateAccessPointErrorBody](amazon_efs/errors/create_access_point_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AccessPointDescription](amazon_efs/models/access_point_description.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateAccessPointErrorBody](amazon_efs/errors/create_access_point_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequest](amazon_efs/models/bad_request.py)</code> |
| 403 | <code>[AccessPointLimitExceeded](amazon_efs/models/access_point_limit_exceeded.py)</code> |
| 404 | <code>[FileSystemNotFound](amazon_efs/models/file_system_not_found.py)</code> |
| 409 | <code>[AccessPointAlreadyExists](amazon_efs/models/access_point_already_exists.py)</code> |
| 429 | <code>[ThrottlingException](amazon_efs/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerError](amazon_efs/models/internal_server_error.py)</code> |
| anything unmapped | <code>[RawError](amazon_efs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_access_point(access_point_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteAccessPointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified access point. After deletion is complete, new clients can no longer connect to the access points. Clients connected to the access point at the time of deletion will continue to function until they terminate their connection. This operation requires permissions for the elasticfilesystem:DeleteAccessPoint action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_points.with_raw_response.delete_access_point("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccessPointErrorBody
```

**Async**

```python
result = await async_client.access_points.with_raw_response.delete_access_point("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccessPointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>access_point_id</code> | <code>str</code> | The ID of the access point that you want to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_efs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_efs/core/results.py)&#91;str, [DeleteAccessPointErrorBody](amazon_efs/errors/delete_access_point_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteAccessPointErrorBody](amazon_efs/errors/delete_access_point_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequest](amazon_efs/models/bad_request.py)</code> |
| 404 | <code>[AccessPointNotFound](amazon_efs/models/access_point_not_found.py)</code> |
| 500 | <code>[InternalServerError](amazon_efs/models/internal_server_error.py)</code> |
| anything unmapped | <code>[RawError](amazon_efs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_access_points(*, max_results: int | None = None, next_token: str | None = None, access_point_id: str | None = None, file_system_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeAccessPointsResponse, DescribeAccessPointsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the description of a specific Amazon EFS access point if the AccessPointId is provided. If you provide an EFS FileSystemId, it returns descriptions of all access points for that file system. You can provide either an AccessPointId or a FileSystemId in the request, but not both. This operation requires permissions for the elasticfilesystem:DescribeAccessPoints action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_points.with_raw_response.describe_access_points()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeAccessPointsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAccessPointsErrorBody
```

**Async**

```python
result = await async_client.access_points.with_raw_response.describe_access_points()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeAccessPointsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAccessPointsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | (Optional) When retrieving all access points for a file system, you can optionally specify the MaxItems parameter to limit the number of objects returned in a response. The default value is 100.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | NextToken is present if the response is paginated. You can use NextMarker in the subsequent request to fetch the next page of access point descriptions.<br>**Default**: <code>None</code> |
| <code>access_point_id</code> | <code>str \| None</code> | (Optional) Specifies an EFS access point to describe in the response; mutually exclusive with FileSystemId.<br>**Default**: <code>None</code> |
| <code>file_system_id</code> | <code>str \| None</code> | (Optional) If you provide a FileSystemId, EFS returns all access points for that file system; mutually exclusive with AccessPointId.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_efs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_efs/core/results.py)&#91;[DescribeAccessPointsResponse](amazon_efs/models/describe_access_points_response.py), [DescribeAccessPointsErrorBody](amazon_efs/errors/describe_access_points_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeAccessPointsResponse](amazon_efs/models/describe_access_points_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeAccessPointsErrorBody](amazon_efs/errors/describe_access_points_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequest](amazon_efs/models/bad_request.py)</code> |
| 404 | <code>[AccessPointNotFound](amazon_efs/models/access_point_not_found.py)</code> |
| 500 | <code>[InternalServerError](amazon_efs/models/internal_server_error.py)</code> |
| anything unmapped | <code>[RawError](amazon_efs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Filesystems

> Source: [Filesystems](amazon_efs/apis/filesystems.py)

<details>
<summary><code>def create_file_system(*, body: FileSystems201521Request | FileSystems201521RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[FileSystemDescription, CreateFileSystemErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new, empty file system. The operation requires a creation token in the request that Amazon EFS uses to ensure idempotent creation (calling the operation with same creation token has no effect). If a file system does not currently exist that is owned by the caller's Amazon Web Services account with the specified creation token, this operation does the following: Creates a new, empty file system. The file system will have an Amazon EFS assigned ID, and an initial lifecycle state creating. Returns with the description of the created file system. Otherwise, this operation returns a FileSystemAlreadyExists error with the ID of the existing file system. For basic use cases, you can use a randomly generated UUID for the creation token. The idempotent operation allows you to retry a CreateFileSystem call without risk of creating an extra file system. This can happen when an initial call fails in a way that leaves it uncertain whether or not a file system was actually created. An example might be that a transport level timeout occurred or your connection was reset. As long as you use the same creation token, if the initial call had succeeded in creating a file system, the client c

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.filesystems.with_raw_response.create_file_system()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FileSystemDescription
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFileSystemErrorBody
```

**Async**

```python
result = await async_client.filesystems.with_raw_response.create_file_system()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FileSystemDescription
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFileSystemErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FileSystems201521Request](amazon_efs/models/file_systems201521_request.py) \| [FileSystems201521RequestDict](amazon_efs/models/file_systems201521_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_efs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_efs/core/results.py)&#91;[FileSystemDescription](amazon_efs/models/file_system_description.py), [CreateFileSystemErrorBody](amazon_efs/errors/create_file_system_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[FileSystemDescription](amazon_efs/models/file_system_description.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateFileSystemErrorBody](amazon_efs/errors/create_file_system_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequest](amazon_efs/models/bad_request.py)</code> |
| 403 | <code>[FileSystemLimitExceeded](amazon_efs/models/file_system_limit_exceeded.py)</code> |
| 409 | <code>[FileSystemAlreadyExists](amazon_efs/models/file_system_already_exists.py)</code> |
| 500 | <code>[InternalServerError](amazon_efs/models/internal_server_error.py)</code> |
| 503 | <code>[InsufficientThroughputCapacity](amazon_efs/models/insufficient_throughput_capacity.py)</code> |
| anything unmapped | <code>[RawError](amazon_efs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_file_system(file_system_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteFileSystemErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a file system, permanently severing access to its contents. Upon return, the file system no longer exists and you can't access any contents of the deleted file system. You need to manually delete mount targets attached to a file system before you can delete an EFS file system. This step is performed for you when you use the Amazon Web Services console to delete a file system. You cannot delete a file system that is part of an EFS replication configuration. You need to delete the replication configuration first. You can't delete a file system that is in use. That is, if the file system has any mount targets, you must first delete them. For more information, see DescribeMountTargets and DeleteMountTarget. The DeleteFileSystem call returns while the file system state is still deleting. You can check the file system deletion status by calling the DescribeFileSystems operation, which returns a list of file systems in your account. If you pass file system ID or creation token for the deleted file system, the DescribeFileSystems returns a 404 FileSystemNotFound error. This operation requires permissions for the elasticfilesystem:DeleteFileSystem action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.filesystems.with_raw_response.delete_file_system("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFileSystemErrorBody
```

**Async**

```python
result = await async_client.filesystems.with_raw_response.delete_file_system("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFileSystemErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>file_system_id</code> | <code>str</code> | The ID of the file system you want to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_efs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_efs/core/results.py)&#91;str, [DeleteFileSystemErrorBody](amazon_efs/errors/delete_file_system_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteFileSystemErrorBody](amazon_efs/errors/delete_file_system_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequest](amazon_efs/models/bad_request.py)</code> |
| 404 | <code>[FileSystemNotFound](amazon_efs/models/file_system_not_found.py)</code> |
| 409 | <code>[FileSystemInUse](amazon_efs/models/file_system_in_use.py)</code> |
| 500 | <code>[InternalServerError](amazon_efs/models/internal_server_error.py)</code> |
| anything unmapped | <code>[RawError](amazon_efs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_file_systems(*, max_items: int | None = None, marker: str | None = None, creation_token: str | None = None, file_system_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeFileSystemsResponse, DescribeFileSystemsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the description of a specific Amazon EFS file system if either the file system CreationToken or the FileSystemId is provided. Otherwise, it returns descriptions of all file systems owned by the caller's Amazon Web Services account in the Amazon Web Services Region of the endpoint that you're calling. When retrieving all file system descriptions, you can optionally specify the MaxItems parameter to limit the number of descriptions in a response. This number is automatically set to 100. If more file system descriptions remain, Amazon EFS returns a NextMarker, an opaque token, in the response. In this case, you should send a subsequent request with the Marker request parameter set to the value of NextMarker. To retrieve a list of your file system descriptions, this operation is used in an iterative process, where DescribeFileSystems is called first without the Marker and then the operation continues to call it with the Marker parameter set to the value of the NextMarker from the previous response until the response has no NextMarker. The order of file systems returned in the response of one DescribeFileSystems call and the order of file systems returned across the responses of

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.filesystems.with_raw_response.describe_file_systems()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeFileSystemsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFileSystemsErrorBody
```

**Async**

```python
result = await async_client.filesystems.with_raw_response.describe_file_systems()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeFileSystemsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFileSystemsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_items</code> | <code>int \| None</code> | (Optional) Specifies the maximum number of file systems to return in the response (integer). This number is automatically set to 100. The response is paginated at 100 per page if you have more than 100 file systems.<br>**Default**: <code>None</code> |
| <code>marker</code> | <code>str \| None</code> | (Optional) Opaque pagination token returned from a previous DescribeFileSystems operation (String). If present, specifies to continue the list from where the returning call had left off.<br>**Default**: <code>None</code> |
| <code>creation_token</code> | <code>str \| None</code> | (Optional) Restricts the list to the file system with this creation token (String). You specify a creation token when you create an Amazon EFS file system.<br>**Default**: <code>None</code> |
| <code>file_system_id</code> | <code>str \| None</code> | (Optional) ID of the file system whose description you want to retrieve (String).<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_efs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_efs/core/results.py)&#91;[DescribeFileSystemsResponse](amazon_efs/models/describe_file_systems_response.py), [DescribeFileSystemsErrorBody](amazon_efs/errors/describe_file_systems_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeFileSystemsResponse](amazon_efs/models/describe_file_systems_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeFileSystemsErrorBody](amazon_efs/errors/describe_file_systems_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequest](amazon_efs/models/bad_request.py)</code> |
| 404 | <code>[FileSystemNotFound](amazon_efs/models/file_system_not_found.py)</code> |
| 500 | <code>[InternalServerError](amazon_efs/models/internal_server_error.py)</code> |
| anything unmapped | <code>[RawError](amazon_efs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_replication_configurations(*, file_system_id: str | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeReplicationConfigurationsResponse, DescribeReplicationConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the replication configuration for a specific file system. If a file system is not specified, all of the replication configurations for the Amazon Web Services account in an Amazon Web Services Region are retrieved.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.filesystems.with_raw_response.describe_replication_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeReplicationConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplicationConfigurationsErrorBody
```

**Async**

```python
result = await async_client.filesystems.with_raw_response.describe_replication_configurations()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeReplicationConfigurationsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplicationConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>file_system_id</code> | <code>str \| None</code> | You can retrieve the replication configuration for a specific file system by providing its file system ID. For cross-account,cross-region replication, an account can only describe the replication configuration for a file system in its own Region.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | NextToken is present if the response is paginated. You can use NextToken in a subsequent request to fetch the next page of output.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | (Optional) To limit the number of objects returned in a response, you can specify the MaxItems parameter. The default value is 100.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_efs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_efs/core/results.py)&#91;[DescribeReplicationConfigurationsResponse](amazon_efs/models/describe_replication_configurations_response.py), [DescribeReplicationConfigurationsErrorBody](amazon_efs/errors/describe_replication_configurations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeReplicationConfigurationsResponse](amazon_efs/models/describe_replication_configurations_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeReplicationConfigurationsErrorBody](amazon_efs/errors/describe_replication_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequest](amazon_efs/models/bad_request.py)</code> |
| 404 | <code>[FileSystemNotFound](amazon_efs/models/file_system_not_found.py)</code> |
| 500 | <code>[InternalServerError](amazon_efs/models/internal_server_error.py)</code> |
| anything unmapped | <code>[RawError](amazon_efs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_file_system(file_system_id: str, *, body: FileSystems201521RequestUpdateFileSystem | FileSystems201521RequestUpdateFileSystemDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[FileSystemDescription, UpdateFileSystemErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the throughput mode or the amount of provisioned throughput of an existing file system.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.filesystems.with_raw_response.update_file_system("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FileSystemDescription
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFileSystemErrorBody
```

**Async**

```python
result = await async_client.filesystems.with_raw_response.update_file_system("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FileSystemDescription
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFileSystemErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>file_system_id</code> | <code>str</code> | The ID of the file system that you want to update. |
| <code>body</code> | <code>[FileSystems201521RequestUpdateFileSystem](amazon_efs/models/file_systems201521_request_update_file_system.py) \| [FileSystems201521RequestUpdateFileSystemDict](amazon_efs/models/file_systems201521_request_update_file_system.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_efs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_efs/core/results.py)&#91;[FileSystemDescription](amazon_efs/models/file_system_description.py), [UpdateFileSystemErrorBody](amazon_efs/errors/update_file_system_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[FileSystemDescription](amazon_efs/models/file_system_description.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateFileSystemErrorBody](amazon_efs/errors/update_file_system_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequest](amazon_efs/models/bad_request.py)</code> |
| 404 | <code>[FileSystemNotFound](amazon_efs/models/file_system_not_found.py)</code> |
| 409 | <code>[IncorrectFileSystemLifeCycleState](amazon_efs/models/incorrect_file_system_life_cycle_state.py)</code> |
| 429 | <code>[TooManyRequests](amazon_efs/models/too_many_requests.py)</code> |
| 500 | <code>[InternalServerError](amazon_efs/models/internal_server_error.py)</code> |
| 503 | <code>[InsufficientThroughputCapacity](amazon_efs/models/insufficient_throughput_capacity.py)</code> |
| anything unmapped | <code>[RawError](amazon_efs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## MountTargets

> Source: [MountTargets](amazon_efs/apis/mount_targets.py)

<details>
<summary><code>def create_mount_target(*, body: MountTargets201521Request | MountTargets201521RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[MountTargetDescription, CreateMountTargetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a mount target for a file system. You can then mount the file system on EC2 instances by using the mount target. You can create one mount target in each Availability Zone in your VPC. All EC2 instances in a VPC within a given Availability Zone share a single mount target for a given file system. If you have multiple subnets in an Availability Zone, you create a mount target in one of the subnets. EC2 instances do not need to be in the same subnet as the mount target in order to access their file system. You can create only one mount target for a One Zone file system. You must create that mount target in the same Availability Zone in which the file system is located. Use the AvailabilityZoneName and AvailabiltyZoneId properties in the DescribeFileSystems response object to get this information. Use the subnetId associated with the file system's Availability Zone when creating the mount target. For more information, see Amazon EFS: How it Works. To create a mount target for a file system, the file system's lifecycle state must be available. For more information, see DescribeFileSystems. In the request, provide the following: The file system ID for which you are creating the m

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mount_targets.with_raw_response.create_mount_target(
    body=MountTargets201521Request(file_system_id="fs-01234567", subnet_id="subnet-1234abcd")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MountTargetDescription
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMountTargetErrorBody
```

**Async**

```python
result = await async_client.mount_targets.with_raw_response.create_mount_target(
    body=MountTargets201521Request(file_system_id="fs-01234567", subnet_id="subnet-1234abcd")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type MountTargetDescription
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMountTargetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[MountTargets201521Request](amazon_efs/models/mount_targets201521_request.py) \| [MountTargets201521RequestDict](amazon_efs/models/mount_targets201521_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_efs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_efs/core/results.py)&#91;[MountTargetDescription](amazon_efs/models/mount_target_description.py), [CreateMountTargetErrorBody](amazon_efs/errors/create_mount_target_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[MountTargetDescription](amazon_efs/models/mount_target_description.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateMountTargetErrorBody](amazon_efs/errors/create_mount_target_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[AvailabilityZonesMismatch](amazon_efs/models/availability_zones_mismatch.py)</code> |
| 404 | <code>[FileSystemNotFound](amazon_efs/models/file_system_not_found.py)</code> |
| 409 | <code>[IncorrectFileSystemLifeCycleState](amazon_efs/models/incorrect_file_system_life_cycle_state.py)</code> |
| 500 | <code>[InternalServerError](amazon_efs/models/internal_server_error.py)</code> |
| anything unmapped | <code>[RawError](amazon_efs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_mount_target(mount_target_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteMountTargetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified mount target. This operation forcibly breaks any mounts of the file system by using the mount target that is being deleted, which might disrupt instances or applications using those mounts. To avoid applications getting cut off abruptly, you might consider unmounting any mounts of the mount target, if feasible. The operation also deletes the associated network interface. Uncommitted writes might be lost, but breaking a mount target using this operation does not corrupt the file system itself. The file system you created remains. You can mount an EC2 instance in your VPC by using another mount target. This operation requires permissions for the following action on the file system: elasticfilesystem:DeleteMountTarget The DeleteMountTarget call returns while the mount target state is still deleting. You can check the mount target deletion by calling the DescribeMountTargets operation, which returns a list of mount target descriptions for the given file system. The operation also requires permissions for the following Amazon EC2 action on the mount target's network interface: ec2:DeleteNetworkInterface

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mount_targets.with_raw_response.delete_mount_target("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMountTargetErrorBody
```

**Async**

```python
result = await async_client.mount_targets.with_raw_response.delete_mount_target("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteMountTargetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>mount_target_id</code> | <code>str</code> | The ID of the mount target to delete (String). |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_efs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_efs/core/results.py)&#91;str, [DeleteMountTargetErrorBody](amazon_efs/errors/delete_mount_target_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteMountTargetErrorBody](amazon_efs/errors/delete_mount_target_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequest](amazon_efs/models/bad_request.py)</code> |
| 404 | <code>[MountTargetNotFound](amazon_efs/models/mount_target_not_found.py)</code> |
| 500 | <code>[InternalServerError](amazon_efs/models/internal_server_error.py)</code> |
| 504 | <code>[DependencyTimeout](amazon_efs/models/dependency_timeout.py)</code> |
| anything unmapped | <code>[RawError](amazon_efs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_mount_targets(*, max_items: int | None = None, marker: str | None = None, file_system_id: str | None = None, mount_target_id: str | None = None, access_point_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeMountTargetsResponse, DescribeMountTargetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the descriptions of all the current mount targets, or a specific mount target, for a file system. When requesting all of the current mount targets, the order of mount targets returned in the response is unspecified. This operation requires permissions for the elasticfilesystem:DescribeMountTargets action, on either the file system ID that you specify in FileSystemId, or on the file system of the mount target that you specify in MountTargetId.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mount_targets.with_raw_response.describe_mount_targets()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeMountTargetsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMountTargetsErrorBody
```

**Async**

```python
result = await async_client.mount_targets.with_raw_response.describe_mount_targets()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeMountTargetsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMountTargetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_items</code> | <code>int \| None</code> | (Optional) Maximum number of mount targets to return in the response. Currently, this number is automatically set to 10, and other values are ignored. The response is paginated at 100 per page if you have more than 100 mount targets.<br>**Default**: <code>None</code> |
| <code>marker</code> | <code>str \| None</code> | (Optional) Opaque pagination token returned from a previous DescribeMountTargets operation (String). If present, it specifies to continue the list from where the previous returning call left off.<br>**Default**: <code>None</code> |
| <code>file_system_id</code> | <code>str \| None</code> | (Optional) ID of the file system whose mount targets you want to list (String). It must be included in your request if an AccessPointId or MountTargetId is not included. Accepts either a file system ID or ARN as input.<br>**Default**: <code>None</code> |
| <code>mount_target_id</code> | <code>str \| None</code> | (Optional) ID of the mount target that you want to have described (String). It must be included in your request if FileSystemId is not included. Accepts either a mount target ID or ARN as input.<br>**Default**: <code>None</code> |
| <code>access_point_id</code> | <code>str \| None</code> | (Optional) The ID of the access point whose mount targets that you want to list. It must be included in your request if a FileSystemId or MountTargetId is not included in your request. Accepts either an access point ID or ARN as input.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_efs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_efs/core/results.py)&#91;[DescribeMountTargetsResponse](amazon_efs/models/describe_mount_targets_response.py), [DescribeMountTargetsErrorBody](amazon_efs/errors/describe_mount_targets_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeMountTargetsResponse](amazon_efs/models/describe_mount_targets_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeMountTargetsErrorBody](amazon_efs/errors/describe_mount_targets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequest](amazon_efs/models/bad_request.py)</code> |
| 404 | <code>[AccessPointNotFound](amazon_efs/models/access_point_not_found.py)</code> |
| 500 | <code>[InternalServerError](amazon_efs/models/internal_server_error.py)</code> |
| anything unmapped | <code>[RawError](amazon_efs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_efs/apis/operations.py)

<details>
<summary><code>def create_replication_configuration(source_file_system_id: str, *, body: FileSystemsReplicationConfiguration201521Request | FileSystemsReplicationConfiguration201521RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ReplicationConfigurationDescription, CreateReplicationConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a replication conﬁguration to either a new or existing EFS file system. For more information, see Amazon EFS replication in the Amazon EFS User Guide. The replication configuration specifies the following: Source file system – The EFS file system that you want to replicate. Destination file system – The destination file system to which the source file system is replicated. There can only be one destination file system in a replication configuration. A file system can be part of only one replication configuration. The destination parameters for the replication configuration depend on whether you are replicating to a new file system or to an existing file system, and if you are replicating across Amazon Web Services accounts. See DestinationToCreate for more information. This operation requires permissions for the elasticfilesystem:CreateReplicationConfiguration action. Additionally, other permissions are required depending on how you are replicating file systems. For more information, see Required permissions for replication in the Amazon EFS User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_replication_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ReplicationConfigurationDescription
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateReplicationConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_replication_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ReplicationConfigurationDescription
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateReplicationConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>source_file_system_id</code> | <code>str</code> | Specifies the Amazon EFS file system that you want to replicate. This file system cannot already be a source or destination file system in another replication configuration. |
| <code>body</code> | <code>[FileSystemsReplicationConfiguration201521Request](amazon_efs/models/file_systems_replication_configuration201521_request.py) \| [FileSystemsReplicationConfiguration201521RequestDict](amazon_efs/models/file_systems_replication_configuration201521_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_efs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_efs/core/results.py)&#91;[ReplicationConfigurationDescription](amazon_efs/models/replication_configuration_description.py), [CreateReplicationConfigurationErrorBody](amazon_efs/errors/create_replication_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ReplicationConfigurationDescription](amazon_efs/models/replication_configuration_description.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateReplicationConfigurationErrorBody](amazon_efs/errors/create_replication_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequest](amazon_efs/models/bad_request.py)</code> |
| 403 | <code>[FileSystemLimitExceeded](amazon_efs/models/file_system_limit_exceeded.py)</code> |
| 404 | <code>[FileSystemNotFound](amazon_efs/models/file_system_not_found.py)</code> |
| 409 | <code>[ConflictException](amazon_efs/models/conflict_exception.py)</code> |
| 500 | <code>[InternalServerError](amazon_efs/models/internal_server_error.py)</code> |
| 503 | <code>[InsufficientThroughputCapacity](amazon_efs/models/insufficient_throughput_capacity.py)</code> |
| anything unmapped | <code>[RawError](amazon_efs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_tags(file_system_id: str, *, body: CreateTags201521Request | CreateTags201521RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, CreateTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

DEPRECATED - CreateTags is deprecated and not maintained. To create tags for EFS resources, use the API action. Creates or overwrites tags associated with a file system. Each tag is a key-value pair. If a tag key specified in the request already exists on the file system, this operation overwrites its value with the value provided in the request. If you add the Name tag to your file system, Amazon EFS returns it in the response to the DescribeFileSystems operation. This operation requires permission for the elasticfilesystem:CreateTags action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_tags(
    "some example string", body=CreateTags201521Request(tags=[TagModel(key="Name", value="MyFileSystem")])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTagsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_tags(
    "some example string", body=CreateTags201521Request(tags=[TagModel(key="Name", value="MyFileSystem")])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>file_system_id</code> | <code>str</code> | The ID of the file system whose tags you want to modify (String). This operation modifies the tags only, not the file system. |
| <code>body</code> | <code>[CreateTags201521Request](amazon_efs/models/create_tags201521_request.py) \| [CreateTags201521RequestDict](amazon_efs/models/create_tags201521_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_efs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_efs/core/results.py)&#91;str, [CreateTagsErrorBody](amazon_efs/errors/create_tags_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[CreateTagsErrorBody](amazon_efs/errors/create_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequest](amazon_efs/models/bad_request.py)</code> |
| 404 | <code>[FileSystemNotFound](amazon_efs/models/file_system_not_found.py)</code> |
| 500 | <code>[InternalServerError](amazon_efs/models/internal_server_error.py)</code> |
| anything unmapped | <code>[RawError](amazon_efs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_replication_configuration(source_file_system_id: str, *, deletion_mode: DeletionModeOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteReplicationConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a replication configuration. Deleting a replication configuration ends the replication process. After a replication configuration is deleted, the destination file system becomes Writeable and its replication overwrite protection is re-enabled. For more information, see Delete a replication configuration. This operation requires permissions for the elasticfilesystem:DeleteReplicationConfiguration action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_replication_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteReplicationConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_replication_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteReplicationConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>source_file_system_id</code> | <code>str</code> | The ID of the source file system in the replication configuration. |
| <code>deletion_mode</code> | <code>[DeletionModeOrStr](amazon_efs/models/enums/deletion_mode.py) \| None</code> | When replicating across Amazon Web Services accounts or across Amazon Web Services Regions, Amazon EFS deletes the replication configuration from both the source and destination account or Region (ALL_CONFIGURATIONS) by default. If there's a configuration or permissions issue that prevents Amazon EFS from deleting the replication configuration from both sides, you can use the LOCAL_CONFIGURATION_ONLY mode to delete the replication configuration from only the local side (the account or Region from which the delete is performed). Only use the LOCAL_CONFIGURATION_ONLY mode in the case that Amazon<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_efs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_efs/core/results.py)&#91;str, [DeleteReplicationConfigurationErrorBody](amazon_efs/errors/delete_replication_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteReplicationConfigurationErrorBody](amazon_efs/errors/delete_replication_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequest](amazon_efs/models/bad_request.py)</code> |
| 404 | <code>[FileSystemNotFound](amazon_efs/models/file_system_not_found.py)</code> |
| 500 | <code>[InternalServerError](amazon_efs/models/internal_server_error.py)</code> |
| anything unmapped | <code>[RawError](amazon_efs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_tags(file_system_id: str, *, body: DeleteTags201521Request | DeleteTags201521RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

DEPRECATED - DeleteTags is deprecated and not maintained. To remove tags from EFS resources, use the API action. Deletes the specified tags from a file system. If the DeleteTags request includes a tag key that doesn't exist, Amazon EFS ignores it and doesn't cause an error. For more information about tags and related restrictions, see Tag restrictions in the Billing and Cost Management User Guide. This operation requires permissions for the elasticfilesystem:DeleteTags action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_tags(
    "some example string", body=DeleteTags201521Request(tag_keys=["Name"])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTagsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_tags(
    "some example string", body=DeleteTags201521Request(tag_keys=["Name"])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>file_system_id</code> | <code>str</code> | The ID of the file system whose tags you want to delete (String). |
| <code>body</code> | <code>[DeleteTags201521Request](amazon_efs/models/delete_tags201521_request.py) \| [DeleteTags201521RequestDict](amazon_efs/models/delete_tags201521_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_efs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_efs/core/results.py)&#91;str, [DeleteTagsErrorBody](amazon_efs/errors/delete_tags_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteTagsErrorBody](amazon_efs/errors/delete_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequest](amazon_efs/models/bad_request.py)</code> |
| 404 | <code>[FileSystemNotFound](amazon_efs/models/file_system_not_found.py)</code> |
| 500 | <code>[InternalServerError](amazon_efs/models/internal_server_error.py)</code> |
| anything unmapped | <code>[RawError](amazon_efs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_account_preferences(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeAccountPreferencesResponse, DescribeAccountPreferencesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the account preferences settings for the Amazon Web Services account associated with the user making the request, in the current Amazon Web Services Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_account_preferences()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeAccountPreferencesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAccountPreferencesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_account_preferences()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeAccountPreferencesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAccountPreferencesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_efs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_efs/core/results.py)&#91;[DescribeAccountPreferencesResponse](amazon_efs/models/describe_account_preferences_response.py), [DescribeAccountPreferencesErrorBody](amazon_efs/errors/describe_account_preferences_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeAccountPreferencesResponse](amazon_efs/models/describe_account_preferences_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeAccountPreferencesErrorBody](amazon_efs/errors/describe_account_preferences_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[InternalServerError](amazon_efs/models/internal_server_error.py)</code> |
| anything unmapped | <code>[RawError](amazon_efs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_backup_policy(file_system_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BackupPolicyDescription, DescribeBackupPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the backup policy for the specified EFS file system.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_backup_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BackupPolicyDescription
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeBackupPolicyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_backup_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BackupPolicyDescription
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeBackupPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>file_system_id</code> | <code>str</code> | Specifies which EFS file system for which to retrieve the BackupPolicy. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_efs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_efs/core/results.py)&#91;[BackupPolicyDescription](amazon_efs/models/backup_policy_description.py), [DescribeBackupPolicyErrorBody](amazon_efs/errors/describe_backup_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BackupPolicyDescription](amazon_efs/models/backup_policy_description.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeBackupPolicyErrorBody](amazon_efs/errors/describe_backup_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequest](amazon_efs/models/bad_request.py)</code> |
| 404 | <code>[FileSystemNotFound](amazon_efs/models/file_system_not_found.py)</code> |
| 500 | <code>[InternalServerError](amazon_efs/models/internal_server_error.py)</code> |
| anything unmapped | <code>[RawError](amazon_efs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_lifecycle_configuration(file_system_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[LifecycleConfigurationDescription, DescribeLifecycleConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the current LifecycleConfiguration object for the specified EFS file system. Lifecycle management uses the LifecycleConfiguration object to identify when to move files between storage classes. For a file system without a LifecycleConfiguration object, the call returns an empty array in the response. This operation requires permissions for the elasticfilesystem:DescribeLifecycleConfiguration operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_lifecycle_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type LifecycleConfigurationDescription
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLifecycleConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_lifecycle_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type LifecycleConfigurationDescription
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLifecycleConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>file_system_id</code> | <code>str</code> | The ID of the file system whose LifecycleConfiguration object you want to retrieve (String). |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_efs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_efs/core/results.py)&#91;[LifecycleConfigurationDescription](amazon_efs/models/lifecycle_configuration_description.py), [DescribeLifecycleConfigurationErrorBody](amazon_efs/errors/describe_lifecycle_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[LifecycleConfigurationDescription](amazon_efs/models/lifecycle_configuration_description.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeLifecycleConfigurationErrorBody](amazon_efs/errors/describe_lifecycle_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequest](amazon_efs/models/bad_request.py)</code> |
| 404 | <code>[FileSystemNotFound](amazon_efs/models/file_system_not_found.py)</code> |
| 500 | <code>[InternalServerError](amazon_efs/models/internal_server_error.py)</code> |
| anything unmapped | <code>[RawError](amazon_efs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_mount_target_security_groups(mount_target_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeMountTargetSecurityGroupsResponse, DescribeMountTargetSecurityGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the security groups currently in effect for a mount target. This operation requires that the network interface of the mount target has been created and the lifecycle state of the mount target is not deleted. This operation requires permissions for the following actions: elasticfilesystem:DescribeMountTargetSecurityGroups action on the mount target's file system. ec2:DescribeNetworkInterfaceAttribute action on the mount target's network interface.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_mount_target_security_groups("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeMountTargetSecurityGroupsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMountTargetSecurityGroupsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_mount_target_security_groups("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeMountTargetSecurityGroupsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeMountTargetSecurityGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>mount_target_id</code> | <code>str</code> | The ID of the mount target whose security groups you want to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_efs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_efs/core/results.py)&#91;[DescribeMountTargetSecurityGroupsResponse](amazon_efs/models/describe_mount_target_security_groups_response.py), [DescribeMountTargetSecurityGroupsErrorBody](amazon_efs/errors/describe_mount_target_security_groups_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeMountTargetSecurityGroupsResponse](amazon_efs/models/describe_mount_target_security_groups_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeMountTargetSecurityGroupsErrorBody](amazon_efs/errors/describe_mount_target_security_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequest](amazon_efs/models/bad_request.py)</code> |
| 404 | <code>[MountTargetNotFound](amazon_efs/models/mount_target_not_found.py)</code> |
| 409 | <code>[IncorrectMountTargetState](amazon_efs/models/incorrect_mount_target_state.py)</code> |
| 500 | <code>[InternalServerError](amazon_efs/models/internal_server_error.py)</code> |
| anything unmapped | <code>[RawError](amazon_efs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_tags(file_system_id: str, *, max_items: int | None = None, marker: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeTagsResponse, DescribeTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

DEPRECATED - The DescribeTags action is deprecated and not maintained. To view tags associated with EFS resources, use the ListTagsForResource API action. Returns the tags associated with a file system. The order of tags returned in the response of one DescribeTags call and the order of tags returned across the responses of a multiple-call iteration (when using pagination) is unspecified. This operation requires permissions for the elasticfilesystem:DescribeTags action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_tags("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeTagsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTagsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_tags("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeTagsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>file_system_id</code> | <code>str</code> | The ID of the file system whose tag set you want to retrieve. |
| <code>max_items</code> | <code>int \| None</code> | (Optional) The maximum number of file system tags to return in the response. Currently, this number is automatically set to 100, and other values are ignored. The response is paginated at 100 per page if you have more than 100 tags.<br>**Default**: <code>None</code> |
| <code>marker</code> | <code>str \| None</code> | (Optional) An opaque pagination token returned from a previous DescribeTags operation (String). If present, it specifies to continue the list from where the previous call left off.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_efs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_efs/core/results.py)&#91;[DescribeTagsResponse](amazon_efs/models/describe_tags_response.py), [DescribeTagsErrorBody](amazon_efs/errors/describe_tags_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeTagsResponse](amazon_efs/models/describe_tags_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeTagsErrorBody](amazon_efs/errors/describe_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequest](amazon_efs/models/bad_request.py)</code> |
| 404 | <code>[FileSystemNotFound](amazon_efs/models/file_system_not_found.py)</code> |
| 500 | <code>[InternalServerError](amazon_efs/models/internal_server_error.py)</code> |
| anything unmapped | <code>[RawError](amazon_efs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_mount_target_security_groups(mount_target_id: str, *, body: MountTargetsSecurityGroups201521Request | MountTargetsSecurityGroups201521RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, ModifyMountTargetSecurityGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the set of security groups in effect for a mount target. When you create a mount target, Amazon EFS also creates a new network interface. For more information, see CreateMountTarget. This operation replaces the security groups in effect for the network interface associated with a mount target, with the SecurityGroups provided in the request. This operation requires that the network interface of the mount target has been created and the lifecycle state of the mount target is not deleted. The operation requires permissions for the following actions: elasticfilesystem:ModifyMountTargetSecurityGroups action on the mount target's file system. ec2:ModifyNetworkInterfaceAttribute action on the mount target's network interface.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.modify_mount_target_security_groups(
    "some example string", body=MountTargetsSecurityGroups201521Request(security_groups=["sg-abcd1234"])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyMountTargetSecurityGroupsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.modify_mount_target_security_groups(
    "some example string", body=MountTargetsSecurityGroups201521Request(security_groups=["sg-abcd1234"])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyMountTargetSecurityGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>mount_target_id</code> | <code>str</code> | The ID of the mount target whose security groups you want to modify. |
| <code>body</code> | <code>[MountTargetsSecurityGroups201521Request](amazon_efs/models/mount_targets_security_groups201521_request.py) \| [MountTargetsSecurityGroups201521RequestDict](amazon_efs/models/mount_targets_security_groups201521_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_efs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_efs/core/results.py)&#91;str, [ModifyMountTargetSecurityGroupsErrorBody](amazon_efs/errors/modify_mount_target_security_groups_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[ModifyMountTargetSecurityGroupsErrorBody](amazon_efs/errors/modify_mount_target_security_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequest](amazon_efs/models/bad_request.py)</code> |
| 404 | <code>[MountTargetNotFound](amazon_efs/models/mount_target_not_found.py)</code> |
| 409 | <code>[IncorrectMountTargetState](amazon_efs/models/incorrect_mount_target_state.py)</code> |
| 500 | <code>[InternalServerError](amazon_efs/models/internal_server_error.py)</code> |
| anything unmapped | <code>[RawError](amazon_efs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_account_preferences(*, body: AccountPreferences201521Request | AccountPreferences201521RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PutAccountPreferencesResponse, PutAccountPreferencesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Use this operation to set the account preference in the current Amazon Web Services Region to use long 17 character (63 bit) or short 8 character (32 bit) resource IDs for new EFS file system and mount target resources. All existing resource IDs are not affected by any changes you make. You can set the ID preference during the opt-in period as EFS transitions to long resource IDs. For more information, see Managing Amazon EFS resource IDs. Starting in October, 2021, you will receive an error if you try to set the account preference to use the short 8 character format resource ID. Contact Amazon Web Services support if you receive an error and must use short IDs for file system and mount target resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_account_preferences()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutAccountPreferencesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAccountPreferencesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_account_preferences()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutAccountPreferencesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAccountPreferencesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[AccountPreferences201521Request](amazon_efs/models/account_preferences201521_request.py) \| [AccountPreferences201521RequestDict](amazon_efs/models/account_preferences201521_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_efs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_efs/core/results.py)&#91;[PutAccountPreferencesResponse](amazon_efs/models/put_account_preferences_response.py), [PutAccountPreferencesErrorBody](amazon_efs/errors/put_account_preferences_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PutAccountPreferencesResponse](amazon_efs/models/put_account_preferences_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutAccountPreferencesErrorBody](amazon_efs/errors/put_account_preferences_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequest](amazon_efs/models/bad_request.py)</code> |
| 500 | <code>[InternalServerError](amazon_efs/models/internal_server_error.py)</code> |
| anything unmapped | <code>[RawError](amazon_efs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_backup_policy(file_system_id: str, *, body: FileSystemsBackupPolicy201521Request | FileSystemsBackupPolicy201521RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BackupPolicyDescription, PutBackupPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the file system's backup policy. Use this action to start or stop automatic backups of the file system.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_backup_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BackupPolicyDescription
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutBackupPolicyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_backup_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BackupPolicyDescription
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutBackupPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>file_system_id</code> | <code>str</code> | Specifies which EFS file system to update the backup policy for. |
| <code>body</code> | <code>[FileSystemsBackupPolicy201521Request](amazon_efs/models/file_systems_backup_policy201521_request.py) \| [FileSystemsBackupPolicy201521RequestDict](amazon_efs/models/file_systems_backup_policy201521_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_efs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_efs/core/results.py)&#91;[BackupPolicyDescription](amazon_efs/models/backup_policy_description.py), [PutBackupPolicyErrorBody](amazon_efs/errors/put_backup_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BackupPolicyDescription](amazon_efs/models/backup_policy_description.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutBackupPolicyErrorBody](amazon_efs/errors/put_backup_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequest](amazon_efs/models/bad_request.py)</code> |
| 404 | <code>[FileSystemNotFound](amazon_efs/models/file_system_not_found.py)</code> |
| 409 | <code>[IncorrectFileSystemLifeCycleState](amazon_efs/models/incorrect_file_system_life_cycle_state.py)</code> |
| 500 | <code>[InternalServerError](amazon_efs/models/internal_server_error.py)</code> |
| anything unmapped | <code>[RawError](amazon_efs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_lifecycle_configuration(file_system_id: str, *, body: FileSystemsLifecycleConfiguration201521Request | FileSystemsLifecycleConfiguration201521RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[LifecycleConfigurationDescription, PutLifecycleConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Use this action to manage storage for your file system. A LifecycleConfiguration consists of one or more LifecyclePolicy objects that define the following: TransitionToIA – When to move files in the file system from primary storage (Standard storage class) into the Infrequent Access (IA) storage. TransitionToArchive – When to move files in the file system from their current storage class (either IA or Standard storage) into the Archive storage. File systems cannot transition into Archive storage before transitioning into IA storage. Therefore, TransitionToArchive must either not be set or must be later than TransitionToIA. The Archive storage class is available only for file systems that use the Elastic throughput mode and the General Purpose performance mode. TransitionToPrimaryStorageClass – Whether to move files in the file system back to primary storage (Standard storage class) after they are accessed in IA or Archive storage. For more information, see Managing file system storage. Each Amazon EFS file system supports one lifecycle configuration, which applies to all files in the file system. If a LifecycleConfiguration object already exists for the specified file system, a Put

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_lifecycle_configuration(
    "some example string",
    body=FileSystemsLifecycleConfiguration201521Request(
        lifecycle_policies=[LifecyclePolicy(transition_to_ia=TransitionToIa.AFTER_30_DAYS)]
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type LifecycleConfigurationDescription
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutLifecycleConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_lifecycle_configuration(
    "some example string",
    body=FileSystemsLifecycleConfiguration201521Request(
        lifecycle_policies=[LifecyclePolicy(transition_to_ia=TransitionToIa.AFTER_30_DAYS)]
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type LifecycleConfigurationDescription
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutLifecycleConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>file_system_id</code> | <code>str</code> | The ID of the file system for which you are creating the LifecycleConfiguration object (String). |
| <code>body</code> | <code>[FileSystemsLifecycleConfiguration201521Request](amazon_efs/models/file_systems_lifecycle_configuration201521_request.py) \| [FileSystemsLifecycleConfiguration201521RequestDict](amazon_efs/models/file_systems_lifecycle_configuration201521_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_efs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_efs/core/results.py)&#91;[LifecycleConfigurationDescription](amazon_efs/models/lifecycle_configuration_description.py), [PutLifecycleConfigurationErrorBody](amazon_efs/errors/put_lifecycle_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[LifecycleConfigurationDescription](amazon_efs/models/lifecycle_configuration_description.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutLifecycleConfigurationErrorBody](amazon_efs/errors/put_lifecycle_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequest](amazon_efs/models/bad_request.py)</code> |
| 404 | <code>[FileSystemNotFound](amazon_efs/models/file_system_not_found.py)</code> |
| 409 | <code>[IncorrectFileSystemLifeCycleState](amazon_efs/models/incorrect_file_system_life_cycle_state.py)</code> |
| 500 | <code>[InternalServerError](amazon_efs/models/internal_server_error.py)</code> |
| anything unmapped | <code>[RawError](amazon_efs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_file_system_protection(file_system_id: str, *, body: FileSystemsProtection201521Request | FileSystemsProtection201521RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[FileSystemProtectionDescription, UpdateFileSystemProtectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates protection on the file system. This operation requires permissions for the elasticfilesystem:UpdateFileSystemProtection action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_file_system_protection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FileSystemProtectionDescription
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFileSystemProtectionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_file_system_protection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FileSystemProtectionDescription
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFileSystemProtectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>file_system_id</code> | <code>str</code> | The ID of the file system to update. |
| <code>body</code> | <code>[FileSystemsProtection201521Request](amazon_efs/models/file_systems_protection201521_request.py) \| [FileSystemsProtection201521RequestDict](amazon_efs/models/file_systems_protection201521_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_efs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_efs/core/results.py)&#91;[FileSystemProtectionDescription](amazon_efs/models/file_system_protection_description.py), [UpdateFileSystemProtectionErrorBody](amazon_efs/errors/update_file_system_protection_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[FileSystemProtectionDescription](amazon_efs/models/file_system_protection_description.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateFileSystemProtectionErrorBody](amazon_efs/errors/update_file_system_protection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequest](amazon_efs/models/bad_request.py)</code> |
| 404 | <code>[FileSystemNotFound](amazon_efs/models/file_system_not_found.py)</code> |
| 409 | <code>[IncorrectFileSystemLifeCycleState](amazon_efs/models/incorrect_file_system_life_cycle_state.py)</code> |
| 429 | <code>[TooManyRequests](amazon_efs/models/too_many_requests.py)</code> |
| 500 | <code>[InternalServerError](amazon_efs/models/internal_server_error.py)</code> |
| 503 | <code>[InsufficientThroughputCapacity](amazon_efs/models/insufficient_throughput_capacity.py)</code> |
| anything unmapped | <code>[RawError](amazon_efs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Policy

> Source: [Policy](amazon_efs/apis/policy.py)

<details>
<summary><code>def delete_file_system_policy(file_system_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteFileSystemPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the FileSystemPolicy for the specified file system. The default FileSystemPolicy goes into effect once the existing policy is deleted. For more information about the default file system policy, see Using Resource-based Policies with EFS. This operation requires permissions for the elasticfilesystem:DeleteFileSystemPolicy action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policy.with_raw_response.delete_file_system_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFileSystemPolicyErrorBody
```

**Async**

```python
result = await async_client.policy.with_raw_response.delete_file_system_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFileSystemPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>file_system_id</code> | <code>str</code> | Specifies the EFS file system for which to delete the FileSystemPolicy. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_efs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_efs/core/results.py)&#91;str, [DeleteFileSystemPolicyErrorBody](amazon_efs/errors/delete_file_system_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteFileSystemPolicyErrorBody](amazon_efs/errors/delete_file_system_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequest](amazon_efs/models/bad_request.py)</code> |
| 404 | <code>[FileSystemNotFound](amazon_efs/models/file_system_not_found.py)</code> |
| 409 | <code>[IncorrectFileSystemLifeCycleState](amazon_efs/models/incorrect_file_system_life_cycle_state.py)</code> |
| 500 | <code>[InternalServerError](amazon_efs/models/internal_server_error.py)</code> |
| anything unmapped | <code>[RawError](amazon_efs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_file_system_policy(file_system_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[FileSystemPolicyDescription, DescribeFileSystemPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the FileSystemPolicy for the specified EFS file system. This operation requires permissions for the elasticfilesystem:DescribeFileSystemPolicy action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policy.with_raw_response.describe_file_system_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FileSystemPolicyDescription
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFileSystemPolicyErrorBody
```

**Async**

```python
result = await async_client.policy.with_raw_response.describe_file_system_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FileSystemPolicyDescription
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFileSystemPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>file_system_id</code> | <code>str</code> | Specifies which EFS file system to retrieve the FileSystemPolicy for. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_efs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_efs/core/results.py)&#91;[FileSystemPolicyDescription](amazon_efs/models/file_system_policy_description.py), [DescribeFileSystemPolicyErrorBody](amazon_efs/errors/describe_file_system_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[FileSystemPolicyDescription](amazon_efs/models/file_system_policy_description.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeFileSystemPolicyErrorBody](amazon_efs/errors/describe_file_system_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequest](amazon_efs/models/bad_request.py)</code> |
| 404 | <code>[FileSystemNotFound](amazon_efs/models/file_system_not_found.py)</code> |
| 500 | <code>[InternalServerError](amazon_efs/models/internal_server_error.py)</code> |
| anything unmapped | <code>[RawError](amazon_efs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_file_system_policy(file_system_id: str, *, body: FileSystemsPolicy201521Request | FileSystemsPolicy201521RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[FileSystemPolicyDescription, PutFileSystemPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Applies an Amazon EFS FileSystemPolicy to an Amazon EFS file system. A file system policy is an IAM resource-based policy and can contain multiple policy statements. A file system always has exactly one file system policy, which can be the default policy or an explicit policy set or updated using this API operation. EFS file system policies have a 20,000 character limit. When an explicit policy is set, it overrides the default policy. For more information about the default file system policy, see Default EFS file system policy. EFS file system policies have a 20,000 character limit. This operation requires permissions for the elasticfilesystem:PutFileSystemPolicy action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.policy.with_raw_response.put_file_system_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FileSystemPolicyDescription
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutFileSystemPolicyErrorBody
```

**Async**

```python
result = await async_client.policy.with_raw_response.put_file_system_policy("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FileSystemPolicyDescription
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutFileSystemPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>file_system_id</code> | <code>str</code> | The ID of the EFS file system that you want to create or update the FileSystemPolicy for. |
| <code>body</code> | <code>[FileSystemsPolicy201521Request](amazon_efs/models/file_systems_policy201521_request.py) \| [FileSystemsPolicy201521RequestDict](amazon_efs/models/file_systems_policy201521_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_efs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_efs/core/results.py)&#91;[FileSystemPolicyDescription](amazon_efs/models/file_system_policy_description.py), [PutFileSystemPolicyErrorBody](amazon_efs/errors/put_file_system_policy_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[FileSystemPolicyDescription](amazon_efs/models/file_system_policy_description.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutFileSystemPolicyErrorBody](amazon_efs/errors/put_file_system_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequest](amazon_efs/models/bad_request.py)</code> |
| 404 | <code>[FileSystemNotFound](amazon_efs/models/file_system_not_found.py)</code> |
| 409 | <code>[IncorrectFileSystemLifeCycleState](amazon_efs/models/incorrect_file_system_life_cycle_state.py)</code> |
| 500 | <code>[InternalServerError](amazon_efs/models/internal_server_error.py)</code> |
| anything unmapped | <code>[RawError](amazon_efs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ResourceTags

> Source: [ResourceTags](amazon_efs/apis/resource_tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all tags for a top-level EFS resource. You must provide the ID of the resource that you want to retrieve the tags for. This operation requires permissions for the elasticfilesystem:DescribeAccessPoints action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.resource_tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_id</code> | <code>str</code> | Specifies the EFS resource you want to retrieve tags for. You can retrieve tags for EFS file systems and access points using this API endpoint. |
| <code>max_results</code> | <code>int \| None</code> | (Optional) Specifies the maximum number of tag objects to return in the response. The default value is 100.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | (Optional) You can use NextToken in a subsequent request to fetch the next page of access point descriptions if the response payload was paginated.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_efs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_efs/core/results.py)&#91;[ListTagsForResourceResponse](amazon_efs/models/list_tags_for_resource_response.py), [ListTagsForResourceErrorBody](amazon_efs/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsForResourceResponse](amazon_efs/models/list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_efs/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequest](amazon_efs/models/bad_request.py)</code> |
| 404 | <code>[AccessPointNotFound](amazon_efs/models/access_point_not_found.py)</code> |
| 500 | <code>[InternalServerError](amazon_efs/models/internal_server_error.py)</code> |
| anything unmapped | <code>[RawError](amazon_efs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_id: str, *, body: ResourceTags201521Request | ResourceTags201521RequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a tag for an EFS resource. You can create tags for EFS file systems and access points using this API operation. This operation requires permissions for the elasticfilesystem:TagResource action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.resource_tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_id</code> | <code>str</code> | The ID specifying the EFS resource that you want to create a tag for. |
| <code>body</code> | <code>[ResourceTags201521Request](amazon_efs/models/resource_tags201521_request.py) \| [ResourceTags201521RequestDict](amazon_efs/models/resource_tags201521_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_efs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_efs/core/results.py)&#91;str, [TagResourceErrorBody](amazon_efs/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_efs/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequest](amazon_efs/models/bad_request.py)</code> |
| 404 | <code>[AccessPointNotFound](amazon_efs/models/access_point_not_found.py)</code> |
| 500 | <code>[InternalServerError](amazon_efs/models/internal_server_error.py)</code> |
| anything unmapped | <code>[RawError](amazon_efs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_id: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes tags from an EFS resource. You can remove tags from EFS file systems and access points using this API operation. This operation requires permissions for the elasticfilesystem:UntagResource action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.resource_tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.resource_tags.with_raw_response.untag_resource(
    "some example string", ["some example string"]
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_id</code> | <code>str</code> | Specifies the EFS resource that you want to remove tags from. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | The keys of the key-value tag pairs that you want to remove from the specified EFS resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_efs/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_efs/core/results.py)&#91;str, [UntagResourceErrorBody](amazon_efs/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_efs/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequest](amazon_efs/models/bad_request.py)</code> |
| 404 | <code>[AccessPointNotFound](amazon_efs/models/access_point_not_found.py)</code> |
| 500 | <code>[InternalServerError](amazon_efs/models/internal_server_error.py)</code> |
| anything unmapped | <code>[RawError](amazon_efs/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

