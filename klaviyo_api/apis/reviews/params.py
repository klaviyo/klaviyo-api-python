# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from typing import Any, Literal, Mapping

from typing_extensions import Required, TypedDict


class RejectReasonOtherParam(TypedDict, total=False):
    reason: Required[Literal["other"]]
    status_explanation: str | None


class RejectReasonFakeParam(TypedDict, total=False):
    reason: Required[Literal["fake"]]


class RejectReasonMisleadingParam(TypedDict, total=False):
    reason: Required[Literal["false_or_misleading"]]


class RejectReasonPrivateInformationParam(TypedDict, total=False):
    reason: Required[Literal["private_information"]]


class RejectReasonProfanityParam(TypedDict, total=False):
    reason: Required[Literal["profanity_or_inappropriate"]]


class RejectReasonUnrelatedParam(TypedDict, total=False):
    reason: Required[Literal["unrelated"]]


class ReviewStatusRejectedParam(TypedDict, total=False):
    value: Required[Literal["rejected"]]
    rejection_reason: Required[
        RejectReasonOtherParam
        | RejectReasonFakeParam
        | RejectReasonMisleadingParam
        | RejectReasonPrivateInformationParam
        | RejectReasonProfanityParam
        | RejectReasonUnrelatedParam
    ]


class ReviewStatusFeaturedParam(TypedDict, total=False):
    value: Required[Literal["featured"]]


class ReviewStatusPublishedParam(TypedDict, total=False):
    value: Required[Literal["published"]]


class ReviewStatusUnpublishedParam(TypedDict, total=False):
    value: Required[Literal["unpublished"]]


class ReviewStatusPendingParam(TypedDict, total=False):
    value: Required[Literal["pending"]]


class UpdateReviewAttributes(TypedDict, total=False):
    status: (
        ReviewStatusRejectedParam
        | ReviewStatusFeaturedParam
        | ReviewStatusPublishedParam
        | ReviewStatusUnpublishedParam
        | ReviewStatusPendingParam
        | None
    )
