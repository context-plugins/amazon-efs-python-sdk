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
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..models.list_tags_for_resource_response import ListTagsForResourceResponse
from ..models.resource_tags201521_request import ResourceTags201521Request, ResourceTags201521RequestDict
from ..server.server import Server


class ResourceTags:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ResourceTagsWithRawResponse(client, server, auth)

    def list_tags_for_resource(
        self,
        resource_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListTagsForResourceResponse:
        """Lists all tags for a top-level EFS resource. You must provide the ID of the resource that you want to
        retrieve the tags for. This operation requires permissions for the elasticfilesystem:DescribeAccessPoints
        action.

        Args:
            resource_id: Specifies the EFS resource you want to retrieve tags for. You can retrieve tags for EFS file
                systems and access points using this API endpoint.
            max_results: (Optional) Specifies the maximum number of tag objects to return in the response. The default
                value is 100.
            next_token: (Optional) You can use NextToken in a subsequent request to fetch the next page of access point
                descriptions if the response payload was paginated.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFound; FileSystemNotFound BadRequest InternalServerError ``error`` is ``BadRequest |
                AccessPointNotFound | InternalServerError | RawError``."""
        return unwrap(
            self._with_raw_response.list_tags_for_resource(
                resource_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def tag_resource(
        self,
        resource_id: str,
        *,
        body: ResourceTags201521Request | ResourceTags201521RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Creates a tag for an EFS resource. You can create tags for EFS file systems and access points using this API
        operation. This operation requires permissions for the elasticfilesystem:TagResource action.

        Args:
            resource_id: The ID specifying the EFS resource that you want to create a tag for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFound; FileSystemNotFound BadRequest InternalServerError ``error`` is ``BadRequest |
                AccessPointNotFound | InternalServerError | RawError``."""
        return unwrap(self._with_raw_response.tag_resource(resource_id, body=body, request_options=request_options))

    def untag_resource(
        self, resource_id: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Removes tags from an EFS resource. You can remove tags from EFS file systems and access points using this API
        operation. This operation requires permissions for the elasticfilesystem:UntagResource action.

        Args:
            resource_id: Specifies the EFS resource that you want to remove tags from.
            tag_keys: The keys of the key-value tag pairs that you want to remove from the specified EFS resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFound; FileSystemNotFound BadRequest InternalServerError ``error`` is ``BadRequest |
                AccessPointNotFound | InternalServerError | RawError``."""
        return unwrap(self._with_raw_response.untag_resource(resource_id, tag_keys, request_options=request_options))

    @property
    def with_raw_response(self) -> ResourceTagsWithRawResponse:
        return self._with_raw_response


class AsyncResourceTags:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncResourceTagsWithRawResponse(client, server, auth)

    async def list_tags_for_resource(
        self,
        resource_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListTagsForResourceResponse:
        """Lists all tags for a top-level EFS resource. You must provide the ID of the resource that you want to
        retrieve the tags for. This operation requires permissions for the elasticfilesystem:DescribeAccessPoints
        action.

        Args:
            resource_id: Specifies the EFS resource you want to retrieve tags for. You can retrieve tags for EFS file
                systems and access points using this API endpoint.
            max_results: (Optional) Specifies the maximum number of tag objects to return in the response. The default
                value is 100.
            next_token: (Optional) You can use NextToken in a subsequent request to fetch the next page of access point
                descriptions if the response payload was paginated.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFound; FileSystemNotFound BadRequest InternalServerError ``error`` is ``BadRequest |
                AccessPointNotFound | InternalServerError | RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource(
                resource_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def tag_resource(
        self,
        resource_id: str,
        *,
        body: ResourceTags201521Request | ResourceTags201521RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Creates a tag for an EFS resource. You can create tags for EFS file systems and access points using this API
        operation. This operation requires permissions for the elasticfilesystem:TagResource action.

        Args:
            resource_id: The ID specifying the EFS resource that you want to create a tag for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFound; FileSystemNotFound BadRequest InternalServerError ``error`` is ``BadRequest |
                AccessPointNotFound | InternalServerError | RawError``."""
        return unwrap(
            await self._with_raw_response.tag_resource(resource_id, body=body, request_options=request_options)
        )

    async def untag_resource(
        self, resource_id: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Removes tags from an EFS resource. You can remove tags from EFS file systems and access points using this API
        operation. This operation requires permissions for the elasticfilesystem:UntagResource action.

        Args:
            resource_id: Specifies the EFS resource that you want to remove tags from.
            tag_keys: The keys of the key-value tag pairs that you want to remove from the specified EFS resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFound; FileSystemNotFound BadRequest InternalServerError ``error`` is ``BadRequest |
                AccessPointNotFound | InternalServerError | RawError``."""
        return unwrap(
            await self._with_raw_response.untag_resource(resource_id, tag_keys, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncResourceTagsWithRawResponse:
        return self._with_raw_response


class ResourceTagsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_tags_for_resource(
        self,
        resource_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]:
        """Lists all tags for a top-level EFS resource. You must provide the ID of the resource that you want to
        retrieve the tags for. This operation requires permissions for the elasticfilesystem:DescribeAccessPoints
        action.

        Args:
            resource_id: Specifies the EFS resource you want to retrieve tags for. You can retrieve tags for EFS file
                systems and access points using this API endpoint.
            max_results: (Optional) Specifies the maximum number of tag objects to return in the response. The default
                value is 100.
            next_token: (Optional) You can use NextToken in a subsequent request to fetch the next page of access point
                descriptions if the response payload was paginated.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2015-02-01/resource-tags/{ResourceId}"),
            path_params=[param[str]("ResourceId", resource_id)],
            query_params=[param[int | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTagsForResourceResponse],
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self,
        resource_id: str,
        *,
        body: ResourceTags201521Request | ResourceTags201521RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, TagResourceErrorBody]:
        """Creates a tag for an EFS resource. You can create tags for EFS file systems and access points using this API
        operation. This operation requires permissions for the elasticfilesystem:TagResource action.

        Args:
            resource_id: The ID specifying the EFS resource that you want to create a tag for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2015-02-01/resource-tags/{ResourceId}"),
            path_params=[param[str]("ResourceId", resource_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResourceTags201521Request | ResourceTags201521RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, resource_id: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, UntagResourceErrorBody]:
        """Removes tags from an EFS resource. You can remove tags from EFS file systems and access points using this API
        operation. This operation requires permissions for the elasticfilesystem:UntagResource action.

        Args:
            resource_id: Specifies the EFS resource that you want to remove tags from.
            tag_keys: The keys of the key-value tag pairs that you want to remove from the specified EFS resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2015-02-01/resource-tags/{ResourceId}"),
            path_params=[param[str]("ResourceId", resource_id)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )


class AsyncResourceTagsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_tags_for_resource(
        self,
        resource_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]:
        """Lists all tags for a top-level EFS resource. You must provide the ID of the resource that you want to
        retrieve the tags for. This operation requires permissions for the elasticfilesystem:DescribeAccessPoints
        action.

        Args:
            resource_id: Specifies the EFS resource you want to retrieve tags for. You can retrieve tags for EFS file
                systems and access points using this API endpoint.
            max_results: (Optional) Specifies the maximum number of tag objects to return in the response. The default
                value is 100.
            next_token: (Optional) You can use NextToken in a subsequent request to fetch the next page of access point
                descriptions if the response payload was paginated.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/2015-02-01/resource-tags/{ResourceId}"),
            path_params=[param[str]("ResourceId", resource_id)],
            query_params=[param[int | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTagsForResourceResponse],
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self,
        resource_id: str,
        *,
        body: ResourceTags201521Request | ResourceTags201521RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, TagResourceErrorBody]:
        """Creates a tag for an EFS resource. You can create tags for EFS file systems and access points using this API
        operation. This operation requires permissions for the elasticfilesystem:TagResource action.

        Args:
            resource_id: The ID specifying the EFS resource that you want to create a tag for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/2015-02-01/resource-tags/{ResourceId}"),
            path_params=[param[str]("ResourceId", resource_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResourceTags201521Request | ResourceTags201521RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, resource_id: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, UntagResourceErrorBody]:
        """Removes tags from an EFS resource. You can remove tags from EFS file systems and access points using this API
        operation. This operation requires permissions for the elasticfilesystem:UntagResource action.

        Args:
            resource_id: Specifies the EFS resource that you want to remove tags from.
            tag_keys: The keys of the key-value tag pairs that you want to remove from the specified EFS resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/2015-02-01/resource-tags/{ResourceId}"),
            path_params=[param[str]("ResourceId", resource_id)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )
