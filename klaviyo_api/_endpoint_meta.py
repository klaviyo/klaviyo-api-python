"""Per-endpoint metadata stamped onto every generated SDK method.

Each generated method gets a `__metadata__` attribute pointing at an
`EndpointMeta` instance derived from the OpenAPI spec at codegen time, e.g.:

    Accounts.get_account.__metadata__.summary     -> "Get Account"
    Accounts.get_account.__metadata__.scopes      -> ("accounts:read",)
    Accounts.get_account.__metadata__.method      -> "GET"
    Accounts.get_account.__metadata__.rate_limits -> ("Burst: 1/s", "Steady: 15/m")

Tools and agents can read these attributes instead of parsing docstrings.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class EndpointMeta:
    """OAS-derived metadata for one generated endpoint method.

    Lives at `<Resource>.<method>.__metadata__`. Populated by the codegen
    from the operation's spec entry: `summary` from `summary`, `scopes`
    from `x-klaviyo-scopes`, `rate_limits` from `x-klaviyo-ratelimit`, and
    `filter_schema` from `x-klaviyo-filters`. `description` leaves out the
    rate-limit, scopes and spec-link text, which have their own fields.
    """

    method: str  # GET | POST | PATCH | DELETE | PUT
    path: str  # e.g. "/api/accounts/{id}"
    summary: str
    description: str
    scopes: tuple[str, ...] = field(default_factory=tuple)
    rate_limits: tuple[str, ...] = field(default_factory=tuple)
    filter_schema: dict[str, Any] | None = None
