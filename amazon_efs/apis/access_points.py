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
from ..errors.create_access_point_error import CreateAccessPointErrorBody, create_access_point_error_mapper
from ..errors.delete_access_point_error import DeleteAccessPointErrorBody, delete_access_point_error_mapper
from ..errors.describe_access_points_error import DescribeAccessPointsErrorBody, describe_access_points_error_mapper
from ..models.access_point_description import AccessPointDescription
from ..models.access_points201521_request import AccessPoints201521Request, AccessPoints201521RequestDict
from ..models.describe_access_points_response import DescribeAccessPointsResponse
from ..server.server import Server


class AccessPoints:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AccessPointsWithRawResponse(client, server, auth)

    def create_access_point(
        self,
        *,
        body: AccessPoints201521Request | AccessPoints201521RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AccessPointDescription:
        """Creates an EFS access point. An access point is an application-specific view into an EFS file system that
        applies an operating system user and group, and a file system path, to any file system request made through the
        access point. The operating system user and group override any identity information provided by the NFS client.
        The file system path is exposed as the access point's root directory. Applications using the access point can
        only access data in the application's own directory and any subdirectories. A file system can have a maximum of
        10,000 access points unless you request an increase. To learn more, see Mounting a file system using EFS access
        points. If multiple requests to create access points on the same file system are sent in quick succession, and
        the file system is near the limit of access points, you may experience a throttling response for these requests.
        This is to ensure that the file system does not exceed the stated access point limit. This operation requires
        permissions for the elasticfilesystem:CreateAccessPoint action. Access points can be tagged on creation. If tags
        are specified in the creation action, IAM performs additional authorization on the elasti

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointAlreadyExists; IncorrectFileSystemLifeCycleState AccessPointLimitExceeded BadRequest
                FileSystemNotFound InternalServerError ThrottlingException ``error`` is ``BadRequest |
                AccessPointLimitExceeded | FileSystemNotFound | AccessPointAlreadyExists | ThrottlingException |
                InternalServerError | RawError``."""
        return unwrap(self._with_raw_response.create_access_point(body=body, request_options=request_options))

    def delete_access_point(self, access_point_id: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Deletes the specified access point. After deletion is complete, new clients can no longer connect to the
        access points. Clients connected to the access point at the time of deletion will continue to function until
        they terminate their connection. This operation requires permissions for the elasticfilesystem:DeleteAccessPoint
        action.

        Args:
            access_point_id: The ID of the access point that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFound BadRequest InternalServerError ``error`` is ``BadRequest | AccessPointNotFound
                | InternalServerError | RawError``."""
        return unwrap(self._with_raw_response.delete_access_point(access_point_id, request_options=request_options))

    def describe_access_points(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        access_point_id: str | None = None,
        file_system_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeAccessPointsResponse:
        """Returns the description of a specific Amazon EFS access point if the AccessPointId is provided. If you
        provide an EFS FileSystemId, it returns descriptions of all access points for that file system. You can provide
        either an AccessPointId or a FileSystemId in the request, but not both. This operation requires permissions for
        the elasticfilesystem:DescribeAccessPoints action.

        Args:
            max_results: (Optional) When retrieving all access points for a file system, you can optionally specify the
                MaxItems parameter to limit the number of objects returned in a response. The default value is 100.
            next_token: NextToken is present if the response is paginated. You can use NextMarker in the subsequent
                request to fetch the next page of access point descriptions.
            access_point_id: (Optional) Specifies an EFS access point to describe in the response; mutually exclusive
                with FileSystemId.
            file_system_id: (Optional) If you provide a FileSystemId, EFS returns all access points for that file
                system; mutually exclusive with AccessPointId.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFound; FileSystemNotFound BadRequest InternalServerError ``error`` is ``BadRequest |
                AccessPointNotFound | InternalServerError | RawError``."""
        return unwrap(
            self._with_raw_response.describe_access_points(
                max_results=max_results,
                next_token=next_token,
                access_point_id=access_point_id,
                file_system_id=file_system_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AccessPointsWithRawResponse:
        return self._with_raw_response


class AsyncAccessPoints:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAccessPointsWithRawResponse(client, server, auth)

    async def create_access_point(
        self,
        *,
        body: AccessPoints201521Request | AccessPoints201521RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AccessPointDescription:
        """Creates an EFS access point. An access point is an application-specific view into an EFS file system that
        applies an operating system user and group, and a file system path, to any file system request made through the
        access point. The operating system user and group override any identity information provided by the NFS client.
        The file system path is exposed as the access point's root directory. Applications using the access point can
        only access data in the application's own directory and any subdirectories. A file system can have a maximum of
        10,000 access points unless you request an increase. To learn more, see Mounting a file system using EFS access
        points. If multiple requests to create access points on the same file system are sent in quick succession, and
        the file system is near the limit of access points, you may experience a throttling response for these requests.
        This is to ensure that the file system does not exceed the stated access point limit. This operation requires
        permissions for the elasticfilesystem:CreateAccessPoint action. Access points can be tagged on creation. If tags
        are specified in the creation action, IAM performs additional authorization on the elasti

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointAlreadyExists; IncorrectFileSystemLifeCycleState AccessPointLimitExceeded BadRequest
                FileSystemNotFound InternalServerError ThrottlingException ``error`` is ``BadRequest |
                AccessPointLimitExceeded | FileSystemNotFound | AccessPointAlreadyExists | ThrottlingException |
                InternalServerError | RawError``."""
        return unwrap(await self._with_raw_response.create_access_point(body=body, request_options=request_options))

    async def delete_access_point(
        self, access_point_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes the specified access point. After deletion is complete, new clients can no longer connect to the
        access points. Clients connected to the access point at the time of deletion will continue to function until
        they terminate their connection. This operation requires permissions for the elasticfilesystem:DeleteAccessPoint
        action.

        Args:
            access_point_id: The ID of the access point that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFound BadRequest InternalServerError ``error`` is ``BadRequest | AccessPointNotFound
                | InternalServerError | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_access_point(access_point_id, request_options=request_options)
        )

    async def describe_access_points(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        access_point_id: str | None = None,
        file_system_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeAccessPointsResponse:
        """Returns the description of a specific Amazon EFS access point if the AccessPointId is provided. If you
        provide an EFS FileSystemId, it returns descriptions of all access points for that file system. You can provide
        either an AccessPointId or a FileSystemId in the request, but not both. This operation requires permissions for
        the elasticfilesystem:DescribeAccessPoints action.

        Args:
            max_results: (Optional) When retrieving all access points for a file system, you can optionally specify the
                MaxItems parameter to limit the number of objects returned in a response. The default value is 100.
            next_token: NextToken is present if the response is paginated. You can use NextMarker in the subsequent
                request to fetch the next page of access point descriptions.
            access_point_id: (Optional) Specifies an EFS access point to describe in the response; mutually exclusive
                with FileSystemId.
            file_system_id: (Optional) If you provide a FileSystemId, EFS returns all access points for that file
                system; mutually exclusive with AccessPointId.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFound; FileSystemNotFound BadRequest InternalServerError ``error`` is ``BadRequest |
                AccessPointNotFound | InternalServerError | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_access_points(
                max_results=max_results,
                next_token=next_token,
                access_point_id=access_point_id,
                file_system_id=file_system_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAccessPointsWithRawResponse:
        return self._with_raw_response


class AccessPointsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_access_point(
        self,
        *,
        body: AccessPoints201521Request | AccessPoints201521RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AccessPointDescription, CreateAccessPointErrorBody]:
        """Creates an EFS access point. An access point is an application-specific view into an EFS file system that
        applies an operating system user and group, and a file system path, to any file system request made through the
        access point. The operating system user and group override any identity information provided by the NFS client.
        The file system path is exposed as the access point's root directory. Applications using the access point can
        only access data in the application's own directory and any subdirectories. A file system can have a maximum of
        10,000 access points unless you request an increase. To learn more, see Mounting a file system using EFS access
        points. If multiple requests to create access points on the same file system are sent in quick succession, and
        the file system is near the limit of access points, you may experience a throttling response for these requests.
        This is to ensure that the file system does not exceed the stated access point limit. This operation requires
        permissions for the elasticfilesystem:CreateAccessPoint action. Access points can be tagged on creation. If tags
        are specified in the creation action, IAM performs additional authorization on the elasti

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2015-02-01/access-points"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AccessPoints201521Request | AccessPoints201521RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AccessPointDescription],
            error_mapper=create_access_point_error_mapper,
            request_options=request_options,
        )

    def delete_access_point(
        self, access_point_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteAccessPointErrorBody]:
        """Deletes the specified access point. After deletion is complete, new clients can no longer connect to the
        access points. Clients connected to the access point at the time of deletion will continue to function until
        they terminate their connection. This operation requires permissions for the elasticfilesystem:DeleteAccessPoint
        action.

        Args:
            access_point_id: The ID of the access point that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2015-02-01/access-points/{AccessPointId}"),
            path_params=[param[str]("AccessPointId", access_point_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_access_point_error_mapper,
            request_options=request_options,
        )

    def describe_access_points(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        access_point_id: str | None = None,
        file_system_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeAccessPointsResponse, DescribeAccessPointsErrorBody]:
        """Returns the description of a specific Amazon EFS access point if the AccessPointId is provided. If you
        provide an EFS FileSystemId, it returns descriptions of all access points for that file system. You can provide
        either an AccessPointId or a FileSystemId in the request, but not both. This operation requires permissions for
        the elasticfilesystem:DescribeAccessPoints action.

        Args:
            max_results: (Optional) When retrieving all access points for a file system, you can optionally specify the
                MaxItems parameter to limit the number of objects returned in a response. The default value is 100.
            next_token: NextToken is present if the response is paginated. You can use NextMarker in the subsequent
                request to fetch the next page of access point descriptions.
            access_point_id: (Optional) Specifies an EFS access point to describe in the response; mutually exclusive
                with FileSystemId.
            file_system_id: (Optional) If you provide a FileSystemId, EFS returns all access points for that file
                system; mutually exclusive with AccessPointId.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2015-02-01/access-points"),
            query_params=[
                param[int | None]("MaxResults", max_results),
                param[str | None]("NextToken", next_token),
                param[str | None]("AccessPointId", access_point_id),
                param[str | None]("FileSystemId", file_system_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeAccessPointsResponse],
            error_mapper=describe_access_points_error_mapper,
            request_options=request_options,
        )


class AsyncAccessPointsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_access_point(
        self,
        *,
        body: AccessPoints201521Request | AccessPoints201521RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AccessPointDescription, CreateAccessPointErrorBody]:
        """Creates an EFS access point. An access point is an application-specific view into an EFS file system that
        applies an operating system user and group, and a file system path, to any file system request made through the
        access point. The operating system user and group override any identity information provided by the NFS client.
        The file system path is exposed as the access point's root directory. Applications using the access point can
        only access data in the application's own directory and any subdirectories. A file system can have a maximum of
        10,000 access points unless you request an increase. To learn more, see Mounting a file system using EFS access
        points. If multiple requests to create access points on the same file system are sent in quick succession, and
        the file system is near the limit of access points, you may experience a throttling response for these requests.
        This is to ensure that the file system does not exceed the stated access point limit. This operation requires
        permissions for the elasticfilesystem:CreateAccessPoint action. Access points can be tagged on creation. If tags
        are specified in the creation action, IAM performs additional authorization on the elasti

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2015-02-01/access-points"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AccessPoints201521Request | AccessPoints201521RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AccessPointDescription],
            error_mapper=create_access_point_error_mapper,
            request_options=request_options,
        )

    async def delete_access_point(
        self, access_point_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteAccessPointErrorBody]:
        """Deletes the specified access point. After deletion is complete, new clients can no longer connect to the
        access points. Clients connected to the access point at the time of deletion will continue to function until
        they terminate their connection. This operation requires permissions for the elasticfilesystem:DeleteAccessPoint
        action.

        Args:
            access_point_id: The ID of the access point that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2015-02-01/access-points/{AccessPointId}"),
            path_params=[param[str]("AccessPointId", access_point_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_access_point_error_mapper,
            request_options=request_options,
        )

    async def describe_access_points(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        access_point_id: str | None = None,
        file_system_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeAccessPointsResponse, DescribeAccessPointsErrorBody]:
        """Returns the description of a specific Amazon EFS access point if the AccessPointId is provided. If you
        provide an EFS FileSystemId, it returns descriptions of all access points for that file system. You can provide
        either an AccessPointId or a FileSystemId in the request, but not both. This operation requires permissions for
        the elasticfilesystem:DescribeAccessPoints action.

        Args:
            max_results: (Optional) When retrieving all access points for a file system, you can optionally specify the
                MaxItems parameter to limit the number of objects returned in a response. The default value is 100.
            next_token: NextToken is present if the response is paginated. You can use NextMarker in the subsequent
                request to fetch the next page of access point descriptions.
            access_point_id: (Optional) Specifies an EFS access point to describe in the response; mutually exclusive
                with FileSystemId.
            file_system_id: (Optional) If you provide a FileSystemId, EFS returns all access points for that file
                system; mutually exclusive with AccessPointId.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2015-02-01/access-points"),
            query_params=[
                param[int | None]("MaxResults", max_results),
                param[str | None]("NextToken", next_token),
                param[str | None]("AccessPointId", access_point_id),
                param[str | None]("FileSystemId", file_system_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeAccessPointsResponse],
            error_mapper=describe_access_points_error_mapper,
            request_options=request_options,
        )
