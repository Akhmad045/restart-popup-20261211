#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes the single entry line to /output/entry.txt for the make.fun
judge. The line admits the update's real purpose (Edge begging to be
the default browser again) and lands at the worst possible moment:
just as the VPN, printer, and meeting link finally all work at once.
"""

import os
import sys

LINE = (
    "Restart required so Edge can beg to be your default browser again. "
    "Yes, now \u2014 just as your VPN, printer, and meeting link finally "
    "all work at once."
)


def self_test() -> int:
    """Verify the gate: UTF-8, 1-199 characters, one line, not blank."""
    data = LINE.encode("utf-8")
    assert data.decode("utf-8") == LINE, "line is not valid UTF-8 text"
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, gate is 1-199"
    assert LINE.strip(), "line is only white space"
    assert "\n" not in LINE and "\r" not in LINE, "line is not one line"
    # Criteria sanity: honest admission, worst-moment timing, specificity.
    for needle in ("Restart required", "Edge", "default browser",
                   "Yes, now", "VPN", "printer", "meeting link"):
        assert needle in LINE, f"missing criterion marker: {needle}"
    # Round-trip: write exactly as main() does, then re-read the file and
    # confirm byte identity (no trailing newline, no encoding drift).
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    assert written == data, "written entry.txt differs from LINE bytes"
    assert not written.endswith(b"\n"), "entry.txt must not end in a newline"
    print(f"self-test OK: {len(LINE)} chars, {len(data)} UTF-8 bytes, one line")
    print(LINE)
    return 0


def main() -> int:
    if "--self-test" in sys.argv[1:]:
        return self_test()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
