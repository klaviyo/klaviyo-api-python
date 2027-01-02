# This file is generated — do not edit by hand.
"""Beta endpoints (revision suffix ``.pre``), accessed at ``client.beta.<Resource>``.

Stable resources live at ``client.<Resource>`` — see ``klaviyo_api.apis``.

Beta endpoints are not covered by Klaviyo's standard deprecation policy —
they may change shape or disappear without a normal deprecation window.
The first access of each beta resource fires a ``KlaviyoBetaWarning``. See:
https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions
"""

from __future__ import annotations

import importlib
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from .activity_logs import AsyncActivityLogs, ActivityLogs
    from .api_keys import AsyncApiKeys, ApiKeys
    from .applications import AsyncApplications, Applications
    from .brands import AsyncBrands, Brands
    from .custom_objects import AsyncCustomObjects, CustomObjects
    from .customer_agent import AsyncCustomerAgent, CustomerAgent
    from .events import AsyncEvents, Events
    from .experiments import AsyncExperiments, Experiments
    from .forms import AsyncForms, Forms
    from .images import AsyncImages, Images
    from .location_hub import AsyncLocationHub, LocationHub
    from .profiles import AsyncProfiles, Profiles
    from .reporting import AsyncReporting, Reporting
    from .sending_domains import AsyncSendingDomains, SendingDomains
    from .service import AsyncService, Service
    from .social import AsyncSocial, Social
    from .uploads import AsyncUploads, Uploads

_MODULES = {
    "AsyncActivityLogs": "activity_logs",
    "ActivityLogs": "activity_logs",
    "AsyncApiKeys": "api_keys",
    "ApiKeys": "api_keys",
    "AsyncApplications": "applications",
    "Applications": "applications",
    "AsyncBrands": "brands",
    "Brands": "brands",
    "AsyncCustomObjects": "custom_objects",
    "CustomObjects": "custom_objects",
    "AsyncCustomerAgent": "customer_agent",
    "CustomerAgent": "customer_agent",
    "AsyncEvents": "events",
    "Events": "events",
    "AsyncExperiments": "experiments",
    "Experiments": "experiments",
    "AsyncForms": "forms",
    "Forms": "forms",
    "AsyncImages": "images",
    "Images": "images",
    "AsyncLocationHub": "location_hub",
    "LocationHub": "location_hub",
    "AsyncProfiles": "profiles",
    "Profiles": "profiles",
    "AsyncReporting": "reporting",
    "Reporting": "reporting",
    "AsyncSendingDomains": "sending_domains",
    "SendingDomains": "sending_domains",
    "AsyncService": "service",
    "Service": "service",
    "AsyncSocial": "social",
    "Social": "social",
    "AsyncUploads": "uploads",
    "Uploads": "uploads",
}


def __getattr__(name: str) -> Any:
    slug = _MODULES.get(name)
    if slug is None:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    value = getattr(importlib.import_module(f"{__name__}.{slug}"), name)
    globals()[name] = value
    return value


def __dir__() -> list[str]:
    return sorted({*globals(), *_MODULES})


__all__ = [
    "AsyncActivityLogs",
    "ActivityLogs",
    "AsyncApiKeys",
    "ApiKeys",
    "AsyncApplications",
    "Applications",
    "AsyncBrands",
    "Brands",
    "AsyncCustomObjects",
    "CustomObjects",
    "AsyncCustomerAgent",
    "CustomerAgent",
    "AsyncEvents",
    "Events",
    "AsyncExperiments",
    "Experiments",
    "AsyncForms",
    "Forms",
    "AsyncImages",
    "Images",
    "AsyncLocationHub",
    "LocationHub",
    "AsyncProfiles",
    "Profiles",
    "AsyncReporting",
    "Reporting",
    "AsyncSendingDomains",
    "SendingDomains",
    "AsyncService",
    "Service",
    "AsyncSocial",
    "Social",
    "AsyncUploads",
    "Uploads",
]
