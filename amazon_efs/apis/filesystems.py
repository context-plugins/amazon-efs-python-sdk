from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_file_system_error import CreateFileSystemErrorBody, create_file_system_error_mapper
from ..errors.delete_file_system_error import DeleteFileSystemErrorBody, delete_file_system_error_mapper
from ..errors.describe_file_systems_error import DescribeFileSystemsErrorBody, describe_file_systems_error_mapper
from ..errors.describe_replication_configurations_error import (
    DescribeReplicationConfigurationsErrorBody,
    describe_replication_configurations_error_mapper,
)
from ..errors.update_file_system_error import UpdateFileSystemErrorBody, update_file_system_error_mapper
from ..models.describe_file_systems_response import DescribeFileSystemsResponse
from ..models.describe_replication_configurations_response import DescribeReplicationConfigurationsResponse
from ..models.file_system_description import FileSystemDescription
from ..models.file_systems201521_request import FileSystems201521Request, FileSystems201521RequestDict
from ..models.file_systems201521_request_update_file_system import (
    FileSystems201521RequestUpdateFileSystem,
    FileSystems201521RequestUpdateFileSystemDict,
)
from ..server.server import Server


class Filesystems:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FilesystemsWithRawResponse(client, server, auth)

    def create_file_system(
        self,
        *,
        body: FileSystems201521Request | FileSystems201521RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FileSystemDescription:
        """Creates a new, empty file system. The operation requires a creation token in the request that Amazon EFS uses
        to ensure idempotent creation (calling the operation with same creation token has no effect). If a file system
        does not currently exist that is owned by the caller's Amazon Web Services account with the specified creation
        token, this operation does the following: Creates a new, empty file system. The file system will have an Amazon
        EFS assigned ID, and an initial lifecycle state creating. Returns with the description of the created file
        system. Otherwise, this operation returns a FileSystemAlreadyExists error with the ID of the existing file
        system. For basic use cases, you can use a randomly generated UUID for the creation token. The idempotent
        operation allows you to retry a CreateFileSystem call without risk of creating an extra file system. This can
        happen when an initial call fails in a way that leaves it uncertain whether or not a file system was actually
        created. An example might be that a transport level timeout occurred or your connection was reset. As long as
        you use the same creation token, if the initial call had succeeded in creating a file system, the client c

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest; ThroughputLimitExceeded; UnsupportedAvailabilityZone FileSystemAlreadyExists
                FileSystemLimitExceeded InsufficientThroughputCapacity InternalServerError ``error`` is ``BadRequest |
                FileSystemLimitExceeded | FileSystemAlreadyExists | InternalServerError | InsufficientThroughputCapacity
                | RawError``."""
        return unwrap(self._with_raw_response.create_file_system(body=body, request_options=request_options))

    def delete_file_system(self, file_system_id: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Deletes a file system, permanently severing access to its contents. Upon return, the file system no longer
        exists and you can't access any contents of the deleted file system. You need to manually delete mount targets
        attached to a file system before you can delete an EFS file system. This step is performed for you when you use
        the Amazon Web Services console to delete a file system. You cannot delete a file system that is part of an EFS
        replication configuration. You need to delete the replication configuration first. You can't delete a file
        system that is in use. That is, if the file system has any mount targets, you must first delete them. For more
        information, see DescribeMountTargets and DeleteMountTarget. The DeleteFileSystem call returns while the file
        system state is still deleting. You can check the file system deletion status by calling the DescribeFileSystems
        operation, which returns a list of file systems in your account. If you pass file system ID or creation token
        for the deleted file system, the DescribeFileSystems returns a 404 FileSystemNotFound error. This operation
        requires permissions for the elasticfilesystem:DeleteFileSystem action.

        Args:
            file_system_id: The ID of the file system you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest FileSystemInUse FileSystemNotFound InternalServerError ``error`` is ``BadRequest |
                FileSystemNotFound | FileSystemInUse | InternalServerError | RawError``."""
        return unwrap(self._with_raw_response.delete_file_system(file_system_id, request_options=request_options))

    def describe_file_systems(
        self,
        *,
        max_items: int | None = None,
        marker: str | None = None,
        creation_token: str | None = None,
        file_system_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeFileSystemsResponse:
        """Returns the description of a specific Amazon EFS file system if either the file system CreationToken or the
        FileSystemId is provided. Otherwise, it returns descriptions of all file systems owned by the caller's Amazon
        Web Services account in the Amazon Web Services Region of the endpoint that you're calling. When retrieving all
        file system descriptions, you can optionally specify the MaxItems parameter to limit the number of descriptions
        in a response. This number is automatically set to 100. If more file system descriptions remain, Amazon EFS
        returns a NextMarker, an opaque token, in the response. In this case, you should send a subsequent request with
        the Marker request parameter set to the value of NextMarker. To retrieve a list of your file system
        descriptions, this operation is used in an iterative process, where DescribeFileSystems is called first without
        the Marker and then the operation continues to call it with the Marker parameter set to the value of the
        NextMarker from the previous response until the response has no NextMarker. The order of file systems returned
        in the response of one DescribeFileSystems call and the order of file systems returned across the responses of

        Args:
            max_items: (Optional) Specifies the maximum number of file systems to return in the response (integer). This
                number is automatically set to 100. The response is paginated at 100 per page if you have more than 100
                file systems.
            marker: (Optional) Opaque pagination token returned from a previous DescribeFileSystems operation (String).
                If present, specifies to continue the list from where the returning call had left off.
            creation_token: (Optional) Restricts the list to the file system with this creation token (String). You
                specify a creation token when you create an Amazon EFS file system.
            file_system_id: (Optional) ID of the file system whose description you want to retrieve (String).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest FileSystemNotFound InternalServerError ``error`` is ``BadRequest | FileSystemNotFound |
                InternalServerError | RawError``."""
        return unwrap(
            self._with_raw_response.describe_file_systems(
                max_items=max_items,
                marker=marker,
                creation_token=creation_token,
                file_system_id=file_system_id,
                request_options=request_options,
            ),
        )

    def describe_replication_configurations(
        self,
        *,
        file_system_id: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeReplicationConfigurationsResponse:
        """Retrieves the replication configuration for a specific file system. If a file system is not specified, all of
        the replication configurations for the Amazon Web Services account in an Amazon Web Services Region are
        retrieved.

        Args:
            file_system_id: You can retrieve the replication configuration for a specific file system by providing its
                file system ID. For cross-account,cross-region replication, an account can only describe the replication
                configuration for a file system in its own Region.
            next_token: NextToken is present if the response is paginated. You can use NextToken in a subsequent request
                to fetch the next page of output.
            max_results: (Optional) To limit the number of objects returned in a response, you can specify the MaxItems
                parameter. The default value is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest; ValidationException FileSystemNotFound; ReplicationNotFound InternalServerError
                ``error`` is ``BadRequest | FileSystemNotFound | InternalServerError | RawError``."""
        return unwrap(
            self._with_raw_response.describe_replication_configurations(
                file_system_id=file_system_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def update_file_system(
        self,
        file_system_id: str,
        *,
        body: FileSystems201521RequestUpdateFileSystem | FileSystems201521RequestUpdateFileSystemDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FileSystemDescription:
        """Updates the throughput mode or the amount of provisioned throughput of an existing file system.

        Args:
            file_system_id: The ID of the file system that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest; ThroughputLimitExceeded FileSystemNotFound IncorrectFileSystemLifeCycleState
                InsufficientThroughputCapacity InternalServerError TooManyRequests ``error`` is ``BadRequest |
                FileSystemNotFound | IncorrectFileSystemLifeCycleState | TooManyRequests | InternalServerError |
                InsufficientThroughputCapacity | RawError``."""
        return unwrap(
            self._with_raw_response.update_file_system(file_system_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> FilesystemsWithRawResponse:
        return self._with_raw_response


class AsyncFilesystems:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFilesystemsWithRawResponse(client, server, auth)

    async def create_file_system(
        self,
        *,
        body: FileSystems201521Request | FileSystems201521RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FileSystemDescription:
        """Creates a new, empty file system. The operation requires a creation token in the request that Amazon EFS uses
        to ensure idempotent creation (calling the operation with same creation token has no effect). If a file system
        does not currently exist that is owned by the caller's Amazon Web Services account with the specified creation
        token, this operation does the following: Creates a new, empty file system. The file system will have an Amazon
        EFS assigned ID, and an initial lifecycle state creating. Returns with the description of the created file
        system. Otherwise, this operation returns a FileSystemAlreadyExists error with the ID of the existing file
        system. For basic use cases, you can use a randomly generated UUID for the creation token. The idempotent
        operation allows you to retry a CreateFileSystem call without risk of creating an extra file system. This can
        happen when an initial call fails in a way that leaves it uncertain whether or not a file system was actually
        created. An example might be that a transport level timeout occurred or your connection was reset. As long as
        you use the same creation token, if the initial call had succeeded in creating a file system, the client c

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest; ThroughputLimitExceeded; UnsupportedAvailabilityZone FileSystemAlreadyExists
                FileSystemLimitExceeded InsufficientThroughputCapacity InternalServerError ``error`` is ``BadRequest |
                FileSystemLimitExceeded | FileSystemAlreadyExists | InternalServerError | InsufficientThroughputCapacity
                | RawError``."""
        return unwrap(await self._with_raw_response.create_file_system(body=body, request_options=request_options))

    async def delete_file_system(
        self, file_system_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a file system, permanently severing access to its contents. Upon return, the file system no longer
        exists and you can't access any contents of the deleted file system. You need to manually delete mount targets
        attached to a file system before you can delete an EFS file system. This step is performed for you when you use
        the Amazon Web Services console to delete a file system. You cannot delete a file system that is part of an EFS
        replication configuration. You need to delete the replication configuration first. You can't delete a file
        system that is in use. That is, if the file system has any mount targets, you must first delete them. For more
        information, see DescribeMountTargets and DeleteMountTarget. The DeleteFileSystem call returns while the file
        system state is still deleting. You can check the file system deletion status by calling the DescribeFileSystems
        operation, which returns a list of file systems in your account. If you pass file system ID or creation token
        for the deleted file system, the DescribeFileSystems returns a 404 FileSystemNotFound error. This operation
        requires permissions for the elasticfilesystem:DeleteFileSystem action.

        Args:
            file_system_id: The ID of the file system you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest FileSystemInUse FileSystemNotFound InternalServerError ``error`` is ``BadRequest |
                FileSystemNotFound | FileSystemInUse | InternalServerError | RawError``."""
        return unwrap(await self._with_raw_response.delete_file_system(file_system_id, request_options=request_options))

    async def describe_file_systems(
        self,
        *,
        max_items: int | None = None,
        marker: str | None = None,
        creation_token: str | None = None,
        file_system_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeFileSystemsResponse:
        """Returns the description of a specific Amazon EFS file system if either the file system CreationToken or the
        FileSystemId is provided. Otherwise, it returns descriptions of all file systems owned by the caller's Amazon
        Web Services account in the Amazon Web Services Region of the endpoint that you're calling. When retrieving all
        file system descriptions, you can optionally specify the MaxItems parameter to limit the number of descriptions
        in a response. This number is automatically set to 100. If more file system descriptions remain, Amazon EFS
        returns a NextMarker, an opaque token, in the response. In this case, you should send a subsequent request with
        the Marker request parameter set to the value of NextMarker. To retrieve a list of your file system
        descriptions, this operation is used in an iterative process, where DescribeFileSystems is called first without
        the Marker and then the operation continues to call it with the Marker parameter set to the value of the
        NextMarker from the previous response until the response has no NextMarker. The order of file systems returned
        in the response of one DescribeFileSystems call and the order of file systems returned across the responses of

        Args:
            max_items: (Optional) Specifies the maximum number of file systems to return in the response (integer). This
                number is automatically set to 100. The response is paginated at 100 per page if you have more than 100
                file systems.
            marker: (Optional) Opaque pagination token returned from a previous DescribeFileSystems operation (String).
                If present, specifies to continue the list from where the returning call had left off.
            creation_token: (Optional) Restricts the list to the file system with this creation token (String). You
                specify a creation token when you create an Amazon EFS file system.
            file_system_id: (Optional) ID of the file system whose description you want to retrieve (String).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest FileSystemNotFound InternalServerError ``error`` is ``BadRequest | FileSystemNotFound |
                InternalServerError | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_file_systems(
                max_items=max_items,
                marker=marker,
                creation_token=creation_token,
                file_system_id=file_system_id,
                request_options=request_options,
            ),
        )

    async def describe_replication_configurations(
        self,
        *,
        file_system_id: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeReplicationConfigurationsResponse:
        """Retrieves the replication configuration for a specific file system. If a file system is not specified, all of
        the replication configurations for the Amazon Web Services account in an Amazon Web Services Region are
        retrieved.

        Args:
            file_system_id: You can retrieve the replication configuration for a specific file system by providing its
                file system ID. For cross-account,cross-region replication, an account can only describe the replication
                configuration for a file system in its own Region.
            next_token: NextToken is present if the response is paginated. You can use NextToken in a subsequent request
                to fetch the next page of output.
            max_results: (Optional) To limit the number of objects returned in a response, you can specify the MaxItems
                parameter. The default value is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest; ValidationException FileSystemNotFound; ReplicationNotFound InternalServerError
                ``error`` is ``BadRequest | FileSystemNotFound | InternalServerError | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_replication_configurations(
                file_system_id=file_system_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def update_file_system(
        self,
        file_system_id: str,
        *,
        body: FileSystems201521RequestUpdateFileSystem | FileSystems201521RequestUpdateFileSystemDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FileSystemDescription:
        """Updates the throughput mode or the amount of provisioned throughput of an existing file system.

        Args:
            file_system_id: The ID of the file system that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest; ThroughputLimitExceeded FileSystemNotFound IncorrectFileSystemLifeCycleState
                InsufficientThroughputCapacity InternalServerError TooManyRequests ``error`` is ``BadRequest |
                FileSystemNotFound | IncorrectFileSystemLifeCycleState | TooManyRequests | InternalServerError |
                InsufficientThroughputCapacity | RawError``."""
        return unwrap(
            await self._with_raw_response.update_file_system(file_system_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncFilesystemsWithRawResponse:
        return self._with_raw_response


class FilesystemsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_file_system(
        self,
        *,
        body: FileSystems201521Request | FileSystems201521RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FileSystemDescription, CreateFileSystemErrorBody]:
        """Creates a new, empty file system. The operation requires a creation token in the request that Amazon EFS uses
        to ensure idempotent creation (calling the operation with same creation token has no effect). If a file system
        does not currently exist that is owned by the caller's Amazon Web Services account with the specified creation
        token, this operation does the following: Creates a new, empty file system. The file system will have an Amazon
        EFS assigned ID, and an initial lifecycle state creating. Returns with the description of the created file
        system. Otherwise, this operation returns a FileSystemAlreadyExists error with the ID of the existing file
        system. For basic use cases, you can use a randomly generated UUID for the creation token. The idempotent
        operation allows you to retry a CreateFileSystem call without risk of creating an extra file system. This can
        happen when an initial call fails in a way that leaves it uncertain whether or not a file system was actually
        created. An example might be that a transport level timeout occurred or your connection was reset. As long as
        you use the same creation token, if the initial call had succeeded in creating a file system, the client c

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2015-02-01/file-systems"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FileSystems201521Request | FileSystems201521RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[FileSystemDescription],
            error_mapper=create_file_system_error_mapper,
            request_options=request_options,
        )

    def delete_file_system(
        self, file_system_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteFileSystemErrorBody]:
        """Deletes a file system, permanently severing access to its contents. Upon return, the file system no longer
        exists and you can't access any contents of the deleted file system. You need to manually delete mount targets
        attached to a file system before you can delete an EFS file system. This step is performed for you when you use
        the Amazon Web Services console to delete a file system. You cannot delete a file system that is part of an EFS
        replication configuration. You need to delete the replication configuration first. You can't delete a file
        system that is in use. That is, if the file system has any mount targets, you must first delete them. For more
        information, see DescribeMountTargets and DeleteMountTarget. The DeleteFileSystem call returns while the file
        system state is still deleting. You can check the file system deletion status by calling the DescribeFileSystems
        operation, which returns a list of file systems in your account. If you pass file system ID or creation token
        for the deleted file system, the DescribeFileSystems returns a 404 FileSystemNotFound error. This operation
        requires permissions for the elasticfilesystem:DeleteFileSystem action.

        Args:
            file_system_id: The ID of the file system you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2015-02-01/file-systems/{FileSystemId}"),
            path_params=[param[str]("FileSystemId", file_system_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_file_system_error_mapper,
            request_options=request_options,
        )

    def describe_file_systems(
        self,
        *,
        max_items: int | None = None,
        marker: str | None = None,
        creation_token: str | None = None,
        file_system_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeFileSystemsResponse, DescribeFileSystemsErrorBody]:
        """Returns the description of a specific Amazon EFS file system if either the file system CreationToken or the
        FileSystemId is provided. Otherwise, it returns descriptions of all file systems owned by the caller's Amazon
        Web Services account in the Amazon Web Services Region of the endpoint that you're calling. When retrieving all
        file system descriptions, you can optionally specify the MaxItems parameter to limit the number of descriptions
        in a response. This number is automatically set to 100. If more file system descriptions remain, Amazon EFS
        returns a NextMarker, an opaque token, in the response. In this case, you should send a subsequent request with
        the Marker request parameter set to the value of NextMarker. To retrieve a list of your file system
        descriptions, this operation is used in an iterative process, where DescribeFileSystems is called first without
        the Marker and then the operation continues to call it with the Marker parameter set to the value of the
        NextMarker from the previous response until the response has no NextMarker. The order of file systems returned
        in the response of one DescribeFileSystems call and the order of file systems returned across the responses of

        Args:
            max_items: (Optional) Specifies the maximum number of file systems to return in the response (integer). This
                number is automatically set to 100. The response is paginated at 100 per page if you have more than 100
                file systems.
            marker: (Optional) Opaque pagination token returned from a previous DescribeFileSystems operation (String).
                If present, specifies to continue the list from where the returning call had left off.
            creation_token: (Optional) Restricts the list to the file system with this creation token (String). You
                specify a creation token when you create an Amazon EFS file system.
            file_system_id: (Optional) ID of the file system whose description you want to retrieve (String).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2015-02-01/file-systems"),
            query_params=[
                param[int | None]("MaxItems", max_items),
                param[str | None]("Marker", marker),
                param[str | None]("CreationToken", creation_token),
                param[str | None]("FileSystemId", file_system_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeFileSystemsResponse],
            error_mapper=describe_file_systems_error_mapper,
            request_options=request_options,
        )

    def describe_replication_configurations(
        self,
        *,
        file_system_id: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeReplicationConfigurationsResponse, DescribeReplicationConfigurationsErrorBody]:
        """Retrieves the replication configuration for a specific file system. If a file system is not specified, all of
        the replication configurations for the Amazon Web Services account in an Amazon Web Services Region are
        retrieved.

        Args:
            file_system_id: You can retrieve the replication configuration for a specific file system by providing its
                file system ID. For cross-account,cross-region replication, an account can only describe the replication
                configuration for a file system in its own Region.
            next_token: NextToken is present if the response is paginated. You can use NextToken in a subsequent request
                to fetch the next page of output.
            max_results: (Optional) To limit the number of objects returned in a response, you can specify the MaxItems
                parameter. The default value is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2015-02-01/file-systems/replication-configurations"),
            query_params=[
                param[str | None]("FileSystemId", file_system_id),
                param[str | None]("NextToken", next_token),
                param[int | None]("MaxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeReplicationConfigurationsResponse],
            error_mapper=describe_replication_configurations_error_mapper,
            request_options=request_options,
        )

    def update_file_system(
        self,
        file_system_id: str,
        *,
        body: FileSystems201521RequestUpdateFileSystem | FileSystems201521RequestUpdateFileSystemDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FileSystemDescription, UpdateFileSystemErrorBody]:
        """Updates the throughput mode or the amount of provisioned throughput of an existing file system.

        Args:
            file_system_id: The ID of the file system that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/2015-02-01/file-systems/{FileSystemId}"),
            path_params=[param[str]("FileSystemId", file_system_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                FileSystems201521RequestUpdateFileSystem | FileSystems201521RequestUpdateFileSystemDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[FileSystemDescription],
            error_mapper=update_file_system_error_mapper,
            request_options=request_options,
        )


class AsyncFilesystemsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_file_system(
        self,
        *,
        body: FileSystems201521Request | FileSystems201521RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FileSystemDescription, CreateFileSystemErrorBody]:
        """Creates a new, empty file system. The operation requires a creation token in the request that Amazon EFS uses
        to ensure idempotent creation (calling the operation with same creation token has no effect). If a file system
        does not currently exist that is owned by the caller's Amazon Web Services account with the specified creation
        token, this operation does the following: Creates a new, empty file system. The file system will have an Amazon
        EFS assigned ID, and an initial lifecycle state creating. Returns with the description of the created file
        system. Otherwise, this operation returns a FileSystemAlreadyExists error with the ID of the existing file
        system. For basic use cases, you can use a randomly generated UUID for the creation token. The idempotent
        operation allows you to retry a CreateFileSystem call without risk of creating an extra file system. This can
        happen when an initial call fails in a way that leaves it uncertain whether or not a file system was actually
        created. An example might be that a transport level timeout occurred or your connection was reset. As long as
        you use the same creation token, if the initial call had succeeded in creating a file system, the client c

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2015-02-01/file-systems"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FileSystems201521Request | FileSystems201521RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[FileSystemDescription],
            error_mapper=create_file_system_error_mapper,
            request_options=request_options,
        )

    async def delete_file_system(
        self, file_system_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteFileSystemErrorBody]:
        """Deletes a file system, permanently severing access to its contents. Upon return, the file system no longer
        exists and you can't access any contents of the deleted file system. You need to manually delete mount targets
        attached to a file system before you can delete an EFS file system. This step is performed for you when you use
        the Amazon Web Services console to delete a file system. You cannot delete a file system that is part of an EFS
        replication configuration. You need to delete the replication configuration first. You can't delete a file
        system that is in use. That is, if the file system has any mount targets, you must first delete them. For more
        information, see DescribeMountTargets and DeleteMountTarget. The DeleteFileSystem call returns while the file
        system state is still deleting. You can check the file system deletion status by calling the DescribeFileSystems
        operation, which returns a list of file systems in your account. If you pass file system ID or creation token
        for the deleted file system, the DescribeFileSystems returns a 404 FileSystemNotFound error. This operation
        requires permissions for the elasticfilesystem:DeleteFileSystem action.

        Args:
            file_system_id: The ID of the file system you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2015-02-01/file-systems/{FileSystemId}"),
            path_params=[param[str]("FileSystemId", file_system_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_file_system_error_mapper,
            request_options=request_options,
        )

    async def describe_file_systems(
        self,
        *,
        max_items: int | None = None,
        marker: str | None = None,
        creation_token: str | None = None,
        file_system_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeFileSystemsResponse, DescribeFileSystemsErrorBody]:
        """Returns the description of a specific Amazon EFS file system if either the file system CreationToken or the
        FileSystemId is provided. Otherwise, it returns descriptions of all file systems owned by the caller's Amazon
        Web Services account in the Amazon Web Services Region of the endpoint that you're calling. When retrieving all
        file system descriptions, you can optionally specify the MaxItems parameter to limit the number of descriptions
        in a response. This number is automatically set to 100. If more file system descriptions remain, Amazon EFS
        returns a NextMarker, an opaque token, in the response. In this case, you should send a subsequent request with
        the Marker request parameter set to the value of NextMarker. To retrieve a list of your file system
        descriptions, this operation is used in an iterative process, where DescribeFileSystems is called first without
        the Marker and then the operation continues to call it with the Marker parameter set to the value of the
        NextMarker from the previous response until the response has no NextMarker. The order of file systems returned
        in the response of one DescribeFileSystems call and the order of file systems returned across the responses of

        Args:
            max_items: (Optional) Specifies the maximum number of file systems to return in the response (integer). This
                number is automatically set to 100. The response is paginated at 100 per page if you have more than 100
                file systems.
            marker: (Optional) Opaque pagination token returned from a previous DescribeFileSystems operation (String).
                If present, specifies to continue the list from where the returning call had left off.
            creation_token: (Optional) Restricts the list to the file system with this creation token (String). You
                specify a creation token when you create an Amazon EFS file system.
            file_system_id: (Optional) ID of the file system whose description you want to retrieve (String).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2015-02-01/file-systems"),
            query_params=[
                param[int | None]("MaxItems", max_items),
                param[str | None]("Marker", marker),
                param[str | None]("CreationToken", creation_token),
                param[str | None]("FileSystemId", file_system_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeFileSystemsResponse],
            error_mapper=describe_file_systems_error_mapper,
            request_options=request_options,
        )

    async def describe_replication_configurations(
        self,
        *,
        file_system_id: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeReplicationConfigurationsResponse, DescribeReplicationConfigurationsErrorBody]:
        """Retrieves the replication configuration for a specific file system. If a file system is not specified, all of
        the replication configurations for the Amazon Web Services account in an Amazon Web Services Region are
        retrieved.

        Args:
            file_system_id: You can retrieve the replication configuration for a specific file system by providing its
                file system ID. For cross-account,cross-region replication, an account can only describe the replication
                configuration for a file system in its own Region.
            next_token: NextToken is present if the response is paginated. You can use NextToken in a subsequent request
                to fetch the next page of output.
            max_results: (Optional) To limit the number of objects returned in a response, you can specify the MaxItems
                parameter. The default value is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2015-02-01/file-systems/replication-configurations"),
            query_params=[
                param[str | None]("FileSystemId", file_system_id),
                param[str | None]("NextToken", next_token),
                param[int | None]("MaxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeReplicationConfigurationsResponse],
            error_mapper=describe_replication_configurations_error_mapper,
            request_options=request_options,
        )

    async def update_file_system(
        self,
        file_system_id: str,
        *,
        body: FileSystems201521RequestUpdateFileSystem | FileSystems201521RequestUpdateFileSystemDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FileSystemDescription, UpdateFileSystemErrorBody]:
        """Updates the throughput mode or the amount of provisioned throughput of an existing file system.

        Args:
            file_system_id: The ID of the file system that you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/2015-02-01/file-systems/{FileSystemId}"),
            path_params=[param[str]("FileSystemId", file_system_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                FileSystems201521RequestUpdateFileSystem | FileSystems201521RequestUpdateFileSystemDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[FileSystemDescription],
            error_mapper=update_file_system_error_mapper,
            request_options=request_options,
        )
