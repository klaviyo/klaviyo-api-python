# Contributing

Thanks for helping improve the Klaviyo Python SDK.

## Most of this SDK is generated

Klaviyo generates this SDK from its OpenAPI spec and regenerates it as the
API changes. A regeneration overwrites these files:

- `klaviyo_api/apis/` and `klaviyo_api/beta/`: the resources, their methods
  and their models
- `klaviyo_api/client.py` and `klaviyo_api/_beta_namespace.py`
- the version in `setup.py`, and the release entries in `CHANGELOG.md`

So please don't open a pull request that edits them: the next release would
undo the change. Instead, [open an issue](https://github.com/klaviyo/klaviyo-api-python/issues) that describes the
problem, such as a wrong type, a missing field or a confusing docstring. We'll
fix it in the generator or the API spec, and the fix ships in a later
release.

The legacy SDK's files are a frozen copy of version 25.0.0:
`klaviyo_api/wrapper.py`, `custom_retry.py`, `filter_builder.py` and the
`openapi_client/` package. A test checks they stay byte-identical, so a pull
request can't change them here. Fixes for the legacy SDK go to the
[`legacy` branch](https://github.com/klaviyo/klaviyo-api-python/tree/legacy),
which releases version 25.x.

The rest is written by hand: the clients' shared code (`klaviyo_api/_*.py`,
except `_beta_namespace.py`), `exceptions.py`, the tests and the docs. Pull
requests to these are welcome.

## Reporting a bug

Please include:

- the SDK version (`pip show klaviyo-api`) and your Python version;
- the method you called, and what you expected to happen;
- the error or the response you got.

Leave out API keys, access tokens and customer data.

## Running the tests

On Python 3.11 or later:

```bash
pip install -e ".[dev]"
pytest
mypy klaviyo_api
```

A change to an async module (`_transport.py`, `_base_client.py`,
`_decorators.py`) needs the same change in its sync copy (`_sync_*.py`), so
the two clients keep behaving the same way.

## Security issues

Please don't report security issues in public GitHub issues. See
[Klaviyo's security page](https://www.klaviyo.com/security) for how to report
them.
