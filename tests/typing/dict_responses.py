"""Type-checked by tests/test_typing.py with mypy; never run."""
from __future__ import annotations

from typing import Any

from typing_extensions import Never, assert_type

from klaviyo_api import AsyncKlaviyoClient, KlaviyoClient
from klaviyo_api.apis.accounts.models import GetAccountResponse, GetAccountResponseCollection
from klaviyo_api.apis.profiles.models import GetProfileResponsePluralConversationsCollection, PostProfileResponse


def sync_client(flag: bool) -> None:
    client = KlaviyoClient(api_key="pk")
    assert_type(client.Accounts.get_account("a"), GetAccountResponse)
    assert_type(client.Accounts.get_accounts(), GetAccountResponseCollection)
    # Writes can come back empty.
    assert_type(
        client.Profiles.create_profile(attributes={"email": "a@b.c"}),
        PostProfileResponse | None,
    )
    for page in client.Profiles.iter_profiles():
        assert_type(page, GetProfileResponsePluralConversationsCollection)

    dicts = KlaviyoClient(api_key="pk", dict_responses=True)
    assert_type(dicts.Accounts.get_account("a"), GetAccountResponse | dict[str, Any])

    either = KlaviyoClient(api_key="pk", dict_responses=flag)
    assert_type(either.Accounts.get_account("a"), GetAccountResponse | dict[str, Any])

    with client.options(dict_responses=True) as scoped:
        assert_type(scoped.Accounts.get_account("a"), GetAccountResponse | dict[str, Any])
    with dicts.options(timeout=5) as same:
        assert_type(same.Accounts.get_account("a"), GetAccountResponse | dict[str, Any])

    client.Profiles.create_profile(attributes={"emial": "a@b.c"})  # type: ignore[arg-type]
    client.Accounts.get_account("a", request_options={"timeout": 5})
    KlaviyoClient(api_key="pk", timout=5)  # type: ignore[call-overload]
    # Resources load on first use, but only at runtime: to mypy a
    # misspelled one is still an error.
    client.Profile  # type: ignore[attr-defined]
    from klaviyo_api.apis import Profiles

    assert_type(client.Profiles, Profiles[Never])


async def async_client() -> None:
    client = AsyncKlaviyoClient(api_key="pk")
    assert_type(await client.Accounts.get_account("a"), GetAccountResponse)
    async for page in client.Profiles.iter_profiles():
        assert_type(page, GetProfileResponsePluralConversationsCollection)
    async with client.options(dict_responses=True) as scoped:
        assert_type(await scoped.Accounts.get_account("a"), GetAccountResponse | dict[str, Any])
