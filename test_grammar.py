import pytest
from hypothesis import given, settings, HealthCheck

from grammar import expr

@settings(max_examples=100, suppress_health_check=[HealthCheck.too_slow])
@given(expression=expr())
def test_print(expression: str) -> None:
    print(expression)

    assert isinstance(expression, str), "Generated value must be a string"
    assert len(expression) > 0, "Generated expression must not be empty"

    allowed = set("0123456789+-*/() ")
    invalid_chars = set(expression) - allowed
    assert not invalid_chars, (
        f"Expression contains invalid characters: {invalid_chars!r}\n"
        f"Expression was: {expression!r}"
    )

    depth = 0
    for ch in expression:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        assert depth >= 0, f"Unmatched ')' in: {expression!r}"
    assert depth == 0, f"Unmatched '(' in: {expression!r}"
