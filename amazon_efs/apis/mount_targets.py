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
from ..errors.create_mount_target_error import CreateMountTargetErrorBody, create_mount_target_error_mapper
from ..errors.delete_mount_target_error import DeleteMountTargetErrorBody, delete_mount_target_error_mapper
from ..errors.describe_mount_targets_error import DescribeMountTargetsErrorBody, describe_mount_targets_error_mapper
from ..models.describe_mount_targets_response import DescribeMountTargetsResponse
from ..models.mount_target_description import MountTargetDescription
from ..models.mount_targets201521_request import MountTargets201521Request, MountTargets201521RequestDict
from ..server.server import Server


class MountTargets:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MountTargetsWithRawResponse(client, server, auth)

    def create_mount_target(
        self,
        *,
        body: MountTargets201521Request | MountTargets201521RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> MountTargetDescription:
        """Creates a mount target for a file system. You can then mount the file system on EC2 instances by using the
        mount target. You can create one mount target in each Availability Zone in your VPC. All EC2 instances in a VPC
        within a given Availability Zone share a single mount target for a given file system. If you have multiple
        subnets in an Availability Zone, you create a mount target in one of the subnets. EC2 instances do not need to
        be in the same subnet as the mount target in order to access their file system. You can create only one mount
        target for a One Zone file system. You must create that mount target in the same Availability Zone in which the
        file system is located. Use the AvailabilityZoneName and AvailabiltyZoneId properties in the DescribeFileSystems
        response object to get this information. Use the subnetId associated with the file system's Availability Zone
        when creating the mount target. For more information, see Amazon EFS: How it Works. To create a mount target for
        a file system, the file system's lifecycle state must be available. For more information, see
        DescribeFileSystems. In the request, provide the following: The file system ID for which you are creating the m

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AvailabilityZonesMismatch; BadRequest; SecurityGroupLimitExceeded; SecurityGroupNotFound;
                SubnetNotFound; UnsupportedAvailabilityZone FileSystemNotFound IncorrectFileSystemLifeCycleState;
                IpAddressInUse; MountTargetConflict; NetworkInterfaceLimitExceeded; NoFreeAddressesInSubnet
                InternalServerError ``error`` is ``AvailabilityZonesMismatch | FileSystemNotFound |
                IncorrectFileSystemLifeCycleState | InternalServerError | RawError``."""
        return unwrap(self._with_raw_response.create_mount_target(body=body, request_options=request_options))

    def delete_mount_target(self, mount_target_id: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Deletes the specified mount target. This operation forcibly breaks any mounts of the file system by using the
        mount target that is being deleted, which might disrupt instances or applications using those mounts. To avoid
        applications getting cut off abruptly, you might consider unmounting any mounts of the mount target, if
        feasible. The operation also deletes the associated network interface. Uncommitted writes might be lost, but
        breaking a mount target using this operation does not corrupt the file system itself. The file system you
        created remains. You can mount an EC2 instance in your VPC by using another mount target. This operation
        requires permissions for the following action on the file system: elasticfilesystem:DeleteMountTarget The
        DeleteMountTarget call returns while the mount target state is still deleting. You can check the mount target
        deletion by calling the DescribeMountTargets operation, which returns a list of mount target descriptions for
        the given file system. The operation also requires permissions for the following Amazon EC2 action on the mount
        target's network interface: ec2:DeleteNetworkInterface

        Args:
            mount_target_id: The ID of the mount target to delete (String).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest DependencyTimeout InternalServerError MountTargetNotFound ``error`` is ``BadRequest |
                MountTargetNotFound | InternalServerError | DependencyTimeout | RawError``."""
        return unwrap(self._with_raw_response.delete_mount_target(mount_target_id, request_options=request_options))

    def describe_mount_targets(
        self,
        *,
        max_items: int | None = None,
        marker: str | None = None,
        file_system_id: str | None = None,
        mount_target_id: str | None = None,
        access_point_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeMountTargetsResponse:
        """Returns the descriptions of all the current mount targets, or a specific mount target, for a file system.
        When requesting all of the current mount targets, the order of mount targets returned in the response is
        unspecified. This operation requires permissions for the elasticfilesystem:DescribeMountTargets action, on
        either the file system ID that you specify in FileSystemId, or on the file system of the mount target that you
        specify in MountTargetId.

        Args:
            max_items: (Optional) Maximum number of mount targets to return in the response. Currently, this number is
                automatically set to 10, and other values are ignored. The response is paginated at 100 per page if you
                have more than 100 mount targets.
            marker: (Optional) Opaque pagination token returned from a previous DescribeMountTargets operation (String).
                If present, it specifies to continue the list from where the previous returning call left off.
            file_system_id: (Optional) ID of the file system whose mount targets you want to list (String). It must be
                included in your request if an AccessPointId or MountTargetId is not included. Accepts either a file
                system ID or ARN as input.
            mount_target_id: (Optional) ID of the mount target that you want to have described (String). It must be
                included in your request if FileSystemId is not included. Accepts either a mount target ID or ARN as
                input.
            access_point_id: (Optional) The ID of the access point whose mount targets that you want to list. It must be
                included in your request if a FileSystemId or MountTargetId is not included in your request. Accepts
                either an access point ID or ARN as input.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFound; FileSystemNotFound; MountTargetNotFound BadRequest InternalServerError
                ``error`` is ``BadRequest | AccessPointNotFound | InternalServerError | RawError``."""
        return unwrap(
            self._with_raw_response.describe_mount_targets(
                max_items=max_items,
                marker=marker,
                file_system_id=file_system_id,
                mount_target_id=mount_target_id,
                access_point_id=access_point_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> MountTargetsWithRawResponse:
        return self._with_raw_response


class AsyncMountTargets:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMountTargetsWithRawResponse(client, server, auth)

    async def create_mount_target(
        self,
        *,
        body: MountTargets201521Request | MountTargets201521RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> MountTargetDescription:
        """Creates a mount target for a file system. You can then mount the file system on EC2 instances by using the
        mount target. You can create one mount target in each Availability Zone in your VPC. All EC2 instances in a VPC
        within a given Availability Zone share a single mount target for a given file system. If you have multiple
        subnets in an Availability Zone, you create a mount target in one of the subnets. EC2 instances do not need to
        be in the same subnet as the mount target in order to access their file system. You can create only one mount
        target for a One Zone file system. You must create that mount target in the same Availability Zone in which the
        file system is located. Use the AvailabilityZoneName and AvailabiltyZoneId properties in the DescribeFileSystems
        response object to get this information. Use the subnetId associated with the file system's Availability Zone
        when creating the mount target. For more information, see Amazon EFS: How it Works. To create a mount target for
        a file system, the file system's lifecycle state must be available. For more information, see
        DescribeFileSystems. In the request, provide the following: The file system ID for which you are creating the m

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AvailabilityZonesMismatch; BadRequest; SecurityGroupLimitExceeded; SecurityGroupNotFound;
                SubnetNotFound; UnsupportedAvailabilityZone FileSystemNotFound IncorrectFileSystemLifeCycleState;
                IpAddressInUse; MountTargetConflict; NetworkInterfaceLimitExceeded; NoFreeAddressesInSubnet
                InternalServerError ``error`` is ``AvailabilityZonesMismatch | FileSystemNotFound |
                IncorrectFileSystemLifeCycleState | InternalServerError | RawError``."""
        return unwrap(await self._with_raw_response.create_mount_target(body=body, request_options=request_options))

    async def delete_mount_target(
        self, mount_target_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes the specified mount target. This operation forcibly breaks any mounts of the file system by using the
        mount target that is being deleted, which might disrupt instances or applications using those mounts. To avoid
        applications getting cut off abruptly, you might consider unmounting any mounts of the mount target, if
        feasible. The operation also deletes the associated network interface. Uncommitted writes might be lost, but
        breaking a mount target using this operation does not corrupt the file system itself. The file system you
        created remains. You can mount an EC2 instance in your VPC by using another mount target. This operation
        requires permissions for the following action on the file system: elasticfilesystem:DeleteMountTarget The
        DeleteMountTarget call returns while the mount target state is still deleting. You can check the mount target
        deletion by calling the DescribeMountTargets operation, which returns a list of mount target descriptions for
        the given file system. The operation also requires permissions for the following Amazon EC2 action on the mount
        target's network interface: ec2:DeleteNetworkInterface

        Args:
            mount_target_id: The ID of the mount target to delete (String).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest DependencyTimeout InternalServerError MountTargetNotFound ``error`` is ``BadRequest |
                MountTargetNotFound | InternalServerError | DependencyTimeout | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_mount_target(mount_target_id, request_options=request_options)
        )

    async def describe_mount_targets(
        self,
        *,
        max_items: int | None = None,
        marker: str | None = None,
        file_system_id: str | None = None,
        mount_target_id: str | None = None,
        access_point_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeMountTargetsResponse:
        """Returns the descriptions of all the current mount targets, or a specific mount target, for a file system.
        When requesting all of the current mount targets, the order of mount targets returned in the response is
        unspecified. This operation requires permissions for the elasticfilesystem:DescribeMountTargets action, on
        either the file system ID that you specify in FileSystemId, or on the file system of the mount target that you
        specify in MountTargetId.

        Args:
            max_items: (Optional) Maximum number of mount targets to return in the response. Currently, this number is
                automatically set to 10, and other values are ignored. The response is paginated at 100 per page if you
                have more than 100 mount targets.
            marker: (Optional) Opaque pagination token returned from a previous DescribeMountTargets operation (String).
                If present, it specifies to continue the list from where the previous returning call left off.
            file_system_id: (Optional) ID of the file system whose mount targets you want to list (String). It must be
                included in your request if an AccessPointId or MountTargetId is not included. Accepts either a file
                system ID or ARN as input.
            mount_target_id: (Optional) ID of the mount target that you want to have described (String). It must be
                included in your request if FileSystemId is not included. Accepts either a mount target ID or ARN as
                input.
            access_point_id: (Optional) The ID of the access point whose mount targets that you want to list. It must be
                included in your request if a FileSystemId or MountTargetId is not included in your request. Accepts
                either an access point ID or ARN as input.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFound; FileSystemNotFound; MountTargetNotFound BadRequest InternalServerError
                ``error`` is ``BadRequest | AccessPointNotFound | InternalServerError | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_mount_targets(
                max_items=max_items,
                marker=marker,
                file_system_id=file_system_id,
                mount_target_id=mount_target_id,
                access_point_id=access_point_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMountTargetsWithRawResponse:
        return self._with_raw_response


class MountTargetsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_mount_target(
        self,
        *,
        body: MountTargets201521Request | MountTargets201521RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[MountTargetDescription, CreateMountTargetErrorBody]:
        """Creates a mount target for a file system. You can then mount the file system on EC2 instances by using the
        mount target. You can create one mount target in each Availability Zone in your VPC. All EC2 instances in a VPC
        within a given Availability Zone share a single mount target for a given file system. If you have multiple
        subnets in an Availability Zone, you create a mount target in one of the subnets. EC2 instances do not need to
        be in the same subnet as the mount target in order to access their file system. You can create only one mount
        target for a One Zone file system. You must create that mount target in the same Availability Zone in which the
        file system is located. Use the AvailabilityZoneName and AvailabiltyZoneId properties in the DescribeFileSystems
        response object to get this information. Use the subnetId associated with the file system's Availability Zone
        when creating the mount target. For more information, see Amazon EFS: How it Works. To create a mount target for
        a file system, the file system's lifecycle state must be available. For more information, see
        DescribeFileSystems. In the request, provide the following: The file system ID for which you are creating the m

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2015-02-01/mount-targets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MountTargets201521Request | MountTargets201521RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[MountTargetDescription],
            error_mapper=create_mount_target_error_mapper,
            request_options=request_options,
        )

    def delete_mount_target(
        self, mount_target_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteMountTargetErrorBody]:
        """Deletes the specified mount target. This operation forcibly breaks any mounts of the file system by using the
        mount target that is being deleted, which might disrupt instances or applications using those mounts. To avoid
        applications getting cut off abruptly, you might consider unmounting any mounts of the mount target, if
        feasible. The operation also deletes the associated network interface. Uncommitted writes might be lost, but
        breaking a mount target using this operation does not corrupt the file system itself. The file system you
        created remains. You can mount an EC2 instance in your VPC by using another mount target. This operation
        requires permissions for the following action on the file system: elasticfilesystem:DeleteMountTarget The
        DeleteMountTarget call returns while the mount target state is still deleting. You can check the mount target
        deletion by calling the DescribeMountTargets operation, which returns a list of mount target descriptions for
        the given file system. The operation also requires permissions for the following Amazon EC2 action on the mount
        target's network interface: ec2:DeleteNetworkInterface

        Args:
            mount_target_id: The ID of the mount target to delete (String).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2015-02-01/mount-targets/{MountTargetId}"),
            path_params=[param[str]("MountTargetId", mount_target_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_mount_target_error_mapper,
            request_options=request_options,
        )

    def describe_mount_targets(
        self,
        *,
        max_items: int | None = None,
        marker: str | None = None,
        file_system_id: str | None = None,
        mount_target_id: str | None = None,
        access_point_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeMountTargetsResponse, DescribeMountTargetsErrorBody]:
        """Returns the descriptions of all the current mount targets, or a specific mount target, for a file system.
        When requesting all of the current mount targets, the order of mount targets returned in the response is
        unspecified. This operation requires permissions for the elasticfilesystem:DescribeMountTargets action, on
        either the file system ID that you specify in FileSystemId, or on the file system of the mount target that you
        specify in MountTargetId.

        Args:
            max_items: (Optional) Maximum number of mount targets to return in the response. Currently, this number is
                automatically set to 10, and other values are ignored. The response is paginated at 100 per page if you
                have more than 100 mount targets.
            marker: (Optional) Opaque pagination token returned from a previous DescribeMountTargets operation (String).
                If present, it specifies to continue the list from where the previous returning call left off.
            file_system_id: (Optional) ID of the file system whose mount targets you want to list (String). It must be
                included in your request if an AccessPointId or MountTargetId is not included. Accepts either a file
                system ID or ARN as input.
            mount_target_id: (Optional) ID of the mount target that you want to have described (String). It must be
                included in your request if FileSystemId is not included. Accepts either a mount target ID or ARN as
                input.
            access_point_id: (Optional) The ID of the access point whose mount targets that you want to list. It must be
                included in your request if a FileSystemId or MountTargetId is not included in your request. Accepts
                either an access point ID or ARN as input.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2015-02-01/mount-targets"),
            query_params=[
                param[int | None]("MaxItems", max_items),
                param[str | None]("Marker", marker),
                param[str | None]("FileSystemId", file_system_id),
                param[str | None]("MountTargetId", mount_target_id),
                param[str | None]("AccessPointId", access_point_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeMountTargetsResponse],
            error_mapper=describe_mount_targets_error_mapper,
            request_options=request_options,
        )


class AsyncMountTargetsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_mount_target(
        self,
        *,
        body: MountTargets201521Request | MountTargets201521RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[MountTargetDescription, CreateMountTargetErrorBody]:
        """Creates a mount target for a file system. You can then mount the file system on EC2 instances by using the
        mount target. You can create one mount target in each Availability Zone in your VPC. All EC2 instances in a VPC
        within a given Availability Zone share a single mount target for a given file system. If you have multiple
        subnets in an Availability Zone, you create a mount target in one of the subnets. EC2 instances do not need to
        be in the same subnet as the mount target in order to access their file system. You can create only one mount
        target for a One Zone file system. You must create that mount target in the same Availability Zone in which the
        file system is located. Use the AvailabilityZoneName and AvailabiltyZoneId properties in the DescribeFileSystems
        response object to get this information. Use the subnetId associated with the file system's Availability Zone
        when creating the mount target. For more information, see Amazon EFS: How it Works. To create a mount target for
        a file system, the file system's lifecycle state must be available. For more information, see
        DescribeFileSystems. In the request, provide the following: The file system ID for which you are creating the m

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2015-02-01/mount-targets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MountTargets201521Request | MountTargets201521RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[MountTargetDescription],
            error_mapper=create_mount_target_error_mapper,
            request_options=request_options,
        )

    async def delete_mount_target(
        self, mount_target_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteMountTargetErrorBody]:
        """Deletes the specified mount target. This operation forcibly breaks any mounts of the file system by using the
        mount target that is being deleted, which might disrupt instances or applications using those mounts. To avoid
        applications getting cut off abruptly, you might consider unmounting any mounts of the mount target, if
        feasible. The operation also deletes the associated network interface. Uncommitted writes might be lost, but
        breaking a mount target using this operation does not corrupt the file system itself. The file system you
        created remains. You can mount an EC2 instance in your VPC by using another mount target. This operation
        requires permissions for the following action on the file system: elasticfilesystem:DeleteMountTarget The
        DeleteMountTarget call returns while the mount target state is still deleting. You can check the mount target
        deletion by calling the DescribeMountTargets operation, which returns a list of mount target descriptions for
        the given file system. The operation also requires permissions for the following Amazon EC2 action on the mount
        target's network interface: ec2:DeleteNetworkInterface

        Args:
            mount_target_id: The ID of the mount target to delete (String).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2015-02-01/mount-targets/{MountTargetId}"),
            path_params=[param[str]("MountTargetId", mount_target_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_mount_target_error_mapper,
            request_options=request_options,
        )

    async def describe_mount_targets(
        self,
        *,
        max_items: int | None = None,
        marker: str | None = None,
        file_system_id: str | None = None,
        mount_target_id: str | None = None,
        access_point_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeMountTargetsResponse, DescribeMountTargetsErrorBody]:
        """Returns the descriptions of all the current mount targets, or a specific mount target, for a file system.
        When requesting all of the current mount targets, the order of mount targets returned in the response is
        unspecified. This operation requires permissions for the elasticfilesystem:DescribeMountTargets action, on
        either the file system ID that you specify in FileSystemId, or on the file system of the mount target that you
        specify in MountTargetId.

        Args:
            max_items: (Optional) Maximum number of mount targets to return in the response. Currently, this number is
                automatically set to 10, and other values are ignored. The response is paginated at 100 per page if you
                have more than 100 mount targets.
            marker: (Optional) Opaque pagination token returned from a previous DescribeMountTargets operation (String).
                If present, it specifies to continue the list from where the previous returning call left off.
            file_system_id: (Optional) ID of the file system whose mount targets you want to list (String). It must be
                included in your request if an AccessPointId or MountTargetId is not included. Accepts either a file
                system ID or ARN as input.
            mount_target_id: (Optional) ID of the mount target that you want to have described (String). It must be
                included in your request if FileSystemId is not included. Accepts either a mount target ID or ARN as
                input.
            access_point_id: (Optional) The ID of the access point whose mount targets that you want to list. It must be
                included in your request if a FileSystemId or MountTargetId is not included in your request. Accepts
                either an access point ID or ARN as input.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2015-02-01/mount-targets"),
            query_params=[
                param[int | None]("MaxItems", max_items),
                param[str | None]("Marker", marker),
                param[str | None]("FileSystemId", file_system_id),
                param[str | None]("MountTargetId", mount_target_id),
                param[str | None]("AccessPointId", access_point_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeMountTargetsResponse],
            error_mapper=describe_mount_targets_error_mapper,
            request_options=request_options,
        )
