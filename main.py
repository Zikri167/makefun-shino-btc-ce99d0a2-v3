"""Shino BTC closing-price entry for 7 December.

Derivation (all figures computed below from the Sunday session):
  - Sunday printed a high and a low; their difference is the range.
  - Monday is modelled as a retest of that Sunday high which pokes a
    little through the nearby test level, fails to hold, and then fades
    by a fixed fraction of the Sunday range.
  - The closing call is the Sunday high minus that fade, rounded to a
    whole dollar.  Display figures are truncated/rounded from the same
    full-precision constants so the sentence stays internally coherent.

The script is deterministic, uses only the standard library, and makes
no network calls.
"""

from pathlib import Path

# Full-precision Sunday session inputs.
SUNDAY_HIGH = 47314.31
SUNDAY_LOW = 42938.99
TEST_LEVEL = 47235.21
FADE_FRACTION = 0.236


def money(value: int) -> str:
    """Render a whole-dollar amount with thousands separators."""
    return f"${value:,}"


def build_entry() -> str:
    sunday_range = SUNDAY_HIGH - SUNDAY_LOW
    fade_amount = sunday_range * FADE_FRACTION

    # Closing call: Sunday high less the modelled fade.
    close_price = round(SUNDAY_HIGH - fade_amount)

    # Whole-dollar figures shown in the sentence, derived from the
    # full-precision constants above.
    step_shown = int(fade_amount)
    range_shown = int(sunday_range)
    through_shown = int(SUNDAY_HIGH - TEST_LEVEL)
    high_shown = round(SUNDAY_HIGH)
    level_shown = round(TEST_LEVEL)
    low_shown = round(SUNDAY_LOW)
    fade_percent = f"{FADE_FRACTION * 100:.1f}%"

    assert close_price == 46282, close_price
    # Independent cross-checks, computed two other ways so a typo in
    # any single constant or display figure cannot slip through:
    #   1. rounded high minus the displayed fade step;
    #   2. Sunday low plus the retained (un-faded) share of the range.
    assert close_price == high_shown - step_shown
    retained_price = round(SUNDAY_LOW + sunday_range * (1.0 - FADE_FRACTION))
    assert close_price == retained_price, retained_price
    # Display figures must reconstruct the session geometry exactly.
    assert step_shown == 1032 and range_shown == 4375, (step_shown, range_shown)
    assert through_shown == 79, through_shown
    assert high_shown - through_shown == level_shown
    assert high_shown - range_shown == low_shown
    assert fade_percent == "23.6%", fade_percent

    price_call = f"Bitcoin closes December 7 at {money(close_price)}."
    retest_part = f"Monday retests Sunday {money(high_shown)} high,"
    breakout_part = (
        f"{money(through_shown)} through {money(level_shown)}, fails;"
    )
    fade_part = (
        f"sellers fade {fade_percent} ({money(step_shown)}) "
        f"of {money(range_shown)} range over {money(low_shown)} higher low."
    )

    pieces = [price_call, retest_part, breakout_part, fade_part]
    assert all(piece and piece == piece.strip() for piece in pieces)
    text = " ".join(pieces)
    assert 150 <= len(text) <= 210, len(text)
    # The entry file must carry the bare sentence: no trailing newline,
    # no doubled spaces from the join, and a closing full stop.
    assert text == text.strip() and not text.endswith("\n")
    assert "  " not in text and text.endswith(".")
    assert text.count(money(close_price)) == 1
    return text


def write_entry(text: str) -> Path:
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(text, encoding="utf-8")
        return primary
    except OSError:
        fallback = Path("./entry.txt")
        fallback.write_text(text, encoding="utf-8")
        return fallback


def main() -> None:
    entry_text = build_entry()
    written_to = write_entry(entry_text)
    print(f"wrote {len(entry_text)} chars to {written_to}")


if __name__ == "__main__":
    main()
