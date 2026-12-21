# Klaviyo Python SDK

> [!NOTE]
> This is the beta of version 26, which adds a new SDK, `KlaviyoClient`.
> `pip install klaviyo-api` still installs version 25, whose code is on the
> [`legacy` branch](https://github.com/klaviyo/klaviyo-api-python/tree/legacy).
> To try the beta, run `pip install --pre klaviyo-api`. Code written for
> version 25 keeps working after the upgrade; see [MIGRATING.md](MIGRATING.md).
> The legacy SDK's documentation is its
> [version 25.0.0 README](https://github.com/klaviyo/klaviyo-api-python/blob/v25.0.0/README.md).

Python SDK for the [Klaviyo REST API](https://developers.klaviyo.com/en/reference),
with a sync and an async client.

- `KlaviyoClient` (sync) and `AsyncKlaviyoClient` (asyncio), both `httpx`-backed,
  with the same resources, methods and models
- Pydantic v2 response models for every endpoint, typed by how the client
  is configured (models, or dicts with `dict_responses=True`)
- Request bodies as plain `attributes=` dicts, checked against the spec
  before sending: the SDK builds the JSON:API document
- API-key or OAuth bearer-token auth
- Retries that are safe for writes, cursor pagination (by page or by item),
  per-call options, proxy/TLS knobs
- Typed errors per status, with the response's headers and parsed `errors`
- Fast to import: each resource and its models load the first time you
  use it, so `import klaviyo_api` loads only the clients and their
  dependencies (httpx and pydantic), not thousands of model classes
- MCP-ready: pydantic-typed methods drop straight into [FastMCP](https://gofastmcp.com)

---

## Install

```bash
pip install --pre klaviyo-api
```

`--pre` is needed while version 26 is in beta: without it, pip installs
version 25, the legacy SDK. Requires Python 3.11+.

## Quickstart

```python
from klaviyo_api import KlaviyoClient

client = KlaviyoClient(api_key="pk_xxx")
accounts = client.Accounts.get_accounts()
for acct in accounts.data:
    print(acct.id, acct.attributes.contact_information.organization_name)
```

For asyncio, use `AsyncKlaviyoClient`:

```python
import asyncio
from klaviyo_api import AsyncKlaviyoClient

client = AsyncKlaviyoClient(api_key="pk_xxx")

async def main():
    accounts = await client.Accounts.get_accounts()
    for acct in accounts.data:
        print(acct.id, acct.attributes.contact_information.organization_name)

asyncio.run(main())
```

That's the call shape: `client.<Tag>.<operationId>(...)`. Method names match
the spec's `operationId` 1:1, so each method has a page in the
[API reference](https://developers.klaviyo.com/en/reference/api_overview), at
`developers.klaviyo.com/en/reference/<operationId>` (for example,
[`get_profiles`](https://developers.klaviyo.com/en/reference/get_profiles)).
Each page has a Python sample of the call with this SDK, using the same values
as its curl example.

The two clients have the same resources, methods, arguments and models, and
take the same constructor arguments. The examples below use
`AsyncKlaviyoClient`. With `KlaviyoClient`, drop `await`, use `for` in place
of `async for` (and `with` in place of `async with` for `client.options()`),
and close a client with `close()` rather than `aclose()`.

### Managing HTTP resources

A client keeps a pool of HTTP connections, so create one and reuse it for
every call rather than one per request. Close it when you're done with it,
such as when your app shuts down: call `client.close()` (`await
client.aclose()` for `AsyncKlaviyoClient`), or use the client as a context
manager. A client that's never closed still has its connections closed when
it's garbage-collected, but Python reports each one as a `ResourceWarning`
(shown under `python -X dev` and in pytest).

```python
with KlaviyoClient(api_key="pk_xxx") as client:
    ...
# the client is closed here

async with AsyncKlaviyoClient(api_key="pk_xxx") as client:
    ...
```

## Auth

Pass exactly one of `api_key` or `access_token`. The client does not read
environment variables — credentials are explicit at construction.

```python
KlaviyoClient(api_key="pk_xxx")           # private API key
KlaviyoClient(access_token="oauth_xyz")   # OAuth bearer token
```

## Common patterns

See `example.py` for a runnable visual reference. The patterns covered:

| Pattern              | Code                                                     |
| -------------------- | -------------------------------------------------------- |
| List + single fetch  | `client.Profiles.get_profiles()` / `get_profile(id)`     |
| Pagination by page   | `async for page in client.Profiles.iter_profiles(...)`   |
| Pagination by item   | `async for p in client.Profiles.iter_profiles_items(...)` |
| Sparse fieldsets     | `fields_account=[...]` (returns a partial model)          |
| Compound docs        | `get_profile(id, include=["lists", "segments"])`         |
| Inline includes      | `KlaviyoClient(inline_includes=True)` (typed or dict)       |
| Filter expressions   | `filter=str(FilterBuilder()…)` — see [Filtering](#filtering) |
| Create               | `create_profile(attributes={"email": "…"})` — see [Request bodies](#request-bodies) |
| Update by ID         | `update_profile(id, attributes={"first_name": "Ada"})`   |
| Relationships        | `create_tag(attributes=…, relationships={"tag-group": "G1"})` |
| Relationship endpoints | `Lists.add_profiles_to_list(list_id, ids=[…])`         |
| Whole request body   | `body={"data": {...}}` or `body=ProfileCreateQuery(...)` |
| File upload          | `Images.upload_image_from_file(file=bytes_, name="…")`   |
| Beta endpoints       | `client.beta.Forms.get_forms(...)`                       |
| One call's options   | `get_profiles(request_options={"timeout": 60})`          |
| Per-block overrides  | `async with client.options(timeout=60) as scoped:`       |
| Response headers     | `resp.last_response.headers`                             |
| Endpoints not in the SDK yet | `await client.raw_request("GET", "/api/…")`      |
| Error handling       | `except NotFoundError` / `except KlaviyoAPIError as exc` |

### Pagination

`iter_<name>()` walks every page of a cursor-paginated endpoint, and
`iter_<name>_items()` walks every resource across those pages:

```python
async for profile in client.Profiles.iter_profiles_items(page_size=100):
    print(profile.id, profile.attributes.email)
```

An item iterator yields each page's `data` only. To read the related
resources a page's `included` carries, iterate pages, or turn on
[inline includes](#inline-includes-denormalize-compound-documents) so each
item carries its own.

### Response types

Methods return the endpoint's pydantic model. On a client made with
`dict_responses=True`, they return the decoded JSON instead, and the type
checker knows which: `client.Accounts.get_account(id)` is typed
`GetAccountResponse` on a default client and `GetAccountResponse |
dict[str, Any]` on a `dict_responses=True` one. A method is typed `| None`
only where it can return nothing: a 204 response, a `data: null`, or a
write, since some writes answer with an empty body.

- **Response metadata.** A model's `last_response` has the status and the
  headers, for example `resp.last_response.headers["RateLimit-Remaining"]`.
- **New values and fields.** A response enum accepts a value added to the
  API after this release: it parses as a member of the enum whose value is
  the new string. (Only when parsing a response: `Enum("new")` in your own
  code raises, and a response is first matched with enums closed, so a
  union whose members differ by an enum value picks the right one.) A field
  added after this release is kept, at any depth: read it from the model's
  `model_extra`. An object of a kind added after this release, in a field
  that holds one of several kinds (a segment condition, a flow action, a
  form block), parses as `klaviyo_api.UnknownVariant`, with its `type` and
  its fields in `model_extra`, instead of failing the response. Where the
  kinds have distinct `type` values, an object whose `type` names a kind the
  SDK knows but that doesn't match its model still fails the response.
- **Responses that don't match.** If a successful response doesn't match its
  model, the method raises `KlaviyoResponseValidationError` with the status,
  the headers and the decoded body, so a write that succeeded isn't lost.

### Endpoints the SDK doesn't have yet

`raw_request()` sends a request to any path with the client's auth,
revision, retries and error handling, and returns the status, headers and
decoded body:

```python
resp = await client.raw_request("GET", "/api/new-thing", params={"page[size]": 5})
resp.status_code, resp.headers, resp.body
```

## Filtering

Most list endpoints accept a `filter=` query string. The wire format is
`<operator>(<field>,<value>)`, joined by commas (AND). `FilterBuilder` is a
fluent builder that handles value serialization (datetimes, lists, quoting)
so call sites stay readable and type-checked.

```python
from datetime import datetime, timezone
from klaviyo_api import AsyncKlaviyoClient, FilterBuilder

client = AsyncKlaviyoClient(api_key="pk_xxx")
f = (
    FilterBuilder()
    .equals("subscribed", True)
    .greater_than("created", datetime(2026, 1, 1, tzinfo=timezone.utc))
)
profiles = await client.Profiles.get_profiles(filter=str(f))
```

### Operators

| Operator                        | Method                                              | Value types                       |
| ------------------------------- | --------------------------------------------------- | --------------------------------- |
| `equals(field, v)`              | `equals(field, v)`                                  | bool, int, float, str, datetime, `None` (null match) |
| `any(field, [v…])`              | `any(field, [v…])`                                  | list of the above (OR over field) |
| `less-than(field, v)`           | `less_than(field, v)`                               | int, float, datetime              |
| `less-or-equal(field, v)`       | `less_or_equal(field, v)`                           | int, float, datetime              |
| `greater-than(field, v)`        | `greater_than(field, v)`                            | int, float, datetime              |
| `greater-or-equal(field, v)`    | `greater_or_equal(field, v)`                        | int, float, datetime              |
| `contains(field, v)`            | `contains(field, v)`                                | str                               |
| `contains-any(field, [v…])`     | `contains_any(field, [v…])`                         | list of str                       |
| `contains-all(field, [v…])`     | `contains_all(field, [v…])`                         | list of str                       |
| `starts-with(field, v)`         | `starts_with(field, v)`                             | str                               |
| `ends-with(field, v)`           | `ends_with(field, v)`                               | str                               |
| `has(field)`                    | `has(field)`                                        | (existence check, no value)       |

### Conditionals: AND / OR / NOT

| Conditional             | Method                                | Notes                                           |
| ----------------------- | ------------------------------------- | ----------------------------------------------- |
| AND (implicit)          | chain method calls                    | the common case                                 |
| `or(c1, c2, …)`         | `or_(b1, b2, …)`                      | each `bi` is a single-clause `FilterBuilder`    |
| `and(c1, c2, …)`        | `and_(b1, b2, …)`                     | explicit; server unwraps to flat list           |
| `not(c)`                | `not_(b)`                             | takes one clause                                |

* Chained method calls combine with **AND** — the common case.
* For **OR across one field**, prefer `any(field, [v1, v2, …])`.
* For **OR across fields**, **NOT**, or explicit **AND**, use `or_` /
  `not_` / `and_`. Each conditional argument is a `FilterBuilder` carrying
  exactly one filter clause. The server permits at most one top-level
  conditional per query, and conditionals cannot themselves contain
  conditionals (single-level nesting only) — both are enforced at build
  time.

### Common patterns

```python
# Datetime range (inclusive lower, exclusive upper)
f = (
    FilterBuilder()
    .greater_or_equal("created", start_dt)
    .less_than("created", end_dt)
)

# OR over one field
f = FilterBuilder().any("email", ["a@x.com", "b@x.com"])

# OR across fields
f = FilterBuilder().or_(
    FilterBuilder().equals("country", "US"),
    FilterBuilder().equals("country", "CA"),
)

# AND alongside an OR conditional (mixed top-level)
f = (
    FilterBuilder()
    .equals("subscribed", True)
    .or_(
        FilterBuilder().equals("country", "US"),
        FilterBuilder().equals("country", "CA"),
    )
)

# Negation
f = FilterBuilder().not_(FilterBuilder().equals("status", "deleted"))

# Substring match + non-null check
f = FilterBuilder().contains("name", "smith").has("email")

# Null match (the inverse of `has`)
f = FilterBuilder().equals("deleted_at", None)

# Pass directly — __str__ wires through to build()
await client.Profiles.get_profiles(filter=str(f))
```

The wire format matches the legacy SDK's `FilterBuilder` (`klaviyo-api`
25.x), so filter strings port over unchanged from legacy code.

Per-revision filterable-field availability isn't enumerated in the SDK — the
server returns `400 '<field>' is not a filterable field for this resource.
The filterable fields on this resource are: …` if you pick one the endpoint
doesn't support on your pinned revision.

## Transport configuration

```python
KlaviyoClient(
    api_key="pk_xxx",
    revision="2026-04-15",
    timeout=None,                # the default: no timeout, as in the legacy SDK
    max_retries=3,
    max_delay=60.0,
    proxy="http://corp-proxy:8080",
    verify=True,                 # or a CA bundle path, or an ssl.SSLContext
    cert="client-cert.pem",      # or ("cert.pem", "key.pem"), for mutual TLS
    default_headers={"x-trace-id": "abc"},
    app_info="MyIntegration/1.2.0",  # appended to the User-Agent
    dict_responses=False,        # True returns raw dicts everywhere
)
```

`base_url` must be `https://` (`http://` only for `localhost`), since the
credentials go with every request. A `cert` is used by that client only.
With your own `ssl.SSLContext` as `verify`, load the client certificate
into it (`load_cert_chain()`) instead of passing `cert`.

`max_retries` is the number of retries after the first attempt, with
exponential backoff and jitter capped at `max_delay`. A `Retry-After` is
waited out exactly as given, however long it is, as in the legacy SDK (an
`inf` or unparsable one falls back to the backoff). There's no timeout
unless you set one, also as in the legacy SDK, since some endpoints take
minutes. Which failures are retried depends on whether the request is
safe to repeat:

| Failure | GET, PUT, DELETE | POST, PATCH |
| --- | --- | --- |
| 429 | retried | retried |
| 500, 502, 503, 504, 524 | retried | not retried: the write may have happened |
| Connection never opened (refused, DNS, connect timeout, no free connection) | retried | retried |
| Timeout or network error after the request was sent | retried | not retried |

A network failure that isn't retried, or still fails after the retries,
raises `KlaviyoConnectionError`, with the `httpx` exception as its cause.
Only a 2xx response is a success: the SDK doesn't follow redirects, so a
3xx raises `KlaviyoAPIError` (it usually means `base_url` is wrong).

The client sends `User-Agent: klaviyo-api-python/<version> (sync)
python/<version> httpx/<version>`, with `(async)` for `AsyncKlaviyoClient`,
followed by `app_info` if you set it. A `User-Agent` in `default_headers`
replaces it. The bundled legacy `KlaviyoAPI` sends `(legacy)` in the same
place, so Klaviyo can count usage of each client.

Logs go to `logging.getLogger("klaviyo_api")`: debug per request, warning
on a retry or a token refresh, info for a 4xx that wasn't retried (a 404 or
409 is often expected), and error when retries run out, for a connection
failure, a redirect, or a 5xx that wasn't retried. They never include
credentials.

### One call's options

Every method takes `request_options=` to change the timeout, the retries or
the headers for that call only:

```python
await client.Profiles.get_profiles(
    request_options={"timeout": 120.0, "max_retries": 0, "headers": {"X-Trace-Id": "abc"}},
)
```

`"timeout": None` turns the timeout off for that call, and any other key
raises `TypeError`. `Authorization`, `revision` and `accept` can't be set
this way; use the constructor or `client.options()` for those.

## Request bodies

Pass a request body's attributes as a dict, and the SDK builds the JSON:API
document around them, with the resource's `type`:

```python
await client.Profiles.create_profile(attributes={"email": "ada@example.com"})
# sends {"data": {"type": "profile", "attributes": {"email": "ada@example.com"}}}
```

- **Updates by ID.** The path's ID goes into `data.id` for you:

  ```python
  await client.Profiles.update_profile("P1", attributes={"first_name": "Ada"})
  ```

  An attribute you leave out isn't changed; one set to `None` is cleared.
- **Relationships** take plain IDs: one ID for a to-one relationship (`None`
  to clear it), a list for a to-many one. The keys are the API's names.

  ```python
  await client.Tags.create_tag(attributes={"name": "VIP"}, relationships={"tag-group": "G1"})
  await client.Campaigns.create_campaign(
      attributes={"definition": {"name": "Spring sale"}},
      relationships={"tags": ["t1", "t2"]},
  )
  ```
- **`meta=`** fills `data.meta`, on the endpoints that have one, such as
  `update_profile`'s patch operations:

  ```python
  await client.Profiles.update_profile(
      "P1", meta={"patch_properties": {"unset": ["old_field"]}}
  )
  # sends {"data": {"type": "profile", "id": "P1",
  #                 "attributes": {}, "meta": {"patch_properties": {"unset": ["old_field"]}}}}
  ```
- **Relationship endpoints** take the related resources' IDs as `ids=`:

  ```python
  await client.Lists.add_profiles_to_list("L1", ids=["p1", "p2"])
  ```
- **Bodies that name a resource**, such as a send job, take its ID as `id=`:
  `await client.Campaigns.send_campaign(id="C1")`.

The SDK checks `attributes=` against the spec before sending, so a
misspelled or unknown attribute raises `pydantic.ValidationError` instead of
being dropped, at any depth (`{"location": {"citty": …}}` too), and a type
checker catches it first. A model you build yourself refuses unknown keyword
arguments the same way, including in the models nested inside it: each method's
`attributes=` is typed by a `TypedDict` in `klaviyo_api.apis.<tag>.params`.
`attributes=` also takes the pydantic attributes model.

### The whole document

`body=` takes the whole JSON:API document, as a dict or the typed model:

```python
from klaviyo_api.apis.profiles.models import ProfileCreateQuery

await client.Profiles.create_profile(
    body={"data": {"type": "profile", "attributes": {"email": "x@y.com"}}}
)
await client.Profiles.create_profile(
    body=ProfileCreateQuery.model_validate(
        {"data": {"attributes": {"email": "x@y.com"}}}
    )
)
```

A dict body is the escape hatch for a field the API has but this release's
models don't: it isn't validated, and its keys are sent as you wrote them.
The SDK only fills in what it can: a missing `type` on each resource, the
`data.id` of an update by ID (a different `data.id` raises `ValueError`),
and `datetime`s, written as ISO 8601. Your dict isn't changed. Pair it with
`dict_responses=True` when you want both directions to be raw dicts.

## Inline includes (denormalize compound documents)

JSON:API `?include=...` responses split related resources into a
top-level `included` array, and the relationship blocks under each
resource carry only `{type, id}` identifiers. The caller is expected
to stitch — match identifiers against `included` to get the full
shape. For LLMs and one-off scripts that's friction.

`KlaviyoClient(inline_includes=True)` does the stitching. The transport
rewrites every `relationships.<rel>.data` slot in the top-level `data`
to point at the matching full resource object from `included`, then
drops `included`. Works with both the typed and dict response paths:

```python
# Typed mode — pydantic-typed all the way through.
client = AsyncKlaviyoClient(api_key="pk_xxx", inline_includes=True)
resp = await client.Profiles.get_profile("AbC123", include=["lists", "segments"])
# resp.data.relationships.segments.data[0] is a real
# SegmentResponseResource — `.attributes.name` works via dot notation.
# resp.included is None (dropped during inlining).

# Dict mode — same shape, but plain dicts.
dict_client = AsyncKlaviyoClient(
    api_key="pk_xxx", dict_responses=True, inline_includes=True
)
resp = await dict_client.Profiles.get_profile("AbC123", include=["lists"])
# resp["data"]["relationships"]["lists"]["data"][0] is the full list dict.
```

How the typed path works: relationship-data fields inside compound-doc
responses are codegen'd as unions
`list[<X>ResourceIdentifier | <X>ResponseResource]`. Pydantic accepts
either shape — the bare-identifier when `inline_includes` is off, the
full resource when it's on. The widening is scoped to compound-doc
trees only; standalone relationship-endpoint responses (the tiny
`/api/x/{id}/relationships/y` ones) keep their narrow Identifier types
so their schemas don't pull in heavy attribute trees they'd never use.

Notes:
- Single pass: inlined resources keep their own `relationships` blocks
  unchanged. We don't recurse into them.
- Resources that a relationship references but that aren't in
  `included` keep their bare-identifier form.

## Per-block overrides

Most workflows want one client with one config. Sometimes a few calls
need different settings — a timeout for a call that shouldn't hang, raw
dicts for a block of calls, an extra trace header for one request.
`client.options(**overrides)` is an async context manager that yields a
scoped client with the overrides applied to that block only:

```python
client = AsyncKlaviyoClient(api_key="pk_xxx")
# default config
await client.Profiles.get_profile(pid)

# raw dicts + a 30-second timeout for this block only
async with client.options(dict_responses=True, timeout=30.0) as scoped:
    raw = await scoped.Profiles.get_profile(pid)
    await scoped.Lists.get_lists()  # same overrides

# back to defaults
await client.Profiles.get_profile(pid)
```

Accepts any `KlaviyoClient(...)` constructor kwarg
(`dict_responses`, `inline_includes`, `timeout`, `max_retries`,
`max_delay`, `revision`, `default_headers`, `app_info`, `proxy`, `verify`,
`cert`, or `api_key` / `access_token` to swap auth: pass `api_key=None`
with `access_token=`, and the other way round). Typo'd names raise
`TypeError` before any I/O. Overrides not specified inherit from the
direct parent (so nested `options()` blocks compose).

The scoped client shares the parent's connection pool, so a block is
cheap. Only `base_url`, `proxy`, `verify` or `cert` need a new pool: the
scoped client then gets its own, closed when the block exits. For a single
call, `request_options=` is simpler.

## API revisions

Each SDK release targets one Klaviyo API revision: `KlaviyoClient` sends it in
the `revision` header, and the resources and models are generated from that
revision's spec. A new SDK release can move to a newer revision. To stay on
one revision, pin the package version. See [`CHANGELOG.md`](./CHANGELOG.md)
for the revision each release targets.

## Beta endpoints

> ⚠️ **Beta endpoints are unstable and not for production use.** Their
> request and response shapes may change, fields may be added or removed,
> and entire endpoints may disappear without notice. Klaviyo does not
> guarantee backwards compatibility on beta endpoints, and they are not
> covered by the [standard deprecation policy](https://developers.klaviyo.com/en/docs/api_versioning_and_deprecation_policy#beta-revisions).
> Use them only for evaluation and feedback.

Beta endpoints live at the same URLs as their stable counterparts but ride
a `.pre` revision header. They live in a separate namespace. Each beta call
sends the `.pre` revision its models were generated against, whatever
`revision=` the client has: `revision=` changes only the stable calls.

```python
from klaviyo_api import AsyncKlaviyoClient

client = AsyncKlaviyoClient(api_key="pk_xxx")
forms = await client.beta.Forms.get_forms()
```

The first import of `client.beta.*` raises a `KlaviyoBetaWarning`.

When a beta endpoint promotes to GA, callers drop the `.beta` segment:

```python
# beta
await client.beta.Forms.get_forms()
# GA — same args, same return shape
await client.Forms.get_forms()
```

## LLM and MCP usage

Every endpoint method is fully typed at both input and output: arguments
use `Literal` enums where the spec restricts values, and return types are
pydantic v2 models with descriptions and examples preserved from the
spec. That shape drops directly into MCP servers, agent frameworks, and
schema-validating tools without a second codegen step — the type
annotations are sufficient input for any introspecting framework.

A few notes for AI agents and MCP tooling:

- Methods names match `operationId` from the spec, so a slug like
  `get_campaign_recipient_estimation` resolves to
  `client.Campaigns.get_campaign_recipient_estimation(id)`.
- Response models live at `klaviyo_api.apis.<tag>.models` for stable
  and `klaviyo_api.beta.<tag>.models` for beta. Both clients share them.
- Each resource class exists once per client: `Campaigns` (sync) and
  `AsyncCampaigns`, both exported from `klaviyo_api.apis` (and
  `klaviyo_api.beta`), with the same `__metadata__` on every method.
- Request bodies flatten to `attributes=` (a `TypedDict` per method, in
  `klaviyo_api.apis.<tag>.params`), `relationships=` (plain IDs), `meta=`,
  `id=` and `ids=`, which map onto a tool's arguments more directly than a nested
  JSON:API document.
- All public types re-export from `klaviyo_api`: `KlaviyoClient`,
  `AsyncKlaviyoClient`, the errors (below), `KlaviyoBetaWarning`,
  `FilterBuilder`, `RequestOptions`, `RawResponse`, `ResponseInfo` and
  `UnknownVariant`.
- Sparse fieldsets (`fields_profile=["email"]`) return a partial model: the
  fields the API sent are typed as usual, an optional field it left out is
  `None`, and reading a required one it left out raises `AttributeError`.
  With `dict_responses=True` you get the dict, as for any call.

## Migrating from the legacy SDK

Coming from `klaviyo-api` 25.x or earlier? The package still includes the
legacy SDK unchanged, so `from klaviyo_api import KlaviyoAPI` and
`openapi_client` keep working after the upgrade. It calls API revision
`2026-10-15`, gets no new endpoints, and will be removed in October 2028,
when that revision retires; using it warns with `KlaviyoDeprecationWarning`. When you move to `KlaviyoClient`,
which you can do one call site at a time, see [`MIGRATING.md`](./MIGRATING.md)
for a side-by-side guide. Until then, the legacy SDK's documentation is its
[version 25.0.0 README](https://github.com/klaviyo/klaviyo-api-python/blob/v25.0.0/README.md), which matches the bundled copy.

## Errors

Every error the SDK raises while making a request is a `KlaviyoError`:

| Error | When |
| --- | --- |
| `KlaviyoAPIError` | The API returned a status other than 2xx, after any retries. Base class of the ones below; raised itself for a redirect. |
| `BadRequestError` | 400, and any other 4xx without its own class (such as 422) |
| `AuthenticationError` | 401 (after a token refresh, if `refresh_access_token` is set) |
| `PermissionDeniedError` | 403: usually a missing scope |
| `NotFoundError` | 404 |
| `ConflictError` | 409 |
| `RateLimitError` | 429, after the retries. `retry_after` has the seconds the API asked for. |
| `ServerError` | 5xx |
| `KlaviyoConnectionError` | No usable response: the connection failed or timed out, or the body couldn't be decoded. Also raised for a call on a closed client. The `httpx` exception is its `__cause__`. |
| `KlaviyoResponseValidationError` | A successful response didn't match its model. Has the decoded `body`. |

```python
from klaviyo_api import KlaviyoAPIError, NotFoundError

try:
    await client.Accounts.get_account("missing")
except NotFoundError:
    ...
except KlaviyoAPIError as exc:
    print(exc.status, exc.headers.get("X-Request-Id"))
    for error in exc.errors:  # the response's JSON:API `errors`, parsed
        print(error.code, error.detail, error.pointer)
```

`exc.body` is the decoded response body: a dict for JSON, else the text.

`KlaviyoAuthError` (a `KlaviyoError` and a `ValueError`) is raised at
construction if `api_key` and `access_token` are both missing or both
supplied, or if one is empty or has whitespace, control or non-ASCII
characters inside it (surrounding whitespace, such as a trailing newline,
is removed). It's also raised during a request if `refresh_access_token`
returns such a token. Its message never includes the credential.

`raw_request()` takes a path, or a URL on the client's `base_url`; a URL on
another host raises `ValueError`. Bad arguments, such as an unknown
`request_options` key, raise `TypeError` or `ValueError` before any request
is sent.

## License

[License](./LICENSE)
