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
from ..errors.create_replication_configuration_error import (
    CreateReplicationConfigurationErrorBody,
    create_replication_configuration_error_mapper,
)
from ..errors.create_tags_error import CreateTagsErrorBody, create_tags_error_mapper
from ..errors.delete_replication_configuration_error import (
    DeleteReplicationConfigurationErrorBody,
    delete_replication_configuration_error_mapper,
)
from ..errors.delete_tags_error import DeleteTagsErrorBody, delete_tags_error_mapper
from ..errors.describe_account_preferences_error import (
    DescribeAccountPreferencesErrorBody,
    describe_account_preferences_error_mapper,
)
from ..errors.describe_backup_policy_error import DescribeBackupPolicyErrorBody, describe_backup_policy_error_mapper
from ..errors.describe_lifecycle_configuration_error import (
    DescribeLifecycleConfigurationErrorBody,
    describe_lifecycle_configuration_error_mapper,
)
from ..errors.describe_mount_target_security_groups_error import (
    DescribeMountTargetSecurityGroupsErrorBody,
    describe_mount_target_security_groups_error_mapper,
)
from ..errors.describe_tags_error import DescribeTagsErrorBody, describe_tags_error_mapper
from ..errors.modify_mount_target_security_groups_error import (
    ModifyMountTargetSecurityGroupsErrorBody,
    modify_mount_target_security_groups_error_mapper,
)
from ..errors.put_account_preferences_error import PutAccountPreferencesErrorBody, put_account_preferences_error_mapper
from ..errors.put_backup_policy_error import PutBackupPolicyErrorBody, put_backup_policy_error_mapper
from ..errors.put_lifecycle_configuration_error import (
    PutLifecycleConfigurationErrorBody,
    put_lifecycle_configuration_error_mapper,
)
from ..errors.update_file_system_protection_error import (
    UpdateFileSystemProtectionErrorBody,
    update_file_system_protection_error_mapper,
)
from ..models.account_preferences201521_request import (
    AccountPreferences201521Request,
    AccountPreferences201521RequestDict,
)
from ..models.backup_policy_description import BackupPolicyDescription
from ..models.create_tags201521_request import CreateTags201521Request, CreateTags201521RequestDict
from ..models.delete_tags201521_request import DeleteTags201521Request, DeleteTags201521RequestDict
from ..models.describe_account_preferences_response import DescribeAccountPreferencesResponse
from ..models.describe_mount_target_security_groups_response import DescribeMountTargetSecurityGroupsResponse
from ..models.describe_tags_response import DescribeTagsResponse
from ..models.enums.deletion_mode import DeletionModeOrStr
from ..models.file_system_protection_description import FileSystemProtectionDescription
from ..models.file_systems_backup_policy201521_request import (
    FileSystemsBackupPolicy201521Request,
    FileSystemsBackupPolicy201521RequestDict,
)
from ..models.file_systems_lifecycle_configuration201521_request import (
    FileSystemsLifecycleConfiguration201521Request,
    FileSystemsLifecycleConfiguration201521RequestDict,
)
from ..models.file_systems_protection201521_request import (
    FileSystemsProtection201521Request,
    FileSystemsProtection201521RequestDict,
)
from ..models.file_systems_replication_configuration201521_request import (
    FileSystemsReplicationConfiguration201521Request,
    FileSystemsReplicationConfiguration201521RequestDict,
)
from ..models.lifecycle_configuration_description import LifecycleConfigurationDescription
from ..models.mount_targets_security_groups201521_request import (
    MountTargetsSecurityGroups201521Request,
    MountTargetsSecurityGroups201521RequestDict,
)
from ..models.put_account_preferences_response import PutAccountPreferencesResponse
from ..models.replication_configuration_description import ReplicationConfigurationDescription
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def create_replication_configuration(
        self,
        source_file_system_id: str,
        *,
        body: (
            FileSystemsReplicationConfiguration201521Request
            | FileSystemsReplicationConfiguration201521RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ReplicationConfigurationDescription:
        """Creates a replication conﬁguration to either a new or existing EFS file system. For more information, see
        Amazon EFS replication in the Amazon EFS User Guide. The replication configuration specifies the following:
        Source file system – The EFS file system that you want to replicate. Destination file system – The destination
        file system to which the source file system is replicated. There can only be one destination file system in a
        replication configuration. A file system can be part of only one replication configuration. The destination
        parameters for the replication configuration depend on whether you are replicating to a new file system or to an
        existing file system, and if you are replicating across Amazon Web Services accounts. See DestinationToCreate
        for more information. This operation requires permissions for the
        elasticfilesystem:CreateReplicationConfiguration action. Additionally, other permissions are required depending
        on how you are replicating file systems. For more information, see Required permissions for replication in the
        Amazon EFS User Guide.

        Args:
            source_file_system_id: Specifies the Amazon EFS file system that you want to replicate. This file system
                cannot already be a source or destination file system in another replication configuration.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest; ThroughputLimitExceeded; UnsupportedAvailabilityZone; ValidationException
                ConflictException; IncorrectFileSystemLifeCycleState FileSystemLimitExceeded FileSystemNotFound;
                ReplicationNotFound InsufficientThroughputCapacity InternalServerError ``error`` is ``BadRequest |
                FileSystemLimitExceeded | FileSystemNotFound | ConflictException | InternalServerError |
                InsufficientThroughputCapacity | RawError``."""
        return unwrap(
            self._with_raw_response.create_replication_configuration(
                source_file_system_id, body=body, request_options=request_options
            ),
        )

    def create_tags(
        self,
        file_system_id: str,
        *,
        body: CreateTags201521Request | CreateTags201521RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """DEPRECATED - CreateTags is deprecated and not maintained. To create tags for EFS resources, use the API
        action. Creates or overwrites tags associated with a file system. Each tag is a key-value pair. If a tag key
        specified in the request already exists on the file system, this operation overwrites its value with the value
        provided in the request. If you add the Name tag to your file system, Amazon EFS returns it in the response to
        the DescribeFileSystems operation. This operation requires permission for the elasticfilesystem:CreateTags
        action.

        Args:
            file_system_id: The ID of the file system whose tags you want to modify (String). This operation modifies
                the tags only, not the file system.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest FileSystemNotFound InternalServerError ``error`` is ``BadRequest | FileSystemNotFound |
                InternalServerError | RawError``."""
        return unwrap(self._with_raw_response.create_tags(file_system_id, body=body, request_options=request_options))

    def delete_replication_configuration(
        self,
        source_file_system_id: str,
        *,
        deletion_mode: DeletionModeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes a replication configuration. Deleting a replication configuration ends the replication process. After
        a replication configuration is deleted, the destination file system becomes Writeable and its replication
        overwrite protection is re-enabled. For more information, see Delete a replication configuration. This operation
        requires permissions for the elasticfilesystem:DeleteReplicationConfiguration action.

        Args:
            source_file_system_id: The ID of the source file system in the replication configuration.
            deletion_mode: When replicating across Amazon Web Services accounts or across Amazon Web Services Regions,
                Amazon EFS deletes the replication configuration from both the source and destination account or Region
                (ALL_CONFIGURATIONS) by default. If there's a configuration or permissions issue that prevents Amazon
                EFS from deleting the replication configuration from both sides, you can use the
                LOCAL_CONFIGURATION_ONLY mode to delete the replication configuration from only the local side (the
                account or Region from which the delete is performed). Only use the LOCAL_CONFIGURATION_ONLY mode in the
                case that Amazon
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest FileSystemNotFound; ReplicationNotFound InternalServerError ``error`` is ``BadRequest |
                FileSystemNotFound | InternalServerError | RawError``."""
        return unwrap(
            self._with_raw_response.delete_replication_configuration(
                source_file_system_id, deletion_mode=deletion_mode, request_options=request_options
            ),
        )

    def delete_tags(
        self,
        file_system_id: str,
        *,
        body: DeleteTags201521Request | DeleteTags201521RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """DEPRECATED - DeleteTags is deprecated and not maintained. To remove tags from EFS resources, use the API
        action. Deletes the specified tags from a file system. If the DeleteTags request includes a tag key that doesn't
        exist, Amazon EFS ignores it and doesn't cause an error. For more information about tags and related
        restrictions, see Tag restrictions in the Billing and Cost Management User Guide. This operation requires
        permissions for the elasticfilesystem:DeleteTags action.

        Args:
            file_system_id: The ID of the file system whose tags you want to delete (String).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest FileSystemNotFound InternalServerError ``error`` is ``BadRequest | FileSystemNotFound |
                InternalServerError | RawError``."""
        return unwrap(self._with_raw_response.delete_tags(file_system_id, body=body, request_options=request_options))

    def describe_account_preferences(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeAccountPreferencesResponse:
        """Returns the account preferences settings for the Amazon Web Services account associated with the user making
        the request, in the current Amazon Web Services Region.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ``error`` is ``InternalServerError | RawError``."""
        return unwrap(self._with_raw_response.describe_account_preferences(request_options=request_options))

    def describe_backup_policy(
        self, file_system_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> BackupPolicyDescription:
        """Returns the backup policy for the specified EFS file system.

        Args:
            file_system_id: Specifies which EFS file system for which to retrieve the BackupPolicy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest; ValidationException FileSystemNotFound; PolicyNotFound InternalServerError ``error``
                is ``BadRequest | FileSystemNotFound | InternalServerError | RawError``."""
        return unwrap(self._with_raw_response.describe_backup_policy(file_system_id, request_options=request_options))

    def describe_lifecycle_configuration(
        self, file_system_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> LifecycleConfigurationDescription:
        """Returns the current LifecycleConfiguration object for the specified EFS file system. Lifecycle management
        uses the LifecycleConfiguration object to identify when to move files between storage classes. For a file system
        without a LifecycleConfiguration object, the call returns an empty array in the response. This operation
        requires permissions for the elasticfilesystem:DescribeLifecycleConfiguration operation.

        Args:
            file_system_id: The ID of the file system whose LifecycleConfiguration object you want to retrieve (String).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest FileSystemNotFound InternalServerError ``error`` is ``BadRequest | FileSystemNotFound |
                InternalServerError | RawError``."""
        return unwrap(
            self._with_raw_response.describe_lifecycle_configuration(file_system_id, request_options=request_options)
        )

    def describe_mount_target_security_groups(
        self, mount_target_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeMountTargetSecurityGroupsResponse:
        """Returns the security groups currently in effect for a mount target. This operation requires that the network
        interface of the mount target has been created and the lifecycle state of the mount target is not deleted. This
        operation requires permissions for the following actions: elasticfilesystem:DescribeMountTargetSecurityGroups
        action on the mount target's file system. ec2:DescribeNetworkInterfaceAttribute action on the mount target's
        network interface.

        Args:
            mount_target_id: The ID of the mount target whose security groups you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest IncorrectMountTargetState InternalServerError MountTargetNotFound ``error`` is
                ``BadRequest | MountTargetNotFound | IncorrectMountTargetState | InternalServerError | RawError``."""
        return unwrap(
            self._with_raw_response.describe_mount_target_security_groups(
                mount_target_id, request_options=request_options
            ),
        )

    def describe_tags(
        self,
        file_system_id: str,
        *,
        max_items: int | None = None,
        marker: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeTagsResponse:
        """DEPRECATED - The DescribeTags action is deprecated and not maintained. To view tags associated with EFS
        resources, use the ListTagsForResource API action. Returns the tags associated with a file system. The order of
        tags returned in the response of one DescribeTags call and the order of tags returned across the responses of a
        multiple-call iteration (when using pagination) is unspecified. This operation requires permissions for the
        elasticfilesystem:DescribeTags action.

        Args:
            file_system_id: The ID of the file system whose tag set you want to retrieve.
            max_items: (Optional) The maximum number of file system tags to return in the response. Currently, this
                number is automatically set to 100, and other values are ignored. The response is paginated at 100 per
                page if you have more than 100 tags.
            marker: (Optional) An opaque pagination token returned from a previous DescribeTags operation (String). If
                present, it specifies to continue the list from where the previous call left off.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest FileSystemNotFound InternalServerError ``error`` is ``BadRequest | FileSystemNotFound |
                InternalServerError | RawError``."""
        return unwrap(
            self._with_raw_response.describe_tags(
                file_system_id, max_items=max_items, marker=marker, request_options=request_options
            ),
        )

    def modify_mount_target_security_groups(
        self,
        mount_target_id: str,
        *,
        body: MountTargetsSecurityGroups201521Request | MountTargetsSecurityGroups201521RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Modifies the set of security groups in effect for a mount target. When you create a mount target, Amazon EFS
        also creates a new network interface. For more information, see CreateMountTarget. This operation replaces the
        security groups in effect for the network interface associated with a mount target, with the SecurityGroups
        provided in the request. This operation requires that the network interface of the mount target has been created
        and the lifecycle state of the mount target is not deleted. The operation requires permissions for the following
        actions: elasticfilesystem:ModifyMountTargetSecurityGroups action on the mount target's file system.
        ec2:ModifyNetworkInterfaceAttribute action on the mount target's network interface.

        Args:
            mount_target_id: The ID of the mount target whose security groups you want to modify.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest; SecurityGroupLimitExceeded; SecurityGroupNotFound IncorrectMountTargetState
                InternalServerError MountTargetNotFound ``error`` is ``BadRequest | MountTargetNotFound |
                IncorrectMountTargetState | InternalServerError | RawError``."""
        return unwrap(
            self._with_raw_response.modify_mount_target_security_groups(
                mount_target_id, body=body, request_options=request_options
            ),
        )

    def put_account_preferences(
        self,
        *,
        body: AccountPreferences201521Request | AccountPreferences201521RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutAccountPreferencesResponse:
        """Use this operation to set the account preference in the current Amazon Web Services Region to use long 17
        character (63 bit) or short 8 character (32 bit) resource IDs for new EFS file system and mount target
        resources. All existing resource IDs are not affected by any changes you make. You can set the ID preference
        during the opt-in period as EFS transitions to long resource IDs. For more information, see Managing Amazon EFS
        resource IDs. Starting in October, 2021, you will receive an error if you try to set the account preference to
        use the short 8 character format resource ID. Contact Amazon Web Services support if you receive an error and
        must use short IDs for file system and mount target resources.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest InternalServerError ``error`` is ``BadRequest | InternalServerError | RawError``."""
        return unwrap(self._with_raw_response.put_account_preferences(body=body, request_options=request_options))

    def put_backup_policy(
        self,
        file_system_id: str,
        *,
        body: FileSystemsBackupPolicy201521Request | FileSystemsBackupPolicy201521RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BackupPolicyDescription:
        """Updates the file system's backup policy. Use this action to start or stop automatic backups of the file
        system.

        Args:
            file_system_id: Specifies which EFS file system to update the backup policy for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest; ValidationException FileSystemNotFound IncorrectFileSystemLifeCycleState
                InternalServerError ``error`` is ``BadRequest | FileSystemNotFound | IncorrectFileSystemLifeCycleState |
                InternalServerError | RawError``."""
        return unwrap(
            self._with_raw_response.put_backup_policy(file_system_id, body=body, request_options=request_options)
        )

    def put_lifecycle_configuration(
        self,
        file_system_id: str,
        *,
        body: (
            FileSystemsLifecycleConfiguration201521Request | FileSystemsLifecycleConfiguration201521RequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> LifecycleConfigurationDescription:
        """Use this action to manage storage for your file system. A LifecycleConfiguration consists of one or more
        LifecyclePolicy objects that define the following: TransitionToIA – When to move files in the file system from
        primary storage (Standard storage class) into the Infrequent Access (IA) storage. TransitionToArchive – When to
        move files in the file system from their current storage class (either IA or Standard storage) into the Archive
        storage. File systems cannot transition into Archive storage before transitioning into IA storage. Therefore,
        TransitionToArchive must either not be set or must be later than TransitionToIA. The Archive storage class is
        available only for file systems that use the Elastic throughput mode and the General Purpose performance mode.
        TransitionToPrimaryStorageClass – Whether to move files in the file system back to primary storage (Standard
        storage class) after they are accessed in IA or Archive storage. For more information, see Managing file system
        storage. Each Amazon EFS file system supports one lifecycle configuration, which applies to all files in the
        file system. If a LifecycleConfiguration object already exists for the specified file system, a Put

        Args:
            file_system_id: The ID of the file system for which you are creating the LifecycleConfiguration object
                (String).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest FileSystemNotFound IncorrectFileSystemLifeCycleState InternalServerError ``error`` is
                ``BadRequest | FileSystemNotFound | IncorrectFileSystemLifeCycleState | InternalServerError |
                RawError``."""
        return unwrap(
            self._with_raw_response.put_lifecycle_configuration(
                file_system_id, body=body, request_options=request_options
            ),
        )

    def update_file_system_protection(
        self,
        file_system_id: str,
        *,
        body: FileSystemsProtection201521Request | FileSystemsProtection201521RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FileSystemProtectionDescription:
        """Updates protection on the file system. This operation requires permissions for the
        elasticfilesystem:UpdateFileSystemProtection action.

        Args:
            file_system_id: The ID of the file system to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest; ThroughputLimitExceeded FileSystemNotFound IncorrectFileSystemLifeCycleState;
                ReplicationAlreadyExists InsufficientThroughputCapacity InternalServerError TooManyRequests ``error`` is
                ``BadRequest | FileSystemNotFound | IncorrectFileSystemLifeCycleState | TooManyRequests |
                InternalServerError | InsufficientThroughputCapacity | RawError``."""
        return unwrap(
            self._with_raw_response.update_file_system_protection(
                file_system_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def create_replication_configuration(
        self,
        source_file_system_id: str,
        *,
        body: (
            FileSystemsReplicationConfiguration201521Request
            | FileSystemsReplicationConfiguration201521RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ReplicationConfigurationDescription:
        """Creates a replication conﬁguration to either a new or existing EFS file system. For more information, see
        Amazon EFS replication in the Amazon EFS User Guide. The replication configuration specifies the following:
        Source file system – The EFS file system that you want to replicate. Destination file system – The destination
        file system to which the source file system is replicated. There can only be one destination file system in a
        replication configuration. A file system can be part of only one replication configuration. The destination
        parameters for the replication configuration depend on whether you are replicating to a new file system or to an
        existing file system, and if you are replicating across Amazon Web Services accounts. See DestinationToCreate
        for more information. This operation requires permissions for the
        elasticfilesystem:CreateReplicationConfiguration action. Additionally, other permissions are required depending
        on how you are replicating file systems. For more information, see Required permissions for replication in the
        Amazon EFS User Guide.

        Args:
            source_file_system_id: Specifies the Amazon EFS file system that you want to replicate. This file system
                cannot already be a source or destination file system in another replication configuration.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest; ThroughputLimitExceeded; UnsupportedAvailabilityZone; ValidationException
                ConflictException; IncorrectFileSystemLifeCycleState FileSystemLimitExceeded FileSystemNotFound;
                ReplicationNotFound InsufficientThroughputCapacity InternalServerError ``error`` is ``BadRequest |
                FileSystemLimitExceeded | FileSystemNotFound | ConflictException | InternalServerError |
                InsufficientThroughputCapacity | RawError``."""
        return unwrap(
            await self._with_raw_response.create_replication_configuration(
                source_file_system_id, body=body, request_options=request_options
            ),
        )

    async def create_tags(
        self,
        file_system_id: str,
        *,
        body: CreateTags201521Request | CreateTags201521RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """DEPRECATED - CreateTags is deprecated and not maintained. To create tags for EFS resources, use the API
        action. Creates or overwrites tags associated with a file system. Each tag is a key-value pair. If a tag key
        specified in the request already exists on the file system, this operation overwrites its value with the value
        provided in the request. If you add the Name tag to your file system, Amazon EFS returns it in the response to
        the DescribeFileSystems operation. This operation requires permission for the elasticfilesystem:CreateTags
        action.

        Args:
            file_system_id: The ID of the file system whose tags you want to modify (String). This operation modifies
                the tags only, not the file system.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest FileSystemNotFound InternalServerError ``error`` is ``BadRequest | FileSystemNotFound |
                InternalServerError | RawError``."""
        return unwrap(
            await self._with_raw_response.create_tags(file_system_id, body=body, request_options=request_options)
        )

    async def delete_replication_configuration(
        self,
        source_file_system_id: str,
        *,
        deletion_mode: DeletionModeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes a replication configuration. Deleting a replication configuration ends the replication process. After
        a replication configuration is deleted, the destination file system becomes Writeable and its replication
        overwrite protection is re-enabled. For more information, see Delete a replication configuration. This operation
        requires permissions for the elasticfilesystem:DeleteReplicationConfiguration action.

        Args:
            source_file_system_id: The ID of the source file system in the replication configuration.
            deletion_mode: When replicating across Amazon Web Services accounts or across Amazon Web Services Regions,
                Amazon EFS deletes the replication configuration from both the source and destination account or Region
                (ALL_CONFIGURATIONS) by default. If there's a configuration or permissions issue that prevents Amazon
                EFS from deleting the replication configuration from both sides, you can use the
                LOCAL_CONFIGURATION_ONLY mode to delete the replication configuration from only the local side (the
                account or Region from which the delete is performed). Only use the LOCAL_CONFIGURATION_ONLY mode in the
                case that Amazon
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest FileSystemNotFound; ReplicationNotFound InternalServerError ``error`` is ``BadRequest |
                FileSystemNotFound | InternalServerError | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_replication_configuration(
                source_file_system_id, deletion_mode=deletion_mode, request_options=request_options
            ),
        )

    async def delete_tags(
        self,
        file_system_id: str,
        *,
        body: DeleteTags201521Request | DeleteTags201521RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """DEPRECATED - DeleteTags is deprecated and not maintained. To remove tags from EFS resources, use the API
        action. Deletes the specified tags from a file system. If the DeleteTags request includes a tag key that doesn't
        exist, Amazon EFS ignores it and doesn't cause an error. For more information about tags and related
        restrictions, see Tag restrictions in the Billing and Cost Management User Guide. This operation requires
        permissions for the elasticfilesystem:DeleteTags action.

        Args:
            file_system_id: The ID of the file system whose tags you want to delete (String).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest FileSystemNotFound InternalServerError ``error`` is ``BadRequest | FileSystemNotFound |
                InternalServerError | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_tags(file_system_id, body=body, request_options=request_options)
        )

    async def describe_account_preferences(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeAccountPreferencesResponse:
        """Returns the account preferences settings for the Amazon Web Services account associated with the user making
        the request, in the current Amazon Web Services Region.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ``error`` is ``InternalServerError | RawError``."""
        return unwrap(await self._with_raw_response.describe_account_preferences(request_options=request_options))

    async def describe_backup_policy(
        self, file_system_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> BackupPolicyDescription:
        """Returns the backup policy for the specified EFS file system.

        Args:
            file_system_id: Specifies which EFS file system for which to retrieve the BackupPolicy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest; ValidationException FileSystemNotFound; PolicyNotFound InternalServerError ``error``
                is ``BadRequest | FileSystemNotFound | InternalServerError | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_backup_policy(file_system_id, request_options=request_options)
        )

    async def describe_lifecycle_configuration(
        self, file_system_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> LifecycleConfigurationDescription:
        """Returns the current LifecycleConfiguration object for the specified EFS file system. Lifecycle management
        uses the LifecycleConfiguration object to identify when to move files between storage classes. For a file system
        without a LifecycleConfiguration object, the call returns an empty array in the response. This operation
        requires permissions for the elasticfilesystem:DescribeLifecycleConfiguration operation.

        Args:
            file_system_id: The ID of the file system whose LifecycleConfiguration object you want to retrieve (String).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest FileSystemNotFound InternalServerError ``error`` is ``BadRequest | FileSystemNotFound |
                InternalServerError | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_lifecycle_configuration(
                file_system_id, request_options=request_options
            ),
        )

    async def describe_mount_target_security_groups(
        self, mount_target_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeMountTargetSecurityGroupsResponse:
        """Returns the security groups currently in effect for a mount target. This operation requires that the network
        interface of the mount target has been created and the lifecycle state of the mount target is not deleted. This
        operation requires permissions for the following actions: elasticfilesystem:DescribeMountTargetSecurityGroups
        action on the mount target's file system. ec2:DescribeNetworkInterfaceAttribute action on the mount target's
        network interface.

        Args:
            mount_target_id: The ID of the mount target whose security groups you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest IncorrectMountTargetState InternalServerError MountTargetNotFound ``error`` is
                ``BadRequest | MountTargetNotFound | IncorrectMountTargetState | InternalServerError | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_mount_target_security_groups(
                mount_target_id, request_options=request_options
            ),
        )

    async def describe_tags(
        self,
        file_system_id: str,
        *,
        max_items: int | None = None,
        marker: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeTagsResponse:
        """DEPRECATED - The DescribeTags action is deprecated and not maintained. To view tags associated with EFS
        resources, use the ListTagsForResource API action. Returns the tags associated with a file system. The order of
        tags returned in the response of one DescribeTags call and the order of tags returned across the responses of a
        multiple-call iteration (when using pagination) is unspecified. This operation requires permissions for the
        elasticfilesystem:DescribeTags action.

        Args:
            file_system_id: The ID of the file system whose tag set you want to retrieve.
            max_items: (Optional) The maximum number of file system tags to return in the response. Currently, this
                number is automatically set to 100, and other values are ignored. The response is paginated at 100 per
                page if you have more than 100 tags.
            marker: (Optional) An opaque pagination token returned from a previous DescribeTags operation (String). If
                present, it specifies to continue the list from where the previous call left off.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest FileSystemNotFound InternalServerError ``error`` is ``BadRequest | FileSystemNotFound |
                InternalServerError | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_tags(
                file_system_id, max_items=max_items, marker=marker, request_options=request_options
            ),
        )

    async def modify_mount_target_security_groups(
        self,
        mount_target_id: str,
        *,
        body: MountTargetsSecurityGroups201521Request | MountTargetsSecurityGroups201521RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Modifies the set of security groups in effect for a mount target. When you create a mount target, Amazon EFS
        also creates a new network interface. For more information, see CreateMountTarget. This operation replaces the
        security groups in effect for the network interface associated with a mount target, with the SecurityGroups
        provided in the request. This operation requires that the network interface of the mount target has been created
        and the lifecycle state of the mount target is not deleted. The operation requires permissions for the following
        actions: elasticfilesystem:ModifyMountTargetSecurityGroups action on the mount target's file system.
        ec2:ModifyNetworkInterfaceAttribute action on the mount target's network interface.

        Args:
            mount_target_id: The ID of the mount target whose security groups you want to modify.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest; SecurityGroupLimitExceeded; SecurityGroupNotFound IncorrectMountTargetState
                InternalServerError MountTargetNotFound ``error`` is ``BadRequest | MountTargetNotFound |
                IncorrectMountTargetState | InternalServerError | RawError``."""
        return unwrap(
            await self._with_raw_response.modify_mount_target_security_groups(
                mount_target_id, body=body, request_options=request_options
            ),
        )

    async def put_account_preferences(
        self,
        *,
        body: AccountPreferences201521Request | AccountPreferences201521RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutAccountPreferencesResponse:
        """Use this operation to set the account preference in the current Amazon Web Services Region to use long 17
        character (63 bit) or short 8 character (32 bit) resource IDs for new EFS file system and mount target
        resources. All existing resource IDs are not affected by any changes you make. You can set the ID preference
        during the opt-in period as EFS transitions to long resource IDs. For more information, see Managing Amazon EFS
        resource IDs. Starting in October, 2021, you will receive an error if you try to set the account preference to
        use the short 8 character format resource ID. Contact Amazon Web Services support if you receive an error and
        must use short IDs for file system and mount target resources.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest InternalServerError ``error`` is ``BadRequest | InternalServerError | RawError``."""
        return unwrap(await self._with_raw_response.put_account_preferences(body=body, request_options=request_options))

    async def put_backup_policy(
        self,
        file_system_id: str,
        *,
        body: FileSystemsBackupPolicy201521Request | FileSystemsBackupPolicy201521RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BackupPolicyDescription:
        """Updates the file system's backup policy. Use this action to start or stop automatic backups of the file
        system.

        Args:
            file_system_id: Specifies which EFS file system to update the backup policy for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest; ValidationException FileSystemNotFound IncorrectFileSystemLifeCycleState
                InternalServerError ``error`` is ``BadRequest | FileSystemNotFound | IncorrectFileSystemLifeCycleState |
                InternalServerError | RawError``."""
        return unwrap(
            await self._with_raw_response.put_backup_policy(file_system_id, body=body, request_options=request_options)
        )

    async def put_lifecycle_configuration(
        self,
        file_system_id: str,
        *,
        body: (
            FileSystemsLifecycleConfiguration201521Request | FileSystemsLifecycleConfiguration201521RequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> LifecycleConfigurationDescription:
        """Use this action to manage storage for your file system. A LifecycleConfiguration consists of one or more
        LifecyclePolicy objects that define the following: TransitionToIA – When to move files in the file system from
        primary storage (Standard storage class) into the Infrequent Access (IA) storage. TransitionToArchive – When to
        move files in the file system from their current storage class (either IA or Standard storage) into the Archive
        storage. File systems cannot transition into Archive storage before transitioning into IA storage. Therefore,
        TransitionToArchive must either not be set or must be later than TransitionToIA. The Archive storage class is
        available only for file systems that use the Elastic throughput mode and the General Purpose performance mode.
        TransitionToPrimaryStorageClass – Whether to move files in the file system back to primary storage (Standard
        storage class) after they are accessed in IA or Archive storage. For more information, see Managing file system
        storage. Each Amazon EFS file system supports one lifecycle configuration, which applies to all files in the
        file system. If a LifecycleConfiguration object already exists for the specified file system, a Put

        Args:
            file_system_id: The ID of the file system for which you are creating the LifecycleConfiguration object
                (String).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest FileSystemNotFound IncorrectFileSystemLifeCycleState InternalServerError ``error`` is
                ``BadRequest | FileSystemNotFound | IncorrectFileSystemLifeCycleState | InternalServerError |
                RawError``."""
        return unwrap(
            await self._with_raw_response.put_lifecycle_configuration(
                file_system_id, body=body, request_options=request_options
            ),
        )

    async def update_file_system_protection(
        self,
        file_system_id: str,
        *,
        body: FileSystemsProtection201521Request | FileSystemsProtection201521RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FileSystemProtectionDescription:
        """Updates protection on the file system. This operation requires permissions for the
        elasticfilesystem:UpdateFileSystemProtection action.

        Args:
            file_system_id: The ID of the file system to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequest; ThroughputLimitExceeded FileSystemNotFound IncorrectFileSystemLifeCycleState;
                ReplicationAlreadyExists InsufficientThroughputCapacity InternalServerError TooManyRequests ``error`` is
                ``BadRequest | FileSystemNotFound | IncorrectFileSystemLifeCycleState | TooManyRequests |
                InternalServerError | InsufficientThroughputCapacity | RawError``."""
        return unwrap(
            await self._with_raw_response.update_file_system_protection(
                file_system_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_replication_configuration(
        self,
        source_file_system_id: str,
        *,
        body: (
            FileSystemsReplicationConfiguration201521Request
            | FileSystemsReplicationConfiguration201521RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ReplicationConfigurationDescription, CreateReplicationConfigurationErrorBody]:
        """Creates a replication conﬁguration to either a new or existing EFS file system. For more information, see
        Amazon EFS replication in the Amazon EFS User Guide. The replication configuration specifies the following:
        Source file system – The EFS file system that you want to replicate. Destination file system – The destination
        file system to which the source file system is replicated. There can only be one destination file system in a
        replication configuration. A file system can be part of only one replication configuration. The destination
        parameters for the replication configuration depend on whether you are replicating to a new file system or to an
        existing file system, and if you are replicating across Amazon Web Services accounts. See DestinationToCreate
        for more information. This operation requires permissions for the
        elasticfilesystem:CreateReplicationConfiguration action. Additionally, other permissions are required depending
        on how you are replicating file systems. For more information, see Required permissions for replication in the
        Amazon EFS User Guide.

        Args:
            source_file_system_id: Specifies the Amazon EFS file system that you want to replicate. This file system
                cannot already be a source or destination file system in another replication configuration.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/2015-02-01/file-systems/{SourceFileSystemId}/replication-configuration"
            ),
            path_params=[param[str]("SourceFileSystemId", source_file_system_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    FileSystemsReplicationConfiguration201521Request
                    | FileSystemsReplicationConfiguration201521RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ReplicationConfigurationDescription],
            error_mapper=create_replication_configuration_error_mapper,
            request_options=request_options,
        )

    def create_tags(
        self,
        file_system_id: str,
        *,
        body: CreateTags201521Request | CreateTags201521RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, CreateTagsErrorBody]:
        """DEPRECATED - CreateTags is deprecated and not maintained. To create tags for EFS resources, use the API
        action. Creates or overwrites tags associated with a file system. Each tag is a key-value pair. If a tag key
        specified in the request already exists on the file system, this operation overwrites its value with the value
        provided in the request. If you add the Name tag to your file system, Amazon EFS returns it in the response to
        the DescribeFileSystems operation. This operation requires permission for the elasticfilesystem:CreateTags
        action.

        Args:
            file_system_id: The ID of the file system whose tags you want to modify (String). This operation modifies
                the tags only, not the file system.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2015-02-01/create-tags/{FileSystemId}"),
            path_params=[param[str]("FileSystemId", file_system_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateTags201521Request | CreateTags201521RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=create_tags_error_mapper,
            request_options=request_options,
        )

    def delete_replication_configuration(
        self,
        source_file_system_id: str,
        *,
        deletion_mode: DeletionModeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteReplicationConfigurationErrorBody]:
        """Deletes a replication configuration. Deleting a replication configuration ends the replication process. After
        a replication configuration is deleted, the destination file system becomes Writeable and its replication
        overwrite protection is re-enabled. For more information, see Delete a replication configuration. This operation
        requires permissions for the elasticfilesystem:DeleteReplicationConfiguration action.

        Args:
            source_file_system_id: The ID of the source file system in the replication configuration.
            deletion_mode: When replicating across Amazon Web Services accounts or across Amazon Web Services Regions,
                Amazon EFS deletes the replication configuration from both the source and destination account or Region
                (ALL_CONFIGURATIONS) by default. If there's a configuration or permissions issue that prevents Amazon
                EFS from deleting the replication configuration from both sides, you can use the
                LOCAL_CONFIGURATION_ONLY mode to delete the replication configuration from only the local side (the
                account or Region from which the delete is performed). Only use the LOCAL_CONFIGURATION_ONLY mode in the
                case that Amazon
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/2015-02-01/file-systems/{SourceFileSystemId}/replication-configuration"
            ),
            path_params=[param[str]("SourceFileSystemId", source_file_system_id)],
            query_params=[param[DeletionModeOrStr | None]("deletionMode", deletion_mode)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_replication_configuration_error_mapper,
            request_options=request_options,
        )

    def delete_tags(
        self,
        file_system_id: str,
        *,
        body: DeleteTags201521Request | DeleteTags201521RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteTagsErrorBody]:
        """DEPRECATED - DeleteTags is deprecated and not maintained. To remove tags from EFS resources, use the API
        action. Deletes the specified tags from a file system. If the DeleteTags request includes a tag key that doesn't
        exist, Amazon EFS ignores it and doesn't cause an error. For more information about tags and related
        restrictions, see Tag restrictions in the Billing and Cost Management User Guide. This operation requires
        permissions for the elasticfilesystem:DeleteTags action.

        Args:
            file_system_id: The ID of the file system whose tags you want to delete (String).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2015-02-01/delete-tags/{FileSystemId}"),
            path_params=[param[str]("FileSystemId", file_system_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteTags201521Request | DeleteTags201521RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_tags_error_mapper,
            request_options=request_options,
        )

    def describe_account_preferences(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeAccountPreferencesResponse, DescribeAccountPreferencesErrorBody]:
        """Returns the account preferences settings for the Amazon Web Services account associated with the user making
        the request, in the current Amazon Web Services Region.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2015-02-01/account-preferences"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeAccountPreferencesResponse],
            error_mapper=describe_account_preferences_error_mapper,
            request_options=request_options,
        )

    def describe_backup_policy(
        self, file_system_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[BackupPolicyDescription, DescribeBackupPolicyErrorBody]:
        """Returns the backup policy for the specified EFS file system.

        Args:
            file_system_id: Specifies which EFS file system for which to retrieve the BackupPolicy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2015-02-01/file-systems/{FileSystemId}/backup-policy"),
            path_params=[param[str]("FileSystemId", file_system_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BackupPolicyDescription],
            error_mapper=describe_backup_policy_error_mapper,
            request_options=request_options,
        )

    def describe_lifecycle_configuration(
        self, file_system_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[LifecycleConfigurationDescription, DescribeLifecycleConfigurationErrorBody]:
        """Returns the current LifecycleConfiguration object for the specified EFS file system. Lifecycle management
        uses the LifecycleConfiguration object to identify when to move files between storage classes. For a file system
        without a LifecycleConfiguration object, the call returns an empty array in the response. This operation
        requires permissions for the elasticfilesystem:DescribeLifecycleConfiguration operation.

        Args:
            file_system_id: The ID of the file system whose LifecycleConfiguration object you want to retrieve (String).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2015-02-01/file-systems/{FileSystemId}/lifecycle-configuration"),
            path_params=[param[str]("FileSystemId", file_system_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[LifecycleConfigurationDescription],
            error_mapper=describe_lifecycle_configuration_error_mapper,
            request_options=request_options,
        )

    def describe_mount_target_security_groups(
        self, mount_target_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeMountTargetSecurityGroupsResponse, DescribeMountTargetSecurityGroupsErrorBody]:
        """Returns the security groups currently in effect for a mount target. This operation requires that the network
        interface of the mount target has been created and the lifecycle state of the mount target is not deleted. This
        operation requires permissions for the following actions: elasticfilesystem:DescribeMountTargetSecurityGroups
        action on the mount target's file system. ec2:DescribeNetworkInterfaceAttribute action on the mount target's
        network interface.

        Args:
            mount_target_id: The ID of the mount target whose security groups you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2015-02-01/mount-targets/{MountTargetId}/security-groups"),
            path_params=[param[str]("MountTargetId", mount_target_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeMountTargetSecurityGroupsResponse],
            error_mapper=describe_mount_target_security_groups_error_mapper,
            request_options=request_options,
        )

    def describe_tags(
        self,
        file_system_id: str,
        *,
        max_items: int | None = None,
        marker: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeTagsResponse, DescribeTagsErrorBody]:
        """DEPRECATED - The DescribeTags action is deprecated and not maintained. To view tags associated with EFS
        resources, use the ListTagsForResource API action. Returns the tags associated with a file system. The order of
        tags returned in the response of one DescribeTags call and the order of tags returned across the responses of a
        multiple-call iteration (when using pagination) is unspecified. This operation requires permissions for the
        elasticfilesystem:DescribeTags action.

        Args:
            file_system_id: The ID of the file system whose tag set you want to retrieve.
            max_items: (Optional) The maximum number of file system tags to return in the response. Currently, this
                number is automatically set to 100, and other values are ignored. The response is paginated at 100 per
                page if you have more than 100 tags.
            marker: (Optional) An opaque pagination token returned from a previous DescribeTags operation (String). If
                present, it specifies to continue the list from where the previous call left off.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2015-02-01/tags/{FileSystemId}"),
            path_params=[param[str]("FileSystemId", file_system_id)],
            query_params=[param[int | None]("MaxItems", max_items), param[str | None]("Marker", marker)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeTagsResponse],
            error_mapper=describe_tags_error_mapper,
            request_options=request_options,
        )

    def modify_mount_target_security_groups(
        self,
        mount_target_id: str,
        *,
        body: MountTargetsSecurityGroups201521Request | MountTargetsSecurityGroups201521RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, ModifyMountTargetSecurityGroupsErrorBody]:
        """Modifies the set of security groups in effect for a mount target. When you create a mount target, Amazon EFS
        also creates a new network interface. For more information, see CreateMountTarget. This operation replaces the
        security groups in effect for the network interface associated with a mount target, with the SecurityGroups
        provided in the request. This operation requires that the network interface of the mount target has been created
        and the lifecycle state of the mount target is not deleted. The operation requires permissions for the following
        actions: elasticfilesystem:ModifyMountTargetSecurityGroups action on the mount target's file system.
        ec2:ModifyNetworkInterfaceAttribute action on the mount target's network interface.

        Args:
            mount_target_id: The ID of the mount target whose security groups you want to modify.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/2015-02-01/mount-targets/{MountTargetId}/security-groups"),
            path_params=[param[str]("MountTargetId", mount_target_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                MountTargetsSecurityGroups201521Request | MountTargetsSecurityGroups201521RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=modify_mount_target_security_groups_error_mapper,
            request_options=request_options,
        )

    def put_account_preferences(
        self,
        *,
        body: AccountPreferences201521Request | AccountPreferences201521RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutAccountPreferencesResponse, PutAccountPreferencesErrorBody]:
        """Use this operation to set the account preference in the current Amazon Web Services Region to use long 17
        character (63 bit) or short 8 character (32 bit) resource IDs for new EFS file system and mount target
        resources. All existing resource IDs are not affected by any changes you make. You can set the ID preference
        during the opt-in period as EFS transitions to long resource IDs. For more information, see Managing Amazon EFS
        resource IDs. Starting in October, 2021, you will receive an error if you try to set the account preference to
        use the short 8 character format resource ID. Contact Amazon Web Services support if you receive an error and
        must use short IDs for file system and mount target resources.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/2015-02-01/account-preferences"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AccountPreferences201521Request | AccountPreferences201521RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutAccountPreferencesResponse],
            error_mapper=put_account_preferences_error_mapper,
            request_options=request_options,
        )

    def put_backup_policy(
        self,
        file_system_id: str,
        *,
        body: FileSystemsBackupPolicy201521Request | FileSystemsBackupPolicy201521RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BackupPolicyDescription, PutBackupPolicyErrorBody]:
        """Updates the file system's backup policy. Use this action to start or stop automatic backups of the file
        system.

        Args:
            file_system_id: Specifies which EFS file system to update the backup policy for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/2015-02-01/file-systems/{FileSystemId}/backup-policy"),
            path_params=[param[str]("FileSystemId", file_system_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FileSystemsBackupPolicy201521Request | FileSystemsBackupPolicy201521RequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BackupPolicyDescription],
            error_mapper=put_backup_policy_error_mapper,
            request_options=request_options,
        )

    def put_lifecycle_configuration(
        self,
        file_system_id: str,
        *,
        body: (
            FileSystemsLifecycleConfiguration201521Request | FileSystemsLifecycleConfiguration201521RequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[LifecycleConfigurationDescription, PutLifecycleConfigurationErrorBody]:
        """Use this action to manage storage for your file system. A LifecycleConfiguration consists of one or more
        LifecyclePolicy objects that define the following: TransitionToIA – When to move files in the file system from
        primary storage (Standard storage class) into the Infrequent Access (IA) storage. TransitionToArchive – When to
        move files in the file system from their current storage class (either IA or Standard storage) into the Archive
        storage. File systems cannot transition into Archive storage before transitioning into IA storage. Therefore,
        TransitionToArchive must either not be set or must be later than TransitionToIA. The Archive storage class is
        available only for file systems that use the Elastic throughput mode and the General Purpose performance mode.
        TransitionToPrimaryStorageClass – Whether to move files in the file system back to primary storage (Standard
        storage class) after they are accessed in IA or Archive storage. For more information, see Managing file system
        storage. Each Amazon EFS file system supports one lifecycle configuration, which applies to all files in the
        file system. If a LifecycleConfiguration object already exists for the specified file system, a Put

        Args:
            file_system_id: The ID of the file system for which you are creating the LifecycleConfiguration object
                (String).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/2015-02-01/file-systems/{FileSystemId}/lifecycle-configuration"),
            path_params=[param[str]("FileSystemId", file_system_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    FileSystemsLifecycleConfiguration201521Request
                    | FileSystemsLifecycleConfiguration201521RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[LifecycleConfigurationDescription],
            error_mapper=put_lifecycle_configuration_error_mapper,
            request_options=request_options,
        )

    def update_file_system_protection(
        self,
        file_system_id: str,
        *,
        body: FileSystemsProtection201521Request | FileSystemsProtection201521RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FileSystemProtectionDescription, UpdateFileSystemProtectionErrorBody]:
        """Updates protection on the file system. This operation requires permissions for the
        elasticfilesystem:UpdateFileSystemProtection action.

        Args:
            file_system_id: The ID of the file system to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/2015-02-01/file-systems/{FileSystemId}/protection"),
            path_params=[param[str]("FileSystemId", file_system_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FileSystemsProtection201521Request | FileSystemsProtection201521RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[FileSystemProtectionDescription],
            error_mapper=update_file_system_protection_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_replication_configuration(
        self,
        source_file_system_id: str,
        *,
        body: (
            FileSystemsReplicationConfiguration201521Request
            | FileSystemsReplicationConfiguration201521RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ReplicationConfigurationDescription, CreateReplicationConfigurationErrorBody]:
        """Creates a replication conﬁguration to either a new or existing EFS file system. For more information, see
        Amazon EFS replication in the Amazon EFS User Guide. The replication configuration specifies the following:
        Source file system – The EFS file system that you want to replicate. Destination file system – The destination
        file system to which the source file system is replicated. There can only be one destination file system in a
        replication configuration. A file system can be part of only one replication configuration. The destination
        parameters for the replication configuration depend on whether you are replicating to a new file system or to an
        existing file system, and if you are replicating across Amazon Web Services accounts. See DestinationToCreate
        for more information. This operation requires permissions for the
        elasticfilesystem:CreateReplicationConfiguration action. Additionally, other permissions are required depending
        on how you are replicating file systems. For more information, see Required permissions for replication in the
        Amazon EFS User Guide.

        Args:
            source_file_system_id: Specifies the Amazon EFS file system that you want to replicate. This file system
                cannot already be a source or destination file system in another replication configuration.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/2015-02-01/file-systems/{SourceFileSystemId}/replication-configuration"
            ),
            path_params=[param[str]("SourceFileSystemId", source_file_system_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    FileSystemsReplicationConfiguration201521Request
                    | FileSystemsReplicationConfiguration201521RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ReplicationConfigurationDescription],
            error_mapper=create_replication_configuration_error_mapper,
            request_options=request_options,
        )

    async def create_tags(
        self,
        file_system_id: str,
        *,
        body: CreateTags201521Request | CreateTags201521RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, CreateTagsErrorBody]:
        """DEPRECATED - CreateTags is deprecated and not maintained. To create tags for EFS resources, use the API
        action. Creates or overwrites tags associated with a file system. Each tag is a key-value pair. If a tag key
        specified in the request already exists on the file system, this operation overwrites its value with the value
        provided in the request. If you add the Name tag to your file system, Amazon EFS returns it in the response to
        the DescribeFileSystems operation. This operation requires permission for the elasticfilesystem:CreateTags
        action.

        Args:
            file_system_id: The ID of the file system whose tags you want to modify (String). This operation modifies
                the tags only, not the file system.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2015-02-01/create-tags/{FileSystemId}"),
            path_params=[param[str]("FileSystemId", file_system_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateTags201521Request | CreateTags201521RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=create_tags_error_mapper,
            request_options=request_options,
        )

    async def delete_replication_configuration(
        self,
        source_file_system_id: str,
        *,
        deletion_mode: DeletionModeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteReplicationConfigurationErrorBody]:
        """Deletes a replication configuration. Deleting a replication configuration ends the replication process. After
        a replication configuration is deleted, the destination file system becomes Writeable and its replication
        overwrite protection is re-enabled. For more information, see Delete a replication configuration. This operation
        requires permissions for the elasticfilesystem:DeleteReplicationConfiguration action.

        Args:
            source_file_system_id: The ID of the source file system in the replication configuration.
            deletion_mode: When replicating across Amazon Web Services accounts or across Amazon Web Services Regions,
                Amazon EFS deletes the replication configuration from both the source and destination account or Region
                (ALL_CONFIGURATIONS) by default. If there's a configuration or permissions issue that prevents Amazon
                EFS from deleting the replication configuration from both sides, you can use the
                LOCAL_CONFIGURATION_ONLY mode to delete the replication configuration from only the local side (the
                account or Region from which the delete is performed). Only use the LOCAL_CONFIGURATION_ONLY mode in the
                case that Amazon
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/2015-02-01/file-systems/{SourceFileSystemId}/replication-configuration"
            ),
            path_params=[param[str]("SourceFileSystemId", source_file_system_id)],
            query_params=[param[DeletionModeOrStr | None]("deletionMode", deletion_mode)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_replication_configuration_error_mapper,
            request_options=request_options,
        )

    async def delete_tags(
        self,
        file_system_id: str,
        *,
        body: DeleteTags201521Request | DeleteTags201521RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteTagsErrorBody]:
        """DEPRECATED - DeleteTags is deprecated and not maintained. To remove tags from EFS resources, use the API
        action. Deletes the specified tags from a file system. If the DeleteTags request includes a tag key that doesn't
        exist, Amazon EFS ignores it and doesn't cause an error. For more information about tags and related
        restrictions, see Tag restrictions in the Billing and Cost Management User Guide. This operation requires
        permissions for the elasticfilesystem:DeleteTags action.

        Args:
            file_system_id: The ID of the file system whose tags you want to delete (String).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2015-02-01/delete-tags/{FileSystemId}"),
            path_params=[param[str]("FileSystemId", file_system_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteTags201521Request | DeleteTags201521RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_tags_error_mapper,
            request_options=request_options,
        )

    async def describe_account_preferences(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeAccountPreferencesResponse, DescribeAccountPreferencesErrorBody]:
        """Returns the account preferences settings for the Amazon Web Services account associated with the user making
        the request, in the current Amazon Web Services Region.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2015-02-01/account-preferences"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeAccountPreferencesResponse],
            error_mapper=describe_account_preferences_error_mapper,
            request_options=request_options,
        )

    async def describe_backup_policy(
        self, file_system_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[BackupPolicyDescription, DescribeBackupPolicyErrorBody]:
        """Returns the backup policy for the specified EFS file system.

        Args:
            file_system_id: Specifies which EFS file system for which to retrieve the BackupPolicy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2015-02-01/file-systems/{FileSystemId}/backup-policy"),
            path_params=[param[str]("FileSystemId", file_system_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BackupPolicyDescription],
            error_mapper=describe_backup_policy_error_mapper,
            request_options=request_options,
        )

    async def describe_lifecycle_configuration(
        self, file_system_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[LifecycleConfigurationDescription, DescribeLifecycleConfigurationErrorBody]:
        """Returns the current LifecycleConfiguration object for the specified EFS file system. Lifecycle management
        uses the LifecycleConfiguration object to identify when to move files between storage classes. For a file system
        without a LifecycleConfiguration object, the call returns an empty array in the response. This operation
        requires permissions for the elasticfilesystem:DescribeLifecycleConfiguration operation.

        Args:
            file_system_id: The ID of the file system whose LifecycleConfiguration object you want to retrieve (String).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2015-02-01/file-systems/{FileSystemId}/lifecycle-configuration"),
            path_params=[param[str]("FileSystemId", file_system_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[LifecycleConfigurationDescription],
            error_mapper=describe_lifecycle_configuration_error_mapper,
            request_options=request_options,
        )

    async def describe_mount_target_security_groups(
        self, mount_target_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeMountTargetSecurityGroupsResponse, DescribeMountTargetSecurityGroupsErrorBody]:
        """Returns the security groups currently in effect for a mount target. This operation requires that the network
        interface of the mount target has been created and the lifecycle state of the mount target is not deleted. This
        operation requires permissions for the following actions: elasticfilesystem:DescribeMountTargetSecurityGroups
        action on the mount target's file system. ec2:DescribeNetworkInterfaceAttribute action on the mount target's
        network interface.

        Args:
            mount_target_id: The ID of the mount target whose security groups you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2015-02-01/mount-targets/{MountTargetId}/security-groups"),
            path_params=[param[str]("MountTargetId", mount_target_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeMountTargetSecurityGroupsResponse],
            error_mapper=describe_mount_target_security_groups_error_mapper,
            request_options=request_options,
        )

    async def describe_tags(
        self,
        file_system_id: str,
        *,
        max_items: int | None = None,
        marker: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeTagsResponse, DescribeTagsErrorBody]:
        """DEPRECATED - The DescribeTags action is deprecated and not maintained. To view tags associated with EFS
        resources, use the ListTagsForResource API action. Returns the tags associated with a file system. The order of
        tags returned in the response of one DescribeTags call and the order of tags returned across the responses of a
        multiple-call iteration (when using pagination) is unspecified. This operation requires permissions for the
        elasticfilesystem:DescribeTags action.

        Args:
            file_system_id: The ID of the file system whose tag set you want to retrieve.
            max_items: (Optional) The maximum number of file system tags to return in the response. Currently, this
                number is automatically set to 100, and other values are ignored. The response is paginated at 100 per
                page if you have more than 100 tags.
            marker: (Optional) An opaque pagination token returned from a previous DescribeTags operation (String). If
                present, it specifies to continue the list from where the previous call left off.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2015-02-01/tags/{FileSystemId}"),
            path_params=[param[str]("FileSystemId", file_system_id)],
            query_params=[param[int | None]("MaxItems", max_items), param[str | None]("Marker", marker)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeTagsResponse],
            error_mapper=describe_tags_error_mapper,
            request_options=request_options,
        )

    async def modify_mount_target_security_groups(
        self,
        mount_target_id: str,
        *,
        body: MountTargetsSecurityGroups201521Request | MountTargetsSecurityGroups201521RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, ModifyMountTargetSecurityGroupsErrorBody]:
        """Modifies the set of security groups in effect for a mount target. When you create a mount target, Amazon EFS
        also creates a new network interface. For more information, see CreateMountTarget. This operation replaces the
        security groups in effect for the network interface associated with a mount target, with the SecurityGroups
        provided in the request. This operation requires that the network interface of the mount target has been created
        and the lifecycle state of the mount target is not deleted. The operation requires permissions for the following
        actions: elasticfilesystem:ModifyMountTargetSecurityGroups action on the mount target's file system.
        ec2:ModifyNetworkInterfaceAttribute action on the mount target's network interface.

        Args:
            mount_target_id: The ID of the mount target whose security groups you want to modify.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/2015-02-01/mount-targets/{MountTargetId}/security-groups"),
            path_params=[param[str]("MountTargetId", mount_target_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                MountTargetsSecurityGroups201521Request | MountTargetsSecurityGroups201521RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=modify_mount_target_security_groups_error_mapper,
            request_options=request_options,
        )

    async def put_account_preferences(
        self,
        *,
        body: AccountPreferences201521Request | AccountPreferences201521RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutAccountPreferencesResponse, PutAccountPreferencesErrorBody]:
        """Use this operation to set the account preference in the current Amazon Web Services Region to use long 17
        character (63 bit) or short 8 character (32 bit) resource IDs for new EFS file system and mount target
        resources. All existing resource IDs are not affected by any changes you make. You can set the ID preference
        during the opt-in period as EFS transitions to long resource IDs. For more information, see Managing Amazon EFS
        resource IDs. Starting in October, 2021, you will receive an error if you try to set the account preference to
        use the short 8 character format resource ID. Contact Amazon Web Services support if you receive an error and
        must use short IDs for file system and mount target resources.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/2015-02-01/account-preferences"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AccountPreferences201521Request | AccountPreferences201521RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutAccountPreferencesResponse],
            error_mapper=put_account_preferences_error_mapper,
            request_options=request_options,
        )

    async def put_backup_policy(
        self,
        file_system_id: str,
        *,
        body: FileSystemsBackupPolicy201521Request | FileSystemsBackupPolicy201521RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BackupPolicyDescription, PutBackupPolicyErrorBody]:
        """Updates the file system's backup policy. Use this action to start or stop automatic backups of the file
        system.

        Args:
            file_system_id: Specifies which EFS file system to update the backup policy for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/2015-02-01/file-systems/{FileSystemId}/backup-policy"),
            path_params=[param[str]("FileSystemId", file_system_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FileSystemsBackupPolicy201521Request | FileSystemsBackupPolicy201521RequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BackupPolicyDescription],
            error_mapper=put_backup_policy_error_mapper,
            request_options=request_options,
        )

    async def put_lifecycle_configuration(
        self,
        file_system_id: str,
        *,
        body: (
            FileSystemsLifecycleConfiguration201521Request | FileSystemsLifecycleConfiguration201521RequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[LifecycleConfigurationDescription, PutLifecycleConfigurationErrorBody]:
        """Use this action to manage storage for your file system. A LifecycleConfiguration consists of one or more
        LifecyclePolicy objects that define the following: TransitionToIA – When to move files in the file system from
        primary storage (Standard storage class) into the Infrequent Access (IA) storage. TransitionToArchive – When to
        move files in the file system from their current storage class (either IA or Standard storage) into the Archive
        storage. File systems cannot transition into Archive storage before transitioning into IA storage. Therefore,
        TransitionToArchive must either not be set or must be later than TransitionToIA. The Archive storage class is
        available only for file systems that use the Elastic throughput mode and the General Purpose performance mode.
        TransitionToPrimaryStorageClass – Whether to move files in the file system back to primary storage (Standard
        storage class) after they are accessed in IA or Archive storage. For more information, see Managing file system
        storage. Each Amazon EFS file system supports one lifecycle configuration, which applies to all files in the
        file system. If a LifecycleConfiguration object already exists for the specified file system, a Put

        Args:
            file_system_id: The ID of the file system for which you are creating the LifecycleConfiguration object
                (String).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/2015-02-01/file-systems/{FileSystemId}/lifecycle-configuration"),
            path_params=[param[str]("FileSystemId", file_system_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    FileSystemsLifecycleConfiguration201521Request
                    | FileSystemsLifecycleConfiguration201521RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[LifecycleConfigurationDescription],
            error_mapper=put_lifecycle_configuration_error_mapper,
            request_options=request_options,
        )

    async def update_file_system_protection(
        self,
        file_system_id: str,
        *,
        body: FileSystemsProtection201521Request | FileSystemsProtection201521RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FileSystemProtectionDescription, UpdateFileSystemProtectionErrorBody]:
        """Updates protection on the file system. This operation requires permissions for the
        elasticfilesystem:UpdateFileSystemProtection action.

        Args:
            file_system_id: The ID of the file system to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/2015-02-01/file-systems/{FileSystemId}/protection"),
            path_params=[param[str]("FileSystemId", file_system_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FileSystemsProtection201521Request | FileSystemsProtection201521RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[FileSystemProtectionDescription],
            error_mapper=update_file_system_protection_error_mapper,
            request_options=request_options,
        )
