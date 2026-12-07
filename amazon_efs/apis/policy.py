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
from ..errors.delete_file_system_policy_error import (
    DeleteFileSystemPolicyErrorBody,
    delete_file_system_policy_error_mapper,
)
from ..errors.describe_file_system_policy_error import (
    DescribeFileSystemPolicyErrorBody,
    describe_file_system_policy_error_mapper,
)
from ..errors.put_file_system_policy_error import PutFileSystemPolicyErrorBody, put_file_system_policy_error_mapper
from ..models.file_system_policy_description import FileSystemPolicyDescription
from ..models.file_systems_policy201521_request import (
    FileSystemsPolicy201521Request,
    FileSystemsPolicy201521RequestDict,
)
from ..server.server import Server


class Policy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PolicyWithRawResponse(client, server, auth)

    def delete_file_system_policy(
        self, file_system_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes the FileSystemPolicy for the specified file system. The default FileSystemPolicy goes into effect
        once the existing policy is deleted. For more information about the default file system policy, see Using
        Resource-based Policies with EFS. This operation requires permissions for the
        elasticfilesystem:DeleteFileSystemPolicy action.

        Args:
            file_system_id: Specifies the EFS file system for which to delete the FileSystemPolicy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest FileSystemNotFound IncorrectFileSystemLifeCycleState InternalServerError ``error`` is
                ``BadRequest | FileSystemNotFound | IncorrectFileSystemLifeCycleState | InternalServerError |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_file_system_policy(file_system_id, request_options=request_options)
        )

    def describe_file_system_policy(
        self, file_system_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> FileSystemPolicyDescription:
        """Returns the FileSystemPolicy for the specified EFS file system. This operation requires permissions for the
        elasticfilesystem:DescribeFileSystemPolicy action.

        Args:
            file_system_id: Specifies which EFS file system to retrieve the FileSystemPolicy for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest FileSystemNotFound; PolicyNotFound InternalServerError ``error`` is ``BadRequest |
                FileSystemNotFound | InternalServerError | RawError``."""
        return unwrap(
            self._with_raw_response.describe_file_system_policy(file_system_id, request_options=request_options)
        )

    def put_file_system_policy(
        self,
        file_system_id: str,
        *,
        body: FileSystemsPolicy201521Request | FileSystemsPolicy201521RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FileSystemPolicyDescription:
        """Applies an Amazon EFS FileSystemPolicy to an Amazon EFS file system. A file system policy is an IAM
        resource-based policy and can contain multiple policy statements. A file system always has exactly one file
        system policy, which can be the default policy or an explicit policy set or updated using this API operation.
        EFS file system policies have a 20,000 character limit. When an explicit policy is set, it overrides the default
        policy. For more information about the default file system policy, see Default EFS file system policy. EFS file
        system policies have a 20,000 character limit. This operation requires permissions for the
        elasticfilesystem:PutFileSystemPolicy action.

        Args:
            file_system_id: The ID of the EFS file system that you want to create or update the FileSystemPolicy for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest; InvalidPolicyException FileSystemNotFound IncorrectFileSystemLifeCycleState
                InternalServerError ``error`` is ``BadRequest | FileSystemNotFound | IncorrectFileSystemLifeCycleState |
                InternalServerError | RawError``."""
        return unwrap(
            self._with_raw_response.put_file_system_policy(file_system_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> PolicyWithRawResponse:
        return self._with_raw_response


class AsyncPolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPolicyWithRawResponse(client, server, auth)

    async def delete_file_system_policy(
        self, file_system_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes the FileSystemPolicy for the specified file system. The default FileSystemPolicy goes into effect
        once the existing policy is deleted. For more information about the default file system policy, see Using
        Resource-based Policies with EFS. This operation requires permissions for the
        elasticfilesystem:DeleteFileSystemPolicy action.

        Args:
            file_system_id: Specifies the EFS file system for which to delete the FileSystemPolicy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest FileSystemNotFound IncorrectFileSystemLifeCycleState InternalServerError ``error`` is
                ``BadRequest | FileSystemNotFound | IncorrectFileSystemLifeCycleState | InternalServerError |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_file_system_policy(file_system_id, request_options=request_options)
        )

    async def describe_file_system_policy(
        self, file_system_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> FileSystemPolicyDescription:
        """Returns the FileSystemPolicy for the specified EFS file system. This operation requires permissions for the
        elasticfilesystem:DescribeFileSystemPolicy action.

        Args:
            file_system_id: Specifies which EFS file system to retrieve the FileSystemPolicy for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest FileSystemNotFound; PolicyNotFound InternalServerError ``error`` is ``BadRequest |
                FileSystemNotFound | InternalServerError | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_file_system_policy(file_system_id, request_options=request_options)
        )

    async def put_file_system_policy(
        self,
        file_system_id: str,
        *,
        body: FileSystemsPolicy201521Request | FileSystemsPolicy201521RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FileSystemPolicyDescription:
        """Applies an Amazon EFS FileSystemPolicy to an Amazon EFS file system. A file system policy is an IAM
        resource-based policy and can contain multiple policy statements. A file system always has exactly one file
        system policy, which can be the default policy or an explicit policy set or updated using this API operation.
        EFS file system policies have a 20,000 character limit. When an explicit policy is set, it overrides the default
        policy. For more information about the default file system policy, see Default EFS file system policy. EFS file
        system policies have a 20,000 character limit. This operation requires permissions for the
        elasticfilesystem:PutFileSystemPolicy action.

        Args:
            file_system_id: The ID of the EFS file system that you want to create or update the FileSystemPolicy for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest; InvalidPolicyException FileSystemNotFound IncorrectFileSystemLifeCycleState
                InternalServerError ``error`` is ``BadRequest | FileSystemNotFound | IncorrectFileSystemLifeCycleState |
                InternalServerError | RawError``."""
        return unwrap(
            await self._with_raw_response.put_file_system_policy(
                file_system_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPolicyWithRawResponse:
        return self._with_raw_response


class PolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_file_system_policy(
        self, file_system_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteFileSystemPolicyErrorBody]:
        """Deletes the FileSystemPolicy for the specified file system. The default FileSystemPolicy goes into effect
        once the existing policy is deleted. For more information about the default file system policy, see Using
        Resource-based Policies with EFS. This operation requires permissions for the
        elasticfilesystem:DeleteFileSystemPolicy action.

        Args:
            file_system_id: Specifies the EFS file system for which to delete the FileSystemPolicy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2015-02-01/file-systems/{FileSystemId}/policy"),
            path_params=[param[str]("FileSystemId", file_system_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_file_system_policy_error_mapper,
            request_options=request_options,
        )

    def describe_file_system_policy(
        self, file_system_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FileSystemPolicyDescription, DescribeFileSystemPolicyErrorBody]:
        """Returns the FileSystemPolicy for the specified EFS file system. This operation requires permissions for the
        elasticfilesystem:DescribeFileSystemPolicy action.

        Args:
            file_system_id: Specifies which EFS file system to retrieve the FileSystemPolicy for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2015-02-01/file-systems/{FileSystemId}/policy"),
            path_params=[param[str]("FileSystemId", file_system_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[FileSystemPolicyDescription],
            error_mapper=describe_file_system_policy_error_mapper,
            request_options=request_options,
        )

    def put_file_system_policy(
        self,
        file_system_id: str,
        *,
        body: FileSystemsPolicy201521Request | FileSystemsPolicy201521RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FileSystemPolicyDescription, PutFileSystemPolicyErrorBody]:
        """Applies an Amazon EFS FileSystemPolicy to an Amazon EFS file system. A file system policy is an IAM
        resource-based policy and can contain multiple policy statements. A file system always has exactly one file
        system policy, which can be the default policy or an explicit policy set or updated using this API operation.
        EFS file system policies have a 20,000 character limit. When an explicit policy is set, it overrides the default
        policy. For more information about the default file system policy, see Default EFS file system policy. EFS file
        system policies have a 20,000 character limit. This operation requires permissions for the
        elasticfilesystem:PutFileSystemPolicy action.

        Args:
            file_system_id: The ID of the EFS file system that you want to create or update the FileSystemPolicy for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/2015-02-01/file-systems/{FileSystemId}/policy"),
            path_params=[param[str]("FileSystemId", file_system_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FileSystemsPolicy201521Request | FileSystemsPolicy201521RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[FileSystemPolicyDescription],
            error_mapper=put_file_system_policy_error_mapper,
            request_options=request_options,
        )


class AsyncPolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_file_system_policy(
        self, file_system_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteFileSystemPolicyErrorBody]:
        """Deletes the FileSystemPolicy for the specified file system. The default FileSystemPolicy goes into effect
        once the existing policy is deleted. For more information about the default file system policy, see Using
        Resource-based Policies with EFS. This operation requires permissions for the
        elasticfilesystem:DeleteFileSystemPolicy action.

        Args:
            file_system_id: Specifies the EFS file system for which to delete the FileSystemPolicy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2015-02-01/file-systems/{FileSystemId}/policy"),
            path_params=[param[str]("FileSystemId", file_system_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_file_system_policy_error_mapper,
            request_options=request_options,
        )

    async def describe_file_system_policy(
        self, file_system_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[FileSystemPolicyDescription, DescribeFileSystemPolicyErrorBody]:
        """Returns the FileSystemPolicy for the specified EFS file system. This operation requires permissions for the
        elasticfilesystem:DescribeFileSystemPolicy action.

        Args:
            file_system_id: Specifies which EFS file system to retrieve the FileSystemPolicy for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2015-02-01/file-systems/{FileSystemId}/policy"),
            path_params=[param[str]("FileSystemId", file_system_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[FileSystemPolicyDescription],
            error_mapper=describe_file_system_policy_error_mapper,
            request_options=request_options,
        )

    async def put_file_system_policy(
        self,
        file_system_id: str,
        *,
        body: FileSystemsPolicy201521Request | FileSystemsPolicy201521RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FileSystemPolicyDescription, PutFileSystemPolicyErrorBody]:
        """Applies an Amazon EFS FileSystemPolicy to an Amazon EFS file system. A file system policy is an IAM
        resource-based policy and can contain multiple policy statements. A file system always has exactly one file
        system policy, which can be the default policy or an explicit policy set or updated using this API operation.
        EFS file system policies have a 20,000 character limit. When an explicit policy is set, it overrides the default
        policy. For more information about the default file system policy, see Default EFS file system policy. EFS file
        system policies have a 20,000 character limit. This operation requires permissions for the
        elasticfilesystem:PutFileSystemPolicy action.

        Args:
            file_system_id: The ID of the EFS file system that you want to create or update the FileSystemPolicy for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/2015-02-01/file-systems/{FileSystemId}/policy"),
            path_params=[param[str]("FileSystemId", file_system_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FileSystemsPolicy201521Request | FileSystemsPolicy201521RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[FileSystemPolicyDescription],
            error_mapper=put_file_system_policy_error_mapper,
            request_options=request_options,
        )
