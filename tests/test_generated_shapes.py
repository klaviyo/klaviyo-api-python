"""Checks on the generated code's shape: path encoding, models that refer to
themselves, and relationship unions that `inline_includes=True` relies on."""
from __future__ import annotations

import importlib
import pkgutil
import typing

import httpx
import pytest
from pydantic import BaseModel

import klaviyo_api.apis
import klaviyo_api.beta
from klaviyo_api import KlaviyoClient


def _model_modules() -> list[str]:
    names = []
    for pkg in (klaviyo_api.apis, klaviyo_api.beta):
        for info in pkgutil.iter_modules(pkg.__path__):
            names.append(f"{pkg.__name__}.{info.name}.models")
    return names


@pytest.mark.parametrize(
    ("value", "sent"),
    [
        ("a/b", "a%2Fb"),
        ("x?y#z", "x%3Fy%23z"),
        ("sku 1", "sku%201"),
        ("50%", "50%25"),
        ("Zoë", "Zo%C3%AB"),
        # IDs the API returns are already encoded: sent back unchanged.
        ("$custom:::$default:::a%2520b", "%24custom%3A%3A%3A%24default%3A%3A%3Aa%2520b"),
    ],
)
def test_path_parameters_are_encoded_for_the_path(value: str, sent: str) -> None:
    requests: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        requests.append(request)
        return httpx.Response(404, json={"errors": []})

    client = KlaviyoClient(api_key="pk_test", max_retries=0, dict_responses=True)
    client._transport._http = httpx.Client(
        base_url="https://a.klaviyo.com", transport=httpx.MockTransport(handler)
    )
    with pytest.raises(Exception):
        client.Catalogs.get_catalog_item(id=value)
    assert requests[0].url.raw_path.decode().split("?")[0] == f"/api/catalog-items/{sent}"


@pytest.mark.parametrize("module", _model_modules())
def test_no_model_requires_itself(module: str) -> None:
    # A required field typed as its own class can never validate (the beta
    # `LocationResponseData.data: LocationResponseData` bug).
    mod = importlib.import_module(module)
    for name, cls in vars(mod).items():
        if not (isinstance(cls, type) and issubclass(cls, BaseModel)) or cls.__module__ != module:
            continue
        for field_name, info in cls.model_fields.items():
            if info.is_required():
                assert info.annotation is not cls, f"{name}.{field_name} requires {name}"


def test_beta_list_responses_hold_resources() -> None:
    from klaviyo_api.beta.location_hub import models

    item = typing.get_args(models.LocationResponseDataListWrapper.model_fields["data"].annotation)[0]
    assert "type" in item.model_fields and "data" not in item.model_fields
    assert models.LocationResponseDocument.model_fields["data"].annotation is models.LocationResponseData


def test_beta_single_resource_methods_return_the_document() -> None:
    from klaviyo_api.beta.location_hub.sync_api import LocationHub

    for method in (LocationHub.create_location, LocationHub.get_location, LocationHub.update_location):
        assert "LocationResponseDocument" in str(method.__annotations__["return"]), method.__name__


@pytest.mark.parametrize(
    ("module", "cls", "resource"),
    [
        ("klaviyo_api.apis.campaigns.models", "AudienceResponseRelationshipsCampaignMessages", "MessageResponseResource"),
        ("klaviyo_api.apis.flows.models", "FlowResponseRelationshipsFlowActions", "FlowActionEncodedResponseResource"),
    ],
)
def test_relationship_data_takes_the_inlined_resource(module: str, cls: str, resource: str) -> None:
    # Identifier and resource names differ here, so they're matched by `type`.
    mod = importlib.import_module(module)
    assert resource in str(getattr(mod, cls).model_fields["data"].annotation)
