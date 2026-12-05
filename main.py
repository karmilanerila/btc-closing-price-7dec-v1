#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one exact Bitcoin price call plus one sentence of concrete
reasoning to entry.txt in the output directory.

The call: BTC closes 7 December at $44,907 — the 50% retrace of the
Dec 6 flush. The flush ran from the $48,980 session high down to the
$40,833 capitulation wick, a range of $8,147; its exact midpoint is
$44,906.50, rounded to the dollar. Short-covering stalls there after
$3.8B of liquidations cleared the weak hands, so the close lands on
the midpoint instead of reclaiming the highs or retesting the wick.
"""

import os

# Binance BTC/USDT, Dec 6 session (live, 6 Dec 2026): high $48,980,
# capitulation wick low $40,833. Range $8,147; midpoint $44,906.50.
FLUSH_HIGH_USD = 48980
FLUSH_LOW_USD = 40833

# Liquidations cleared in the flush, per the family board: $3.8B.
LIQUIDATIONS_BILLIONS = 3.8


def midpoint_price(low, high):
    """Midpoint of a range in whole dollars, halves rounding up."""
    return (low + high + 1) // 2


def validate_entry_text(text, price):
    """Zero-defect pre-check: gate format, one call, number fits reason.

    The call price must be the computed midpoint and must be the first
    dollar figure in the text, so the number follows from the mechanism
    the sentence names instead of sitting beside it.
    """
    if not 1 <= len(text) <= 240:
        raise ValueError("entry must be 1-240 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    call = "BTC Dec 7 close: ${:,}".format(price)
    if not text.startswith(call):
        raise ValueError("entry must open with the computed call price")
    return True


def build_entry_text():
    """One exact price plus one sentence of reasoning, 1-240 chars."""
    price = midpoint_price(FLUSH_LOW_USD, FLUSH_HIGH_USD)
    flush_size = FLUSH_HIGH_USD - FLUSH_LOW_USD
    text = (
        "BTC Dec 7 close: ${price:,}, the 50% retrace of the "
        "${size:,} Dec 6 flush, where short-covering stalls after "
        "${liq}B in liquidations.".format(
            price=price, size=flush_size, liq=LIQUIDATIONS_BILLIONS
        )
    )
    validate_entry_text(text, price)
    return text


def main():
    text = build_entry_text()
    encoded = text.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(encoded)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
