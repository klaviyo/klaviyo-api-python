"""Code written for the legacy SDK (25.0.0), as its README shows it. It must
type-check as it did against 25.0.0, where `klaviyo_api` was untyped."""

from klaviyo_api import KlaviyoAPI
from klaviyo_api.filter_builder import FilterBuilder
from openapi_client.exceptions import ApiException

klaviyo = KlaviyoAPI("pk_xxx", max_delay=60, max_retries=3, test_host=None)
oauth = KlaviyoAPI(None, access_token="token")

builder = FilterBuilder()
builder.equals("email", "ada@example.com")
profiles = klaviyo.Profiles.get_profiles(filter=builder.build(), page_size=10)

try:
    klaviyo.Profiles.create_profile({"data": {"type": "profile", "attributes": {"email": "a@b.com"}}})
except ApiException as e:
    print(e.status)
