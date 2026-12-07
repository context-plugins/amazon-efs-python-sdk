<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_efs/apis/operations.py` · 14 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.create_replication_configuration

- **Route**: `POST /2015-02-01/file-systems/{SourceFileSystemId}/replication-configuration`
- **Auth**: `sigv4`
- **Signature**: `def create_replication_configuration(source_file_system_id: str, *, body: FileSystemsReplicationConfiguration201521Request | FileSystemsReplicationConfiguration201521RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `source_file_system_id`
- **Params**: `source_file_system_id` — path `SourceFileSystemId` · `body` — JSON body
- **Returns (parsed)**: `ReplicationConfigurationDescription`
- **Returns (raw)**: `ApiResult[ReplicationConfigurationDescription, CreateReplicationConfigurationErrorBody]`
- **Error**: `CreateReplicationConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequest` [400] · `FileSystemLimitExceeded` [403] · `FileSystemNotFound` [404] · `ConflictException` [409] · `InternalServerError` [500] · `InsufficientThroughputCapacity` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FileSystemsReplicationConfiguration201521Request` | `amazon_efs/models/file_systems_replication_configuration201521_request.py` |
| `FileSystemsReplicationConfiguration201521RequestDict` | `amazon_efs/models/file_systems_replication_configuration201521_request.py` |
| `ReplicationConfigurationDescription` | `amazon_efs/models/replication_configuration_description.py` |
| `CreateReplicationConfigurationErrorBody` | `amazon_efs/errors/create_replication_configuration_error.py` |
| `BadRequest` | `amazon_efs/models/bad_request.py` |
| `FileSystemLimitExceeded` | `amazon_efs/models/file_system_limit_exceeded.py` |
| `FileSystemNotFound` | `amazon_efs/models/file_system_not_found.py` |
| `ConflictException` | `amazon_efs/models/conflict_exception.py` |
| `InternalServerError` | `amazon_efs/models/internal_server_error.py` |
| `InsufficientThroughputCapacity` | `amazon_efs/models/insufficient_throughput_capacity.py` |

### client.operations.create_tags

- **Route**: `POST /2015-02-01/create-tags/{FileSystemId}`
- **Auth**: `sigv4`
- **Signature**: `def create_tags(file_system_id: str, *, body: CreateTags201521Request | CreateTags201521RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `file_system_id`
- **Params**: `file_system_id` — path `FileSystemId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, CreateTagsErrorBody]`
- **Error**: `CreateTagsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequest` [400] · `FileSystemNotFound` [404] · `InternalServerError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateTags201521Request` | `amazon_efs/models/create_tags201521_request.py` |
| `CreateTags201521RequestDict` | `amazon_efs/models/create_tags201521_request.py` |
| `CreateTagsErrorBody` | `amazon_efs/errors/create_tags_error.py` |
| `BadRequest` | `amazon_efs/models/bad_request.py` |
| `FileSystemNotFound` | `amazon_efs/models/file_system_not_found.py` |
| `InternalServerError` | `amazon_efs/models/internal_server_error.py` |

### client.operations.delete_replication_configuration

- **Route**: `DELETE /2015-02-01/file-systems/{SourceFileSystemId}/replication-configuration`
- **Auth**: `sigv4`
- **Signature**: `def delete_replication_configuration(source_file_system_id: str, *, deletion_mode: DeletionModeOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `source_file_system_id`
- **Params**: `source_file_system_id` — path `SourceFileSystemId` · `deletion_mode` — query `deletionMode`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteReplicationConfigurationErrorBody]`
- **Error**: `DeleteReplicationConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequest` [400] · `FileSystemNotFound` [404] · `InternalServerError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletionModeOrStr` | `amazon_efs/models/enums/deletion_mode.py` |
| `DeleteReplicationConfigurationErrorBody` | `amazon_efs/errors/delete_replication_configuration_error.py` |
| `BadRequest` | `amazon_efs/models/bad_request.py` |
| `FileSystemNotFound` | `amazon_efs/models/file_system_not_found.py` |
| `InternalServerError` | `amazon_efs/models/internal_server_error.py` |

### client.operations.delete_tags

- **Route**: `POST /2015-02-01/delete-tags/{FileSystemId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_tags(file_system_id: str, *, body: DeleteTags201521Request | DeleteTags201521RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `file_system_id`
- **Params**: `file_system_id` — path `FileSystemId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteTagsErrorBody]`
- **Error**: `DeleteTagsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequest` [400] · `FileSystemNotFound` [404] · `InternalServerError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteTags201521Request` | `amazon_efs/models/delete_tags201521_request.py` |
| `DeleteTags201521RequestDict` | `amazon_efs/models/delete_tags201521_request.py` |
| `DeleteTagsErrorBody` | `amazon_efs/errors/delete_tags_error.py` |
| `BadRequest` | `amazon_efs/models/bad_request.py` |
| `FileSystemNotFound` | `amazon_efs/models/file_system_not_found.py` |
| `InternalServerError` | `amazon_efs/models/internal_server_error.py` |

### client.operations.describe_account_preferences

- **Route**: `GET /2015-02-01/account-preferences`
- **Auth**: `sigv4`
- **Signature**: `def describe_account_preferences(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `DescribeAccountPreferencesResponse`
- **Returns (raw)**: `ApiResult[DescribeAccountPreferencesResponse, DescribeAccountPreferencesErrorBody]`
- **Error**: `DescribeAccountPreferencesErrorBody` — **Case A (typed)**
- **Error arms**: `InternalServerError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeAccountPreferencesResponse` | `amazon_efs/models/describe_account_preferences_response.py` |
| `DescribeAccountPreferencesErrorBody` | `amazon_efs/errors/describe_account_preferences_error.py` |
| `InternalServerError` | `amazon_efs/models/internal_server_error.py` |

### client.operations.describe_backup_policy

- **Route**: `GET /2015-02-01/file-systems/{FileSystemId}/backup-policy`
- **Auth**: `sigv4`
- **Signature**: `def describe_backup_policy(file_system_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `file_system_id`
- **Params**: `file_system_id` — path `FileSystemId`
- **Returns (parsed)**: `BackupPolicyDescription`
- **Returns (raw)**: `ApiResult[BackupPolicyDescription, DescribeBackupPolicyErrorBody]`
- **Error**: `DescribeBackupPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequest` [400] · `FileSystemNotFound` [404] · `InternalServerError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BackupPolicyDescription` | `amazon_efs/models/backup_policy_description.py` |
| `DescribeBackupPolicyErrorBody` | `amazon_efs/errors/describe_backup_policy_error.py` |
| `BadRequest` | `amazon_efs/models/bad_request.py` |
| `FileSystemNotFound` | `amazon_efs/models/file_system_not_found.py` |
| `InternalServerError` | `amazon_efs/models/internal_server_error.py` |

### client.operations.describe_lifecycle_configuration

- **Route**: `GET /2015-02-01/file-systems/{FileSystemId}/lifecycle-configuration`
- **Auth**: `sigv4`
- **Signature**: `def describe_lifecycle_configuration(file_system_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `file_system_id`
- **Params**: `file_system_id` — path `FileSystemId`
- **Returns (parsed)**: `LifecycleConfigurationDescription`
- **Returns (raw)**: `ApiResult[LifecycleConfigurationDescription, DescribeLifecycleConfigurationErrorBody]`
- **Error**: `DescribeLifecycleConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequest` [400] · `FileSystemNotFound` [404] · `InternalServerError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `LifecycleConfigurationDescription` | `amazon_efs/models/lifecycle_configuration_description.py` |
| `DescribeLifecycleConfigurationErrorBody` | `amazon_efs/errors/describe_lifecycle_configuration_error.py` |
| `BadRequest` | `amazon_efs/models/bad_request.py` |
| `FileSystemNotFound` | `amazon_efs/models/file_system_not_found.py` |
| `InternalServerError` | `amazon_efs/models/internal_server_error.py` |

### client.operations.describe_mount_target_security_groups

- **Route**: `GET /2015-02-01/mount-targets/{MountTargetId}/security-groups`
- **Auth**: `sigv4`
- **Signature**: `def describe_mount_target_security_groups(mount_target_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `mount_target_id`
- **Params**: `mount_target_id` — path `MountTargetId`
- **Returns (parsed)**: `DescribeMountTargetSecurityGroupsResponse`
- **Returns (raw)**: `ApiResult[DescribeMountTargetSecurityGroupsResponse, DescribeMountTargetSecurityGroupsErrorBody]`
- **Error**: `DescribeMountTargetSecurityGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequest` [400] · `MountTargetNotFound` [404] · `IncorrectMountTargetState` [409] · `InternalServerError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeMountTargetSecurityGroupsResponse` | `amazon_efs/models/describe_mount_target_security_groups_response.py` |
| `DescribeMountTargetSecurityGroupsErrorBody` | `amazon_efs/errors/describe_mount_target_security_groups_error.py` |
| `BadRequest` | `amazon_efs/models/bad_request.py` |
| `MountTargetNotFound` | `amazon_efs/models/mount_target_not_found.py` |
| `IncorrectMountTargetState` | `amazon_efs/models/incorrect_mount_target_state.py` |
| `InternalServerError` | `amazon_efs/models/internal_server_error.py` |

### client.operations.describe_tags

- **Route**: `GET /2015-02-01/tags/{FileSystemId}`
- **Auth**: `sigv4`
- **Signature**: `def describe_tags(file_system_id: str, *, max_items: int | None = None, marker: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `file_system_id`
- **Params**: `file_system_id` — path `FileSystemId` · `max_items` — query `MaxItems` · `marker` — query `Marker`
- **Returns (parsed)**: `DescribeTagsResponse`
- **Returns (raw)**: `ApiResult[DescribeTagsResponse, DescribeTagsErrorBody]`
- **Error**: `DescribeTagsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequest` [400] · `FileSystemNotFound` [404] · `InternalServerError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeTagsResponse` | `amazon_efs/models/describe_tags_response.py` |
| `DescribeTagsErrorBody` | `amazon_efs/errors/describe_tags_error.py` |
| `BadRequest` | `amazon_efs/models/bad_request.py` |
| `FileSystemNotFound` | `amazon_efs/models/file_system_not_found.py` |
| `InternalServerError` | `amazon_efs/models/internal_server_error.py` |

### client.operations.modify_mount_target_security_groups

- **Route**: `PUT /2015-02-01/mount-targets/{MountTargetId}/security-groups`
- **Auth**: `sigv4`
- **Signature**: `def modify_mount_target_security_groups(mount_target_id: str, *, body: MountTargetsSecurityGroups201521Request | MountTargetsSecurityGroups201521RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `mount_target_id`
- **Params**: `mount_target_id` — path `MountTargetId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, ModifyMountTargetSecurityGroupsErrorBody]`
- **Error**: `ModifyMountTargetSecurityGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequest` [400] · `MountTargetNotFound` [404] · `IncorrectMountTargetState` [409] · `InternalServerError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MountTargetsSecurityGroups201521Request` | `amazon_efs/models/mount_targets_security_groups201521_request.py` |
| `MountTargetsSecurityGroups201521RequestDict` | `amazon_efs/models/mount_targets_security_groups201521_request.py` |
| `ModifyMountTargetSecurityGroupsErrorBody` | `amazon_efs/errors/modify_mount_target_security_groups_error.py` |
| `BadRequest` | `amazon_efs/models/bad_request.py` |
| `MountTargetNotFound` | `amazon_efs/models/mount_target_not_found.py` |
| `IncorrectMountTargetState` | `amazon_efs/models/incorrect_mount_target_state.py` |
| `InternalServerError` | `amazon_efs/models/internal_server_error.py` |

### client.operations.put_account_preferences

- **Route**: `PUT /2015-02-01/account-preferences`
- **Auth**: `sigv4`
- **Signature**: `def put_account_preferences(*, body: AccountPreferences201521Request | AccountPreferences201521RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `PutAccountPreferencesResponse`
- **Returns (raw)**: `ApiResult[PutAccountPreferencesResponse, PutAccountPreferencesErrorBody]`
- **Error**: `PutAccountPreferencesErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequest` [400] · `InternalServerError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AccountPreferences201521Request` | `amazon_efs/models/account_preferences201521_request.py` |
| `AccountPreferences201521RequestDict` | `amazon_efs/models/account_preferences201521_request.py` |
| `PutAccountPreferencesResponse` | `amazon_efs/models/put_account_preferences_response.py` |
| `PutAccountPreferencesErrorBody` | `amazon_efs/errors/put_account_preferences_error.py` |
| `BadRequest` | `amazon_efs/models/bad_request.py` |
| `InternalServerError` | `amazon_efs/models/internal_server_error.py` |

### client.operations.put_backup_policy

- **Route**: `PUT /2015-02-01/file-systems/{FileSystemId}/backup-policy`
- **Auth**: `sigv4`
- **Signature**: `def put_backup_policy(file_system_id: str, *, body: FileSystemsBackupPolicy201521Request | FileSystemsBackupPolicy201521RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `file_system_id`
- **Params**: `file_system_id` — path `FileSystemId` · `body` — JSON body
- **Returns (parsed)**: `BackupPolicyDescription`
- **Returns (raw)**: `ApiResult[BackupPolicyDescription, PutBackupPolicyErrorBody]`
- **Error**: `PutBackupPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequest` [400] · `FileSystemNotFound` [404] · `IncorrectFileSystemLifeCycleState` [409] · `InternalServerError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FileSystemsBackupPolicy201521Request` | `amazon_efs/models/file_systems_backup_policy201521_request.py` |
| `FileSystemsBackupPolicy201521RequestDict` | `amazon_efs/models/file_systems_backup_policy201521_request.py` |
| `BackupPolicyDescription` | `amazon_efs/models/backup_policy_description.py` |
| `PutBackupPolicyErrorBody` | `amazon_efs/errors/put_backup_policy_error.py` |
| `BadRequest` | `amazon_efs/models/bad_request.py` |
| `FileSystemNotFound` | `amazon_efs/models/file_system_not_found.py` |
| `IncorrectFileSystemLifeCycleState` | `amazon_efs/models/incorrect_file_system_life_cycle_state.py` |
| `InternalServerError` | `amazon_efs/models/internal_server_error.py` |

### client.operations.put_lifecycle_configuration

- **Route**: `PUT /2015-02-01/file-systems/{FileSystemId}/lifecycle-configuration`
- **Auth**: `sigv4`
- **Signature**: `def put_lifecycle_configuration(file_system_id: str, *, body: FileSystemsLifecycleConfiguration201521Request | FileSystemsLifecycleConfiguration201521RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `file_system_id`
- **Params**: `file_system_id` — path `FileSystemId` · `body` — JSON body
- **Returns (parsed)**: `LifecycleConfigurationDescription`
- **Returns (raw)**: `ApiResult[LifecycleConfigurationDescription, PutLifecycleConfigurationErrorBody]`
- **Error**: `PutLifecycleConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequest` [400] · `FileSystemNotFound` [404] · `IncorrectFileSystemLifeCycleState` [409] · `InternalServerError` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FileSystemsLifecycleConfiguration201521Request` | `amazon_efs/models/file_systems_lifecycle_configuration201521_request.py` |
| `FileSystemsLifecycleConfiguration201521RequestDict` | `amazon_efs/models/file_systems_lifecycle_configuration201521_request.py` |
| `LifecycleConfigurationDescription` | `amazon_efs/models/lifecycle_configuration_description.py` |
| `PutLifecycleConfigurationErrorBody` | `amazon_efs/errors/put_lifecycle_configuration_error.py` |
| `BadRequest` | `amazon_efs/models/bad_request.py` |
| `FileSystemNotFound` | `amazon_efs/models/file_system_not_found.py` |
| `IncorrectFileSystemLifeCycleState` | `amazon_efs/models/incorrect_file_system_life_cycle_state.py` |
| `InternalServerError` | `amazon_efs/models/internal_server_error.py` |

### client.operations.update_file_system_protection

- **Route**: `PUT /2015-02-01/file-systems/{FileSystemId}/protection`
- **Auth**: `sigv4`
- **Signature**: `def update_file_system_protection(file_system_id: str, *, body: FileSystemsProtection201521Request | FileSystemsProtection201521RequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `file_system_id`
- **Params**: `file_system_id` — path `FileSystemId` · `body` — JSON body
- **Returns (parsed)**: `FileSystemProtectionDescription`
- **Returns (raw)**: `ApiResult[FileSystemProtectionDescription, UpdateFileSystemProtectionErrorBody]`
- **Error**: `UpdateFileSystemProtectionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequest` [400] · `FileSystemNotFound` [404] · `IncorrectFileSystemLifeCycleState` [409] · `TooManyRequests` [429] · `InternalServerError` [500] · `InsufficientThroughputCapacity` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FileSystemsProtection201521Request` | `amazon_efs/models/file_systems_protection201521_request.py` |
| `FileSystemsProtection201521RequestDict` | `amazon_efs/models/file_systems_protection201521_request.py` |
| `FileSystemProtectionDescription` | `amazon_efs/models/file_system_protection_description.py` |
| `UpdateFileSystemProtectionErrorBody` | `amazon_efs/errors/update_file_system_protection_error.py` |
| `BadRequest` | `amazon_efs/models/bad_request.py` |
| `FileSystemNotFound` | `amazon_efs/models/file_system_not_found.py` |
| `IncorrectFileSystemLifeCycleState` | `amazon_efs/models/incorrect_file_system_life_cycle_state.py` |
| `TooManyRequests` | `amazon_efs/models/too_many_requests.py` |
| `InternalServerError` | `amazon_efs/models/internal_server_error.py` |
| `InsufficientThroughputCapacity` | `amazon_efs/models/insufficient_throughput_capacity.py` |

