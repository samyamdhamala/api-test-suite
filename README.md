# API Test Suite — JSONPlaceholder


![Tests](https://github.com/samyamdhamala/api-test-suite/actions/workflows/tests.yml/badge.svg)

Automated API test suite for [JSONPlaceholder](https://jsonplaceholder.typicode.com), a free public REST API built with Python and pytest.

## What's tested

| File | Endpoints | Coverage |
|------|-----------|----------|
| `tests/test_posts.py` | GET /posts, GET /posts/{id}, POST /posts, PUT /posts/{id}, PATCH /posts/{id}, DELETE /posts/{id}, GET /posts?userId={id} | Status codes, headers, body schema, data-driven parametrize, query param filtering |
| `tests/test_users.py` | GET /users, GET /users/{id}, GET /users/{id}/posts | Schema validation, nested field checks, email format, boundary IDs |
| `tests/test_error_cases.py` | All methods | 404 handling, empty payloads, Content-Type across all methods, response time |

## Setup

```bash
pip install -r requirements.txt
```

## Run tests

```bash
pytest
```

`pytest.ini` sets `-v` and `--tb=short` by default, so no flags needed.

## Run a fast smoke check

```bash
pytest -m smoke
```

Runs only the critical-path tests (status codes on each method). Useful for a quick sanity check before a full run.

## Run with HTML report

```bash
pytest --html=report.html --self-contained-html
```

Opens in any browser — shows each test with timing and failure details.

## CI

Every push to `main` automatically runs the full suite via GitHub Actions. The badge at the top of this file reflects the current status. The HTML report is uploaded as a workflow artifact after each run.

## Project structure

```
api-test-suite/
├── .github/
│   └── workflows/
│       └── tests.yml    # GitHub Actions CI
├── conftest.py          # shared fixtures: base_url, api_session
├── pytest.ini           # default flags, registered markers
├── requirements.txt
├── tests/
│   ├── test_posts.py
│   ├── test_users.py
│   └── test_error_cases.py
└── README.md
```
