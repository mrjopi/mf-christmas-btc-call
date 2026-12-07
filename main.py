import os
import sys

ENTRY = (
    "Bitcoin bounced to $47,267 on 7 Dec, up 6.5% in a day, after printing "
    "$40,953 over the weekend \u2014 its lowest since January 2024. The bounce is "
    "relief, not a turn: November saw record $6.2B of US spot ETF outflows, "
    "the Fed is ~97% priced to hike again on 9 Dec, and the AI-encryption "
    "scare that broke $54,000\u2013$59,000 support has not gone away. Thin "
    "Christmas liquidity cuts both ways, but with outflows only just easing "
    "(+$84M into non-IBIT funds on 1 Dec), sellers still set the tone. "
    "Call: $44,000 on Christmas Day, range $40,000\u2013$50,000, confidence "
    "55%. Wrong if BTC closes a day above $50,000 (flows turn positive and "
    "the Fed surprises dovish) or below $40,953 (the weekend low breaks, "
    "$35,000 next)."
)


def main():
    # Self-check gate: the gate rejects entries outside 1-800 chars, so a
    # broken entry never reaches the judge.
    text = ENTRY.strip()
    if not 1 <= len(text) <= 800:
        print("entry length %d outside 1-800" % len(text), file=sys.stderr)
        return 1
    if "$" not in text or not any(c.isdigit() for c in text):
        print("entry has no price", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # thinking_revised: verify what was written is exactly the locked entry,
    # inside the 1-800 char gate, before reporting success.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match locked ENTRY"
    assert 1 <= len(written) <= 800, "written entry outside 1-800 chars"
    return 0


if __name__ == "__main__":
    sys.exit(main())
