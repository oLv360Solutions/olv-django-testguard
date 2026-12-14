"""Check a database name before running tests, without connecting to it."""


def verify_database_name(actual: str, expected: str) -> None:
    """Raise ValueError unless both names are nonblank strings and match exactly."""
    for label, name in (("actual", actual), ("expected", expected)):
        if not isinstance(name, str) or not name.strip():
            raise ValueError(f"The {label} database name must be a nonblank string.")

    if actual != expected:
        raise ValueError("The database name does not match the expected test name.")
