import hypothesis.strategies as st
from hypothesis import settings


constant = st.from_regex(r"[0-9]+", fullmatch=True)

expression = st.deferred(
    lambda: st.builds(
        _join_with_ops,
        parts=st.lists(term, min_size=1, max_size=5),
        ops=st.lists(st.sampled_from(["+", "-"]), min_size=0, max_size=4),
    )
)

# term = factor { ("*"|"/") factor }
term = st.deferred(
    lambda: st.builds(
        _join_with_ops,
        parts=st.lists(factor, min_size=1, max_size=5),
        ops=st.lists(st.sampled_from(["*", "/"]), min_size=0, max_size=4),
    )
)

# factor = constant | "(" expression ")"
factor = st.deferred(
    lambda: st.one_of(
        constant,
        expression.map(lambda e: f"({e})"),
    )
)


def _join_with_ops(parts: list[str], ops: list[str]) -> str:
    if not parts:
        return "0"

    needed = len(parts) - 1
    ops = (ops * (needed // max(len(ops), 1) + 1))[:needed] if ops else []
    while len(ops) < needed:
        ops.append("+")

    result = parts[0]
    for op, part in zip(ops, parts[1:]):
        result = f"{result}{op}{part}"
    return result


def expr() -> st.SearchStrategy[str]:
    return expression
