"""Software model of the approximate radix-4 Booth multiplier (signed 8 x 8 bits).

Columns 5 to 15 follow the exact Booth rules. Columns 0 to 4 of every partial
product are dropped and the product's low five bits are fixed at 10000.
"""

CUT = 5
FIXED = 0b10000
MASK = 0xFFFF


def digits(b):
    """Booth digits of b, lowest first. Each one is in {-2, -1, 0, 1, 2}."""
    bits = (b & 0xFF) << 1
    return [
        (bits >> i & 1) + (bits >> i + 1 & 1) - 2 * (bits >> i + 2 & 1)
        for i in range(0, 8, 2)
    ]


def signed(n):
    n &= MASK
    return n - 0x10000 if n & 0x8000 else n


def multiply(a, b):
    ds = digits(b)
    rows = [((d * a) << (2 * i)) & MASK for i, d in enumerate(ds)]
    kept = sum(r >> CUT << CUT for r in rows)
    return {
        "digits": ds,
        "rows": rows,
        "approx": signed(kept | FIXED),
        "exact": a * b,
    }


if __name__ == "__main__":
    span = range(-128, 128)
    worst = 0
    for a in span:
        for b in span:
            r = multiply(a, b)
            assert sum(d * 4**i for i, d in enumerate(r["digits"])) == b
            assert signed(sum(r["rows"])) == signed(r["exact"])
            worst = max(worst, abs(r["approx"] - r["exact"]))
    print("65,536 input pairs checked, worst error", worst)
