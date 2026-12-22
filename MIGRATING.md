# Upgrading from the legacy SDK (`klaviyo-api` 25.x and earlier)

Version 26 of [`klaviyo-api`](https://pypi.org/project/klaviyo-api/) adds a
new SDK, `KlaviyoClient` and `AsyncKlaviyoClient`, and keeps the legacy one
inside the same package. So there are two steps, and only the first is
needed to upgrade:

1. [**Upgrade the package.**](#upgrading-the-package) Your code keeps
   working unchanged: `from klaviyo_api import KlaviyoAPI`, `openapi_client`
   and `klaviyo_api.filter_builder` are the legacy SDK's, exactly as in
   25.0.0.
2. [**Move to `KlaviyoClient`**](#moving-to-klaviyoclient) when you're ready,
   one call site at a time if you like. New endpoints and fixes only reach
   the new clients.

This SDK's source is on
[klaviyo/klaviyo-api-python](https://github.com/klaviyo/klaviyo-api-python)'s
`main` branch, and the legacy SDK's on its
[`legacy` branch](https://github.com/klaviyo/klaviyo-api-python/tree/legacy).

## Upgrading the package

1. **Python 3.11 or later.** The legacy SDK ran on 3.7+. On an older Python,
   pip keeps installing version 25, which is still maintained on the
   `legacy` branch.

2. **Upgrade:** `pip install --pre --upgrade klaviyo-api` (`--pre` is needed
   while version 26 is in beta). If you pin it, change the pin to
   `klaviyo-api>=26.0.0b1,<27`. To stay on version 25, pin
   `klaviyo-api<26`.

That's all. The legacy SDK inside version 26 is the 25.0.0 code, unchanged:
the same classes, methods, models, errors and behaviour. It calls API
revision `2026-10-15`, as 25.0.0 did, and it gets no new endpoints. Klaviyo
supports each API revision for two years, so that revision retires in
October 2028, and the legacy SDK will be removed from this package then:
move to `KlaviyoClient` before then.

Four things do change around it:

- **A deprecation warning.** Getting `KlaviyoAPI` or `openapi_client` from
  `klaviyo_api` warns with `klaviyo_api.KlaviyoDeprecationWarning`, a
  `DeprecationWarning`, saying the legacy SDK will be removed in October
  2028. Like any `DeprecationWarning`, Python shows it only in the script
  you run directly, but pytest shows it everywhere. A test suite run with
  `-W error` (or `filterwarnings = error`) turns it into an error. To
  silence it until you've moved:

  ```python
  import warnings
  from klaviyo_api import KlaviyoDeprecationWarning

  warnings.simplefilter("ignore", KlaviyoDeprecationWarning)
  ```

- **Dependencies.** Version 26 also installs `httpx` and needs
  `typing_extensions>=4.12`. It no longer installs `aenum` or `setuptools`,
  which the legacy SDK listed but never imported: add them to your own
  requirements if your code uses them.
- **Type checking.** `klaviyo_api` now ships type information, but the
  legacy SDK's names are still typed as `Any`, as they were in 25.0.0. If
  you silenced mypy's untyped-import error with
  `# type: ignore[import-untyped]`, delete the comment: with
  `warn_unused_ignores` (part of `--strict`), mypy now reports it as unused.
- **`klaviyo_api.FilterBuilder`** is new: it's the new SDK's builder, which
  chains and behaves differently (items 20 and 25). The legacy one is still
  at `from klaviyo_api.filter_builder import FilterBuilder`.

## Moving to `KlaviyoClient`

`KlaviyoClient` is the new sync client, and `AsyncKlaviyoClient` the asyncio
one, with the same resources, methods and models. You don't need asyncio to
migrate; see [Moving to asyncio](#moving-to-asyncio) if you want it later.
The new clients keep the method names (the spec's `operationId`s, on
`client.<Tag>`), so most call sites keep their shape, but not all of them:
work through the checklist below.

Both SDKs can run in the same program, so you can move one call site at a
time. Their models and errors are separate classes, though: a legacy model
can't be passed to `KlaviyoClient`, and `except ApiException` doesn't catch
the new client's errors.

The checklist has two parts. [Required changes](#required-changes) fail
loudly if you miss them: an `ImportError`, `TypeError`, `AttributeError` or a
different exception. [Behaviour changes to check](#behaviour-changes-to-check)
don't raise anything; the code runs but behaves differently, so check them
even when your tests pass. Each item says what to look for in your code
(`grep` for the names in `code` style) and what to change it to.

## Required changes

### Imports

1. **Use the new client's name:** `from klaviyo_api import KlaviyoAPI`
   becomes `from klaviyo_api import KlaviyoClient`, and `KlaviyoAPI(...)`
   becomes `KlaviyoClient(...)`, with the arguments in item 5.

2. **Import `FilterBuilder` from `klaviyo_api`:**
   `from klaviyo_api.filter_builder import FilterBuilder` is the legacy
   builder. Use `from klaviyo_api import FilterBuilder` (see item 20).
   You can switch call sites one at a time: a `KlaviyoClient` method's
   `filter=` also takes a legacy builder (it sends `builder.build()`), as
   well as a string or the new builder.

3. **Replace imports from `openapi_client`,** the legacy SDK's package. The
   new client doesn't use its classes:

   | Legacy | This SDK |
   | --- | --- |
   | `from openapi_client.models import ProfileCreateQuery` | `from klaviyo_api.apis.profiles.models import ProfileCreateQuery` (models live per tag; beta ones under `klaviyo_api.beta.<tag>.models`) |
   | `from openapi_client.exceptions import ApiException` | `from klaviyo_api import KlaviyoAPIError` (see [Errors](#errors)) |
   | `from openapi_client.api_arg_options import USE_DICTIONARY_FOR_RESPONSE_DATA` | none: use `KlaviyoClient(dict_responses=True)` |
   | `openapi_client.Configuration`, `ApiClient` | none: pass the settings to `KlaviyoClient(...)` (item 5) |

4. **Many model classes have new names.** The models are generated by a
   different tool, so about 1,000 of the legacy SDK's 1,650 class names don't
   exist here. The common renames are mechanical:
   `…ResourceObjectAttributes` → `…Attributes`, `…ResourceObject` →
   `…Resource`, `…ResponseObjectResource` → `…ResponseResource`, and a
   dropped `CompoundDocument` suffix (`GetProfileResponseCompoundDocument` →
   `GetProfileResponse`). Others have no simple counterpart. Two ways to
   find yours:
   - For a request body, don't import a class at all: pass `attributes=`
     (item 10).
   - For a response, use the class in the method's return annotation, or
     look it up in `klaviyo_api/apis/<tag>/models.py`. Check `isinstance`
     checks and type annotations that name response classes.

### The client

5. **Constructor arguments are keyword-only, and some are renamed.**
   `KlaviyoClient("pk_xxx")` raises `TypeError`: write `KlaviyoClient(api_key="pk_xxx")`.

   | Legacy | This SDK |
   | --- | --- |
   | `KlaviyoAPI("pk_xxx", ...)` | `KlaviyoClient(api_key="pk_xxx", ...)` |
   | `test_host="https://…"` | `base_url="https://…"` (drop `test_host=None`) |
   | `options={USE_DICTIONARY_FOR_RESPONSE_DATA: True}` | `dict_responses=True` |
   | `client.configuration.proxy = …` | `proxy=…` |
   | `client.configuration.verify_ssl`, `ssl_ca_cert` | `verify=False`, `verify="/path/to/ca.pem"`, or `verify=ssl.create_default_context(cafile=...)` |
   | `client.configuration.cert_file`, `key_file` | `cert="cert.pem"` or `cert=("cert.pem", "key.pem")` |
   | `client.configuration.debug = True` | `logging.getLogger("klaviyo_api").setLevel(logging.DEBUG)` |
   | `client.api_client.default_headers[...] = …` | `default_headers={...}` (`Authorization`, `revision` and `accept` are set by the SDK and can't be overridden) |
   | `max_retries=`, `max_delay=` | same names, but see item 23 |
   | `client.api_key`, `client.max_retries`, … | not exposed |

   An unknown keyword argument raises `TypeError`.

6. **OAuth:** `KlaviyoAPI(None, access_token="…")` (or a dummy key next to
   the token) becomes `KlaviyoClient(access_token="…")`. Passing both
   `api_key` and `access_token` now raises `KlaviyoAuthError` (the legacy
   SDK silently used the token). To refresh an expired token in place, pass
   `refresh_access_token=<function returning the new token>`.

### Resources and methods

7. **Five resource attributes are renamed:**
   `client.Custom_Objects` → `client.CustomObjects`,
   `client.Data_Privacy` → `client.DataPrivacy`,
   `client.Text_Messaging` → `client.TextMessaging`,
   `client.Tracking_Settings` → `client.TrackingSettings`,
   `client.Web_Feeds` → `client.WebFeeds`.

8. **Removed:** `client.Client` (the `/client` endpoints are for browsers
   and mobile apps, which use a public key, not a private one), and
   `Campaigns.schedule_campaign` with its alias `create_campaign_schedule`,
   whose endpoint isn't in this API revision. To schedule a campaign, call
   `Campaigns.schedule_campaign_message` for each of its messages.

9. **Optional arguments are keyword-only.** `get_account("id", ["timezone"])`
   raises `TypeError`: write `get_account("id", fields_account=["timezone"])`.
   Two required arguments are keyword-only too:
   `Coupons.get_coupon_codes(filter=…)` and
   `Images.upload_image_from_file(file=…)`.

### Request bodies

10. **The body keyword is `body=`.** Legacy methods named it after the
    model, and `create_profile(profile_create_query=…)` now raises
    `TypeError`. A body passed by position still works. The simplest
    change is to pass only the attributes, and let the SDK build the
    JSON:API document, `type` included:

    ```python
    # Legacy
    client.Profiles.create_profile(
        profile_create_query={"data": {"type": "profile", "attributes": {"email": "ada@example.com"}}}
    )

    # This SDK
    client.Profiles.create_profile(attributes={"email": "ada@example.com"})
    # or keep the whole document:
    client.Profiles.create_profile(body={"data": {"type": "profile", "attributes": {"email": "ada@example.com"}}})
    ```

    For an update by ID, leave `data.id` out: it comes from the `id`
    argument. Relationships take plain IDs (`relationships={"tags": ["t1"]}`),
    and relationship endpoints take `ids=[…]`. See the README's
    [Request bodies](README.md#request-bodies).

11. **File uploads take bytes or a file, not a path.**
    `upload_image_from_file(file="logo.png")` now raises `TypeError`: pass
    `file=open("logo.png", "rb")` or the bytes.

### Per-call options

12. **The `_`-prefixed per-call arguments are gone.** Use `request_options=`
    for one call, or the constructor or `client.options()` for many:

    | Legacy | This SDK |
    | --- | --- |
    | `_request_timeout=10` | `request_options={"timeout": 10}` (a `(connect, read)` tuple has no equivalent: one number covers each phase) |
    | `_headers={"x-trace": "1"}` | `request_options={"headers": {"x-trace": "1"}}` |
    | `_request_auth=…` | `with client.options(api_key="…") as scoped:` (to switch to a token: `options(api_key=None, access_token="…")`) |
    | `options={USE_DICTIONARY_FOR_RESPONSE_DATA: True}` | `with client.options(dict_responses=True) as scoped:` |
    | `_content_type=`, `_host_index=` | none |

    `request_options` also takes `max_retries`. `{"timeout": None}` turns
    the timeout off for the call, and an unknown key raises `TypeError`.

13. **`_with_http_info` and `_without_preload_content` variants are gone.**
    For a response's status and headers, read `result.last_response`
    (`.status_code`, `.headers`). For the undecoded response of any
    endpoint, use `client.raw_request(method, path, ...)`.

### Responses

14. **A few response attribute names changed** (the old ones dodged Python
    keywords and builtins): `links.var_self` → `links.self` (on every
    response), `var_property` → `property` (metric property and filter
    endpoints), `datetime_` → `datetime` and `date_` → `date` (events,
    reviews, campaign send times). The same names apply when you build
    models.

15. **`included` is typed.** For events, profiles, flows and campaigns,
    `result.included` was a list of dicts; it's now a list of models, so
    `resp.included[0]["attributes"]` becomes `resp.included[0].attributes`.
    Fields the legacy SDK left untyped (segment `conditions`, campaign
    `send_options`, …) are typed too.

16. **Sparse fieldsets return a partial model, not a dict.** The legacy SDK
    returned a dict whenever a `fields_*` argument was set. Here you get the
    model: the fields the API sent are typed as usual, an optional field it
    left out is `None`, and reading a required one it left out raises
    `AttributeError`. For the dict, use a `dict_responses=True` client, or
    `with client.options(dict_responses=True) as scoped:`.

17. **`None` returns.** A method returns `None` only where the API can send
    nothing back: a 204, a `data: null` (where the spec says `data` can be
    null, as for a campaign message with no template), or some writes. Its
    return type says so (`… | None`); otherwise `resp.data` is never `None`.
    A body that isn't a JSON object, or a list endpoint whose `data` isn't a
    list, raises `KlaviyoResponseValidationError`.

### Errors

18. **Catch the new error classes.**

    | Legacy | This SDK |
    | --- | --- |
    | `ApiException`, `OpenApiException` | `KlaviyoAPIError` (any 4xx or 5xx) or `KlaviyoError` (anything at request time) |
    | `BadRequestException` | `BadRequestError` |
    | `UnauthorizedException` | `AuthenticationError` |
    | `ForbiddenException` | `PermissionDeniedError` |
    | `NotFoundException` | `NotFoundError` |
    | `ServiceException` | `ServerError` |
    | (none) | `ConflictError` (409), `RateLimitError` (429) |
    | `ApiException(status=0)` for SSL errors; other network errors were raw `urllib3` exceptions | `KlaviyoConnectionError`, with the `httpx` exception as `__cause__` |
    | `ApiTypeError`, `ApiValueError` | `TypeError`, `ValueError`, or `pydantic.ValidationError` for a bad request body |

19. **The error's attributes.** `exc.status` and `exc.headers` are the same
    (`headers` is now an `httpx.Headers`, which is case-insensitive).
    `exc.body` is already decoded: a dict for JSON, else the text. So
    `json.loads(e.body)` and `e.body.decode()` (from the legacy README)
    become `e.body`. `e.reason` and `e.data` are gone: the parsed JSON:API
    errors are `exc.errors`, each with `code`, `title`, `detail`, `status`
    and `pointer`.

### FilterBuilder

20. **The new `FilterBuilder` is stricter and chains.** Its methods return the
    builder, so `FilterBuilder().equals("a", 1).has("b")` works (in the
    legacy SDK they returned `None`). `equals()` and `contains()` with a
    list raise `TypeError`: use `any()` and `contains_any()`. The
    `.filters` attribute is gone; use `str(builder)` or `builder.build()`.
    New: `or_`, `and_`, `not_`, and `equals(field, None)` for a null match.

### Logging

21. **One logger, `klaviyo_api`.** DEBUG logs each request's method, path,
    status and time, WARNING each retry, and ERROR each failed call. It
    prints nothing unless your application configures logging. The legacy
    SDK's `Configuration.debug` (the `openapi_client` and `urllib3` loggers)
    has no equivalent.

## Behaviour changes to check

22. **`body=` dicts aren't validated.** The legacy SDK validated dict
    bodies against the model before sending, so a misspelled key raised.
    Here a `body=` dict is sent as written, apart from a missing `type`, an
    update's `data.id`, and `datetime`s, which the SDK fills in. If you
    relied on that check, use `attributes=`, which is validated (a
    misspelled attribute raises `pydantic.ValidationError`, at any depth),
    or a typed model, which is validated when you build it.

23. **`max_retries` counts retries, not attempts.** In the legacy SDK
    `max_retries=3` meant 3 attempts; here it means 3 retries after the
    first attempt, so 4 attempts. Subtract one to keep the same number.
    Also:
    - **Writes aren't retried on a server error.** POST and PATCH are
      retried on 429 and when the connection never opened, but not on a
      5xx or a timeout after the request was sent, since the write may
      have happened. The legacy SDK retried them on 503. GET, PUT and
      DELETE are retried on 429, 500, 502, 503, 504 and 524, and on network
      errors.
    - The backoff curve differs: the wait doubles from about a second, with
      jitter, and is capped at `max_delay`. A `Retry-After` is still waited
      out exactly, however long it is.

24. **New kinds of object parse as `UnknownVariant`.** Where a field holds
    one of several kinds of object (a segment condition, a flow action, a
    form block), one the API adds after this release parses as
    `klaviyo_api.UnknownVariant`, with its `type` and fields in
    `model_extra`, rather than failing the response. Code that reads those
    fields should allow for it, for example with
    `isinstance(x, UnknownVariant)`.

25. **`FilterBuilder` keeps whitespace and non-ASCII characters inside
    values.** The legacy builder stripped all whitespace, so
    `equals("name", "Ada Lovelace")` sent `"AdaLovelace"`, and escaped
    non-ASCII, so `equals("name", "Zoë")` sent `"Zo\u00eb"`, which matches
    nothing. Check filters whose values contain spaces.

## What you get

Nothing below needs a change, but it's new:

- **Types follow `dict_responses`.** A default client's methods are typed as
  returning the model, and a `dict_responses=True` client's as the model or
  a dict, instead of always `Union[Model, Dict]`.
- **Beta endpoints**, under `client.beta` (the legacy SDK had none). The
  first use of each warns with `KlaviyoBetaWarning`. When one moves to GA,
  drop the `.beta` segment.
- **Per-block overrides:** `with client.options(timeout=300) as scoped:`
  applies settings to a block of calls, on the same connection pool.
- **Response metadata, new values and new fields:** `result.last_response`
  has the status and headers, a response enum accepts values added after
  the release (when parsing a response; `Enum("new")` in your own code
  still raises), and fields added after the release are kept in
  `model_extra`.
- **Pagination iterators:** `iter_profiles_items()` yields each item and
  `iter_profiles()` each page, following `links.next` for you.
- **`inline_includes=True`** puts each related resource from `included` in
  the relationship that names it.
- **`app_info=`** adds your integration's name to the User-Agent.

## Moving to asyncio

`AsyncKlaviyoClient` has the same resources, methods, arguments and models as
`KlaviyoClient`. Add `await` to each call, and use `async for` (and
`async with` for `client.options()`):

```python
import asyncio
from klaviyo_api import AsyncKlaviyoClient

client = AsyncKlaviyoClient(api_key="pk_xxx")

async def main():
    accounts = await client.Accounts.get_accounts()
    async for profile in client.Profiles.iter_profiles_items(page_size=100):
        ...

asyncio.run(main())
```

| `KlaviyoClient` (sync)                  | `AsyncKlaviyoClient`                          |
| ------------------------------------ | ------------------------------------------ |
| `client = KlaviyoClient(...)`           | `client = AsyncKlaviyoClient(...)`              |
| `client.Accounts.get_accounts()`     | `await client.Accounts.get_accounts()`     |
| `for page in client.X.iter_y():`     | `async for page in client.X.iter_y():`     |
| `with client.options(...) as s:`     | `async with client.options(...) as s:`     |
| `client.raw_request(...)`            | `await client.raw_request(...)`            |
| `client.close()`                     | `await client.aclose()`                    |
| `refresh_access_token=` plain function | plain or `async` function                |
