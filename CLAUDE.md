# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Purpose

A pytest-based E2E test suite that exercises all endpoints of the ListEngine REST API by running a full list through its lifecycle. The Postman collection in `postman collection/List Engine API.postman_collection.json` is the source of truth for endpoint shapes and test data.

**Base URL:** `https://testlistengineapi.agile-ed.com/api` (test server, no auth required)

## Architecture

```
api/client.py         # ListEngineClient — thin requests.Session wrapper, returns raw Response
tests/conftest.py     # Session-scoped pytest fixtures for the list lifecycle
tests/test_*.py       # One file per endpoint group
```

The API client (`ListEngineClient`) has four methods — `get`, `post`, `put`, `delete` — that build the full URL and pass `**kwargs` through to `requests`. No JSON parsing happens inside the client; tests assert on the raw response.

### Stateful fixture chain

Tests exercise a stateful lifecycle. Session-scoped fixtures flow IDs downward:

```
client
  └─ created_list  →  POST /list
       └─ list_id
            └─ segment_1  →  POST /list/{id}/segment
            └─ segment_2  →  POST /list/{id}/segment
                 └─ segment_detail_discrete
                 └─ segment_detail_range
```

Each layer is added as a new test phase. Data Definition tests only need `client`.

### Postman collection notes

- Postman variables `{{list_id}}`, `{{segment_1}}`, `{{segment_2}}`, `{{segment_3}}` map to fixture values
- Items prefixed "UHP -" and "N/A Not Implemented Yet" in the collection are not tested
- `UserId: 59248`, `clientId: 3` are the test user/client used throughout

## Development Setup

```bash
python -m venv venv
source venv/Scripts/activate  # Windows (bash)
pip install -r requirements.txt
```

To override the server (e.g. for local development at `http://localhost:5277/api`), create a `.env` file:

```
BASE_URL=http://localhost:5277/api
```

## Running Tests

```bash
pytest                              # run all tests
pytest -v                           # verbose — shows each test name
pytest tests/test_data_definition.py  # run one file
pytest -k "test_status_200"         # run by name pattern
pytest -x                           # stop on first failure
pytest -s                           # show print output (useful for debugging response bodies)
BASE_URL=http://localhost:5277/api pytest  # run against a different server
```

## IDE

Developed in PyCharm. IDE files are gitignored.
