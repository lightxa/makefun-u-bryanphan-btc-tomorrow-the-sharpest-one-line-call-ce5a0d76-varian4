"""Emit a single sharp BTC call for tomorrow.

The program is intentionally small and deterministic: it assembles one
prewritten market call, validates the one-line contract, and stores the
result where the harness expects to collect it.
"""

from pathlib import Path


CALL_FRAGMENTS = (
    "BTC closes tomorrow lower at $90,180 as 18,400 BTC ",
    "from a wallet dormant since 2019 hits Binance, ",
    "swamping thin weekend bids.",
)

MIN_LENGTH = 1
MAX_LENGTH = 160
PRIMARY_DESTINATION = Path("/output/entry.txt")
LOCAL_FALLBACK = Path("output/entry.txt")


def assemble_call() -> str:
    """Join the call fragments into the exact finished sentence."""
    return "".join(CALL_FRAGMENTS).strip()


def validate_call(call: str) -> str:
    """Enforce exactly one non-empty line within the length limit."""
    if "\n" in call or "\r" in call:
        raise ValueError("entry must be a single line")
    if not MIN_LENGTH <= len(call) <= MAX_LENGTH:
        raise ValueError(
            f"entry length {len(call)} outside {MIN_LENGTH}..{MAX_LENGTH}"
        )
    return call


def persist(call: str) -> Path:
    """Write the call, preferring the harness output directory."""
    payload = call + "\n"
    try:
        PRIMARY_DESTINATION.parent.mkdir(parents=True, exist_ok=True)
        PRIMARY_DESTINATION.write_text(payload, encoding="utf-8")
        return PRIMARY_DESTINATION
    except OSError:
        LOCAL_FALLBACK.parent.mkdir(parents=True, exist_ok=True)
        LOCAL_FALLBACK.write_text(payload, encoding="utf-8")
        return LOCAL_FALLBACK


def main() -> None:
    destination = persist(validate_call(assemble_call()))
    print(f"wrote {destination}")


if __name__ == "__main__":
    main()
