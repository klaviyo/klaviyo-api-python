# This file is generated — do not edit by hand.
"""The `TypedDict`s this resource's `attributes=` and `relationships=`
arguments take. Pass plain dicts: the SDK checks them against the
request models before sending."""

from __future__ import annotations

from typing import Any, Literal, Mapping, Sequence

from typing_extensions import Required, TypedDict


class FlowTrackingSettingDynamicParamParam(TypedDict, total=False):
    type: Required[Literal["dynamic"]]
    value: Required[
        Literal[
            "email_subject",
            "flow_id",
            "flow_name",
            "link_alt_text",
            "message_name",
            "message_name_id",
            "message_type",
            "profile_external_id",
            "profile_id",
        ]
    ]


class FlowTrackingSettingStaticParamParam(TypedDict, total=False):
    type: Required[Literal["static"]]
    value: Required[str]


class CampaignTrackingSettingDynamicParamParam(TypedDict, total=False):
    type: Required[Literal["dynamic"]]
    value: Required[
        Literal[
            "campaign_id",
            "campaign_name",
            "campaign_name_id",
            "campaign_name_send_day",
            "email_subject",
            "group_id",
            "group_name",
            "group_name_id",
            "link_alt_text",
            "message_type",
            "profile_external_id",
            "profile_id",
            "variation_name",
        ]
    ]


class CampaignTrackingSettingStaticParamParam(TypedDict, total=False):
    type: Required[Literal["static"]]
    value: Required[str]


class TrackingParamDTOParam(TypedDict, total=False):
    flow: (
        FlowTrackingSettingDynamicParamParam
        | FlowTrackingSettingStaticParamParam
        | None
    )
    campaign: (
        CampaignTrackingSettingDynamicParamParam
        | CampaignTrackingSettingStaticParamParam
        | None
    )


class CustomTrackingParamDTOParam(TypedDict, total=False):
    flow: (
        FlowTrackingSettingDynamicParamParam
        | FlowTrackingSettingStaticParamParam
        | None
    )
    campaign: (
        CampaignTrackingSettingDynamicParamParam
        | CampaignTrackingSettingStaticParamParam
        | None
    )
    name: Required[str]


class UpdateTrackingSettingAttributes(TypedDict, total=False):
    auto_add_parameters: bool | None
    utm_source: TrackingParamDTOParam | None
    utm_medium: TrackingParamDTOParam | None
    utm_campaign: TrackingParamDTOParam | None
    utm_id: TrackingParamDTOParam | None
    utm_term: TrackingParamDTOParam | None
    custom_parameters: Sequence[CustomTrackingParamDTOParam] | None
