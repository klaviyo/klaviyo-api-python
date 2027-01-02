# This file is generated — do not edit by hand.
from __future__ import annotations

import warnings
from typing import TYPE_CHECKING, Generic

from klaviyo_api._types import _D
from klaviyo_api.exceptions import KlaviyoBetaWarning

if TYPE_CHECKING:
    from klaviyo_api._transport import _Transport
    from klaviyo_api._sync_transport import _SyncTransport
    from .beta.activity_logs import AsyncActivityLogs as BetaAsyncActivityLogs
    from .beta.activity_logs import ActivityLogs as BetaActivityLogs
    from .beta.api_keys import AsyncApiKeys as BetaAsyncApiKeys
    from .beta.api_keys import ApiKeys as BetaApiKeys
    from .beta.applications import AsyncApplications as BetaAsyncApplications
    from .beta.applications import Applications as BetaApplications
    from .beta.brands import AsyncBrands as BetaAsyncBrands
    from .beta.brands import Brands as BetaBrands
    from .beta.custom_objects import AsyncCustomObjects as BetaAsyncCustomObjects
    from .beta.custom_objects import CustomObjects as BetaCustomObjects
    from .beta.customer_agent import AsyncCustomerAgent as BetaAsyncCustomerAgent
    from .beta.customer_agent import CustomerAgent as BetaCustomerAgent
    from .beta.events import AsyncEvents as BetaAsyncEvents
    from .beta.events import Events as BetaEvents
    from .beta.experiments import AsyncExperiments as BetaAsyncExperiments
    from .beta.experiments import Experiments as BetaExperiments
    from .beta.forms import AsyncForms as BetaAsyncForms
    from .beta.forms import Forms as BetaForms
    from .beta.images import AsyncImages as BetaAsyncImages
    from .beta.images import Images as BetaImages
    from .beta.location_hub import AsyncLocationHub as BetaAsyncLocationHub
    from .beta.location_hub import LocationHub as BetaLocationHub
    from .beta.profiles import AsyncProfiles as BetaAsyncProfiles
    from .beta.profiles import Profiles as BetaProfiles
    from .beta.reporting import AsyncReporting as BetaAsyncReporting
    from .beta.reporting import Reporting as BetaReporting
    from .beta.sending_domains import AsyncSendingDomains as BetaAsyncSendingDomains
    from .beta.sending_domains import SendingDomains as BetaSendingDomains
    from .beta.service import AsyncService as BetaAsyncService
    from .beta.service import Service as BetaService
    from .beta.social import AsyncSocial as BetaAsyncSocial
    from .beta.social import Social as BetaSocial
    from .beta.uploads import AsyncUploads as BetaAsyncUploads
    from .beta.uploads import Uploads as BetaUploads


