"""BTC Tomorrow variant 4: a dormant whale deposit meets thin bids.

One sentence, one exact close, one catalyst. Unlike the earlier
variants (ETF inflow squeeze, funding flush, dealer gamma pin), this
call rests on a single on-chain flow: a long-dormant wallet moving a
large stack onto an exchange into a thin weekend book.
"""

from pathlib import Path

CALL = (
    "BTC closes tomorrow lower at $90,180 as 18,400 BTC from a wallet "
    "dormant since 2019 hits Binance, swamping thin weekend bids."
)
MAX_CHARS = 160


def main() -> None:
    text = CALL.strip()
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert "\n" not in text
    assert text.endswith(".")
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
