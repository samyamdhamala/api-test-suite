# API Test Suite — JSONPlaceholder

Automated API test suite for [JSONPlaceholder](https://jsonplaceholder.typicode.com), a free public REST API.

## What's tested

| File | Endpoints | Coverage |
|------|-----------|----------|
| `tests/test_posts.py` | GET /posts, GET /posts/{id}, POST /posts, PUT /posts/{id}, DELETE /posts/{id} | Status codes, headers, body schema, data-driven parametrize |
| `tests/test_users.py` | GET /users, GET /users/{id}, GET /users/{id}/posts | Schema validation, field presence, nested resources |
| `tests/test_error_cases.py` | All methods | 404 handling, empty payloads, Content-Type headers, response time |

## Setup

```bash
pip install -r requirements.txt
```

## Run tests

```bash
pytest tests/ -v
```

## Run with HTML report

```bash
pytest tests/ -v --html=report.html --self-contained-html
```

## Project structure

```
api-test-suite/
├── conftest.py          # shared fixtures: base_url, api_session
├── requirements.txt
├── tests/
│   ├── test_posts.py
│   ├── test_users.py
│   └── test_error_cases.py
└── README.md
```
