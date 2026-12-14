# olv-django-testguard

A dependency-free Python guard for Django developers. It compares the database
name your test run will use with an independently configured expected name.

## Usage

With `testguard.py` on your Python import path:

```python
import os
from testguard import verify_database_name

# Example: your test setup uses DB_NAME to select its database.
verify_database_name(os.environ.get("DB_NAME"), "test_app")
# Continue with test setup only if the check returns.
```

`verify_database_name("test_app", "test_app")` returns `None`.
`verify_database_name("app", "test_app")` raises `ValueError`. Missing,
empty, whitespace-only, and non-string values also raise `ValueError`.
Comparison is case-sensitive; leading and trailing spaces are not trimmed.

## Limitations

The guard checks only the two supplied names. It does not read Django settings,
resolve test-runner naming conventions, connect to a database, or verify the
host or credentials. Two servers can have databases with the same name.
Call it before database operations and supply the effective test database name,
not a base name that the runner will later change.

## Run the tests

From the repository root, run `python -m unittest discover -v`.

## License

[MIT](LICENSE)