class _AsyncBetaNamespace(Generic[_D]):
    """Holder for `client.beta.*`. Resources are imported lazily so
    `KlaviyoBetaWarning` only fires when a caller actually reaches into
    beta — instantiating `AsyncKlaviyoClient` alone stays warning-free."""

    def __init__(self, transport: _Transport, *, return_dict: bool) -> None:
        self._transport = transport
        self._return_dict = return_dict
        self._activity_logs: BetaAsyncActivityLogs[_D] | None = None
        self._api_keys: BetaAsyncApiKeys[_D] | None = None
        self._applications: BetaAsyncApplications[_D] | None = None
        self._brands: BetaAsyncBrands[_D] | None = None
        self._custom_objects: BetaAsyncCustomObjects[_D] | None = None
        self._customer_agent: BetaAsyncCustomerAgent[_D] | None = None
        self._events: BetaAsyncEvents[_D] | None = None
        self._experiments: BetaAsyncExperiments[_D] | None = None
        self._forms: BetaAsyncForms[_D] | None = None
        self._images: BetaAsyncImages[_D] | None = None
        self._location_hub: BetaAsyncLocationHub[_D] | None = None
        self._profiles: BetaAsyncProfiles[_D] | None = None
        self._reporting: BetaAsyncReporting[_D] | None = None
        self._sending_domains: BetaAsyncSendingDomains[_D] | None = None
        self._service: BetaAsyncService[_D] | None = None
        self._social: BetaAsyncSocial[_D] | None = None
        self._uploads: BetaAsyncUploads[_D] | None = None

    @property
    def ActivityLogs(self) -> BetaAsyncActivityLogs[_D]:
        if self._activity_logs is None:
            warnings.warn(
                "client.beta.ActivityLogs is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.activity_logs import AsyncActivityLogs as _Cls

            self._activity_logs = _Cls(self._transport, return_dict=self._return_dict)
        return self._activity_logs

    @property
    def ApiKeys(self) -> BetaAsyncApiKeys[_D]:
        if self._api_keys is None:
            warnings.warn(
                "client.beta.ApiKeys is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.api_keys import AsyncApiKeys as _Cls

            self._api_keys = _Cls(self._transport, return_dict=self._return_dict)
        return self._api_keys

    @property
    def Applications(self) -> BetaAsyncApplications[_D]:
        if self._applications is None:
            warnings.warn(
                "client.beta.Applications is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.applications import AsyncApplications as _Cls

            self._applications = _Cls(self._transport, return_dict=self._return_dict)
        return self._applications

    @property
    def Brands(self) -> BetaAsyncBrands[_D]:
        if self._brands is None:
            warnings.warn(
                "client.beta.Brands is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.brands import AsyncBrands as _Cls

            self._brands = _Cls(self._transport, return_dict=self._return_dict)
        return self._brands

    @property
    def CustomObjects(self) -> BetaAsyncCustomObjects[_D]:
        if self._custom_objects is None:
            warnings.warn(
                "client.beta.CustomObjects is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.custom_objects import AsyncCustomObjects as _Cls

            self._custom_objects = _Cls(self._transport, return_dict=self._return_dict)
        return self._custom_objects

    @property
    def CustomerAgent(self) -> BetaAsyncCustomerAgent[_D]:
        if self._customer_agent is None:
            warnings.warn(
                "client.beta.CustomerAgent is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.customer_agent import AsyncCustomerAgent as _Cls

            self._customer_agent = _Cls(self._transport, return_dict=self._return_dict)
        return self._customer_agent

    @property
    def Events(self) -> BetaAsyncEvents[_D]:
        if self._events is None:
            warnings.warn(
                "client.beta.Events is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.events import AsyncEvents as _Cls

            self._events = _Cls(self._transport, return_dict=self._return_dict)
        return self._events

    @property
    def Experiments(self) -> BetaAsyncExperiments[_D]:
        if self._experiments is None:
            warnings.warn(
                "client.beta.Experiments is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.experiments import AsyncExperiments as _Cls

            self._experiments = _Cls(self._transport, return_dict=self._return_dict)
        return self._experiments

    @property
    def Forms(self) -> BetaAsyncForms[_D]:
        if self._forms is None:
            warnings.warn(
                "client.beta.Forms is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.forms import AsyncForms as _Cls

            self._forms = _Cls(self._transport, return_dict=self._return_dict)
        return self._forms

    @property
    def Images(self) -> BetaAsyncImages[_D]:
        if self._images is None:
            warnings.warn(
                "client.beta.Images is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.images import AsyncImages as _Cls

            self._images = _Cls(self._transport, return_dict=self._return_dict)
        return self._images

    @property
    def LocationHub(self) -> BetaAsyncLocationHub[_D]:
        if self._location_hub is None:
            warnings.warn(
                "client.beta.LocationHub is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.location_hub import AsyncLocationHub as _Cls

            self._location_hub = _Cls(self._transport, return_dict=self._return_dict)
        return self._location_hub

    @property
    def Profiles(self) -> BetaAsyncProfiles[_D]:
        if self._profiles is None:
            warnings.warn(
                "client.beta.Profiles is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.profiles import AsyncProfiles as _Cls

            self._profiles = _Cls(self._transport, return_dict=self._return_dict)
        return self._profiles

    @property
    def Reporting(self) -> BetaAsyncReporting[_D]:
        if self._reporting is None:
            warnings.warn(
                "client.beta.Reporting is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.reporting import AsyncReporting as _Cls

            self._reporting = _Cls(self._transport, return_dict=self._return_dict)
        return self._reporting

    @property
    def SendingDomains(self) -> BetaAsyncSendingDomains[_D]:
        if self._sending_domains is None:
            warnings.warn(
                "client.beta.SendingDomains is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.sending_domains import AsyncSendingDomains as _Cls

            self._sending_domains = _Cls(self._transport, return_dict=self._return_dict)
        return self._sending_domains

    @property
    def Service(self) -> BetaAsyncService[_D]:
        if self._service is None:
            warnings.warn(
                "client.beta.Service is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.service import AsyncService as _Cls

            self._service = _Cls(self._transport, return_dict=self._return_dict)
        return self._service

    @property
    def Social(self) -> BetaAsyncSocial[_D]:
        if self._social is None:
            warnings.warn(
                "client.beta.Social is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.social import AsyncSocial as _Cls

            self._social = _Cls(self._transport, return_dict=self._return_dict)
        return self._social

    @property
    def Uploads(self) -> BetaAsyncUploads[_D]:
        if self._uploads is None:
            warnings.warn(
                "client.beta.Uploads is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.uploads import AsyncUploads as _Cls

            self._uploads = _Cls(self._transport, return_dict=self._return_dict)
        return self._uploads


class _BetaNamespace(Generic[_D]):
    """Holder for `client.beta.*`. Resources are imported lazily so
    `KlaviyoBetaWarning` only fires when a caller actually reaches into
    beta — instantiating `KlaviyoClient` alone stays warning-free."""

    def __init__(self, transport: _SyncTransport, *, return_dict: bool) -> None:
        self._transport = transport
        self._return_dict = return_dict
        self._activity_logs: BetaActivityLogs[_D] | None = None
        self._api_keys: BetaApiKeys[_D] | None = None
        self._applications: BetaApplications[_D] | None = None
        self._brands: BetaBrands[_D] | None = None
        self._custom_objects: BetaCustomObjects[_D] | None = None
        self._customer_agent: BetaCustomerAgent[_D] | None = None
        self._events: BetaEvents[_D] | None = None
        self._experiments: BetaExperiments[_D] | None = None
        self._forms: BetaForms[_D] | None = None
        self._images: BetaImages[_D] | None = None
        self._location_hub: BetaLocationHub[_D] | None = None
        self._profiles: BetaProfiles[_D] | None = None
        self._reporting: BetaReporting[_D] | None = None
        self._sending_domains: BetaSendingDomains[_D] | None = None
        self._service: BetaService[_D] | None = None
        self._social: BetaSocial[_D] | None = None
        self._uploads: BetaUploads[_D] | None = None

    @property
    def ActivityLogs(self) -> BetaActivityLogs[_D]:
        if self._activity_logs is None:
            warnings.warn(
                "client.beta.ActivityLogs is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.activity_logs import ActivityLogs as _Cls

            self._activity_logs = _Cls(self._transport, return_dict=self._return_dict)
        return self._activity_logs

    @property
    def ApiKeys(self) -> BetaApiKeys[_D]:
        if self._api_keys is None:
            warnings.warn(
                "client.beta.ApiKeys is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.api_keys import ApiKeys as _Cls

            self._api_keys = _Cls(self._transport, return_dict=self._return_dict)
        return self._api_keys

    @property
    def Applications(self) -> BetaApplications[_D]:
        if self._applications is None:
            warnings.warn(
                "client.beta.Applications is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.applications import Applications as _Cls

            self._applications = _Cls(self._transport, return_dict=self._return_dict)
        return self._applications

    @property
    def Brands(self) -> BetaBrands[_D]:
        if self._brands is None:
            warnings.warn(
                "client.beta.Brands is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.brands import Brands as _Cls

            self._brands = _Cls(self._transport, return_dict=self._return_dict)
        return self._brands

    @property
    def CustomObjects(self) -> BetaCustomObjects[_D]:
        if self._custom_objects is None:
            warnings.warn(
                "client.beta.CustomObjects is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.custom_objects import CustomObjects as _Cls

            self._custom_objects = _Cls(self._transport, return_dict=self._return_dict)
        return self._custom_objects

    @property
    def CustomerAgent(self) -> BetaCustomerAgent[_D]:
        if self._customer_agent is None:
            warnings.warn(
                "client.beta.CustomerAgent is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.customer_agent import CustomerAgent as _Cls

            self._customer_agent = _Cls(self._transport, return_dict=self._return_dict)
        return self._customer_agent

    @property
    def Events(self) -> BetaEvents[_D]:
        if self._events is None:
            warnings.warn(
                "client.beta.Events is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.events import Events as _Cls

            self._events = _Cls(self._transport, return_dict=self._return_dict)
        return self._events

    @property
    def Experiments(self) -> BetaExperiments[_D]:
        if self._experiments is None:
            warnings.warn(
                "client.beta.Experiments is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.experiments import Experiments as _Cls

            self._experiments = _Cls(self._transport, return_dict=self._return_dict)
        return self._experiments

    @property
    def Forms(self) -> BetaForms[_D]:
        if self._forms is None:
            warnings.warn(
                "client.beta.Forms is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.forms import Forms as _Cls

            self._forms = _Cls(self._transport, return_dict=self._return_dict)
        return self._forms

    @property
    def Images(self) -> BetaImages[_D]:
        if self._images is None:
            warnings.warn(
                "client.beta.Images is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.images import Images as _Cls

            self._images = _Cls(self._transport, return_dict=self._return_dict)
        return self._images

    @property
    def LocationHub(self) -> BetaLocationHub[_D]:
        if self._location_hub is None:
            warnings.warn(
                "client.beta.LocationHub is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.location_hub import LocationHub as _Cls

            self._location_hub = _Cls(self._transport, return_dict=self._return_dict)
        return self._location_hub

    @property
    def Profiles(self) -> BetaProfiles[_D]:
        if self._profiles is None:
            warnings.warn(
                "client.beta.Profiles is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.profiles import Profiles as _Cls

            self._profiles = _Cls(self._transport, return_dict=self._return_dict)
        return self._profiles

    @property
    def Reporting(self) -> BetaReporting[_D]:
        if self._reporting is None:
            warnings.warn(
                "client.beta.Reporting is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.reporting import Reporting as _Cls

            self._reporting = _Cls(self._transport, return_dict=self._return_dict)
        return self._reporting

    @property
    def SendingDomains(self) -> BetaSendingDomains[_D]:
        if self._sending_domains is None:
            warnings.warn(
                "client.beta.SendingDomains is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.sending_domains import SendingDomains as _Cls

            self._sending_domains = _Cls(self._transport, return_dict=self._return_dict)
        return self._sending_domains

    @property
    def Service(self) -> BetaService[_D]:
        if self._service is None:
            warnings.warn(
                "client.beta.Service is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.service import Service as _Cls

            self._service = _Cls(self._transport, return_dict=self._return_dict)
        return self._service

    @property
    def Social(self) -> BetaSocial[_D]:
        if self._social is None:
            warnings.warn(
                "client.beta.Social is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.social import Social as _Cls

            self._social = _Cls(self._transport, return_dict=self._return_dict)
        return self._social

    @property
    def Uploads(self) -> BetaUploads[_D]:
        if self._uploads is None:
            warnings.warn(
                "client.beta.Uploads is a BETA Klaviyo API (revision suffix `.pre`). Beta endpoints may change shape or disappear without the standard deprecation window. See https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions",
                KlaviyoBetaWarning,
                stacklevel=2,
            )
            from .beta.uploads import Uploads as _Cls

            self._uploads = _Cls(self._transport, return_dict=self._return_dict)
        return self._uploads
