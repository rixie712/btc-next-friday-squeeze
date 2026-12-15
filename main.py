"""Bitcoin Friday call, squeeze edition."""

import pathlib

CALL_LINE = "$97,420 next Friday: steady ETF inflows meet a crowded short book above $95k, and the shorts get squeezed first."


def emit_call():
    target = pathlib.Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(CALL_LINE, encoding="utf-8")
    print(CALL_LINE)


if __name__ == "__main__":
    emit_call()
