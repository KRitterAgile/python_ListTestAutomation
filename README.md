# ListTestAutomation
This application is a test application designed to run a full list through the ListEngine API to test all endpoints. It will form the basis for the End-To-End test suite added later.

---

## Running the Tests in PyCharm

1. Open the **Terminal** panel in PyCharm (bottom toolbar)
2. Activate the virtual environment:
   ```
   venv\Scripts\activate
   ```
   You'll see `(venv)` appear at the start of the prompt when it's active.
3. Run the full test suite:
   ```
   pytest -v
   ```

Other useful run commands:
```
pytest tests/test_list.py -v        # run one file only
pytest -k "TestListCreate" -v       # run one test class by name
pytest -x                           # stop on the first failure
pytest -s                           # show print output (useful for debugging response bodies)
```

---

## How the Tests Are Structured

### `api/client.py`

The client wraps `requests.Session` instead of making raw `requests.get()` calls. The session gives you connection pooling (faster repeated calls to the same host) and a single place to set headers. Right now that's just `Content-Type: application/json`, but if auth headers are ever needed, you add them once here and every call picks them up automatically — no changes to any test.

The base URL is read from an environment variable at module load time, with the test server as the default. This means tests never have hardcoded URLs, and you can point the whole suite at a different server with one env var.

Each method returns the raw `requests.Response` object — it doesn't parse JSON or raise exceptions on non-200 responses. This is intentional: **tests should decide what a bad response means**, not the client. A 404 might be a failure in one test and the expected outcome in another.

### `tests/conftest.py`

The `client` fixture is `scope="session"` — one `ListEngineClient` instance shared across every test in the run. No overhead spinning up a new session per test.

Session-scoped fixtures manage the stateful list lifecycle. They are **lazy** — pytest only creates a fixture when a test actually requests it, so tests that don't need a list pay zero cost. The fixture chain flows IDs downward:

- `created_list` — calls POST /list once, yields the response body. If creation fails (e.g. a 500), every test that depends on it is marked as an error immediately, which surfaces the root cause clearly.
- `list_id` — extracts the integer ID from `created_list` for convenience.
- `updated_list` — calls PUT /list once with the update payload, yields the response. Defined last so it only fires after the Get tests have already run against the pre-update state.

### `tests/test_data_definition.py`

Each test class maps to one endpoint. Each test method checks exactly one thing. This matters because when a test fails, you know immediately *what* broke:

- `test_status_200` — is the server reachable and the endpoint valid?
- `test_returns_list` — is the response shape correct at the top level?
- `test_contains_records` — is there actual data, or is this an empty response?
- `test_records_have_id_field` — does each record have the primary key field the rest of the tests will depend on?

If you had one test that checked all four things, a status 500 would mask the shape assertions and you'd have to dig into the error to understand what actually failed. Separate tests give you a precise failure point.

### `tests/test_list.py`

Covers the full List CRUD lifecycle in four test classes, ordered to match the natural API workflow.

**`TestListCreate`** — asserts on the response body returned by the `created_list` fixture. The fixture already confirms the call succeeded (status 200); these tests verify the response *shape*: that the `Id` and `Name` fields are present and that the name matches what was sent.

**`TestListGetById`** — calls `GET /list/{id}` directly. Verifies the server returns a single object (not a list), that the ID in the response matches what was requested, and that the expected fields are present. These run before the update fixture fires, so they see the original state of the list.

**`TestListsGetByFilters`** — calls `GET /lists` with query parameters. The response is a **paginated wrapper** (not a bare list) with fields `lists`, `total`, `offset`, and `limit`. Tests assert on the wrapper shape, then drill into `response.json()["lists"]` to verify the created list appears in the results.

**`TestListUpdate`** — asserts on the response body returned by the `updated_list` fixture. Verifies the response contains an `Id` and that the `Name` reflects the updated value. A final test calls `GET /list/{id}` independently to confirm the server persisted the change — not just that the PUT response said it did.

### A note on shape vs. value assertions

The current tests assert on response *shape* (is the field present?) rather than specific *values* (is this field equal to X?). Shape assertions are more stable — they survive data changes in the test environment. Value-level assertions can be added later, once the data the API reliably returns is well understood.
