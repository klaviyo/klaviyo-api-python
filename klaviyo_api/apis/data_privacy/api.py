# This file is generated — do not edit by hand.
from __future__ import annotations

from typing import Any, Generic, Literal, TYPE_CHECKING, cast

from klaviyo_api._types import RequestOptions, _D
from klaviyo_api._decorators import _build_body, _deprecated_alias, _to_response
from klaviyo_api._endpoint_meta import EndpointMeta

from .models import (
    DataPrivacyCreateDeletionJobQuery,
    DataPrivacyCreateDeletionJobQueryAttributes,
)

from .params import (
    RequestProfileDeletionAttributes,
)

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport


class AsyncDataPrivacy(Generic[_D]):
    """Klaviyo DataPrivacy endpoints. Accessed as `client.DataPrivacy` on `AsyncKlaviyoClient`."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._t = transport
        self._return_dict = return_dict

    async def request_profile_deletion(
        self,
        body: DataPrivacyCreateDeletionJobQuery | dict[str, Any] | None = None,
        *,
        attributes: RequestProfileDeletionAttributes
        | DataPrivacyCreateDeletionJobQueryAttributes
        | None = None,
        request_options: RequestOptions | None = None,
    ) -> None:
        """Request Profile Deletion.

        Request a deletion for the profiles corresponding to one of the following identifiers: `email`, `phone_number`, or `id`. If multiple identifiers are provided, we will return an error.

        Scopes: `data-privacy:write`.
        Rate limit: Burst: 3/s · Steady: 60/m.

        Pass the request body as `attributes=`, and the SDK builds the JSON:API
        document; or pass the whole document as `body=`.
        """
        path = "/api/data-privacy-deletion-jobs"
        payload = _build_body(
            DataPrivacyCreateDeletionJobQuery,
            body,
            resource_type="data-privacy-deletion-job",
            attributes=attributes,
            required=True,
        )
        await self._t.request("POST", path, json=payload, options=request_options)
        return None

    setattr(
        request_profile_deletion,
        "__metadata__",
        EndpointMeta(
            method="POST",
            path="/api/data-privacy-deletion-jobs",
            summary="Request Profile Deletion",
            description="Request a deletion for the profiles corresponding to one of the following identifiers: `email`, `phone_number`, or `id`. If multiple identifiers are provided, we will return an error.\n\nAll profiles that match the provided identifier will be deleted.\n\nThe deletion occurs asynchronously; however, once it has completed, the deleted profile will appear on the [Deleted Profiles page](https://www.klaviyo.com/account/deleted).\n\nFor more information on the deletion process, please refer to our [Help Center docs on how to handle GDPR and CCPA deletion requests](https://help.klaviyo.com/hc/en-us/articles/360004217631-How-to-Handle-GDPR-Requests#record-gdpr-and-ccpa%20%20-deletion-requests2).",
            scopes=("data-privacy:write",),
            rate_limits=("Burst: 3/s", "Steady: 60/m"),
        ),
    )

    create_data_privacy_deletion_job = _deprecated_alias(
        "create_data_privacy_deletion_job", "request_profile_deletion"
    )
