"""A bearish continuation call for Bitcoin's 7 December daily close."""

import os
from pathlib import Path

CALL = (
    "$41,864",
    "the weekend bounce is sold into Monday spot-ETF outflows, forcing "
    "leveraged longs to liquidate through the prior low and leaving the "
    "daily candle closing near its bottom.",
)


def render() -> str:
    return " \u2014 ".join(CALL)


if __name__ == "__main__":
    entry = render()
    if not 1 <= len(entry) <= 240:
        raise ValueError(len(entry))
    target = Path(os.environ.get("OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(entry, encoding="utf-8")
