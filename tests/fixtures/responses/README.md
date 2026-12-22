# Response payload fixtures

JSON payloads checked into this tree get parametrized into a single test that
asserts each one validates cleanly against its declared pydantic response
model. Keeps spec drift visible: when production ships a payload shape the
generated models don't expect, this test fails before users hit it.

## Adding a fixture

1. Drop the payload at `tests/fixtures/responses/<descriptor>.json`.
2. Register it in `tests/test_response_models.py::CASES` with the model class
   it should validate against.

## Eventual goal

Run a much larger corpus harvested from real-world API traffic (sanitized),
not just hand-curated examples. Today's set is a smoke layer; the corpus is
how we'll catch the cases the spec doesn't.

**Sanitize before committing.** Strip account IDs, emails, phone numbers,
and any customer-identifying string. Examples shipped here are synthetic.
