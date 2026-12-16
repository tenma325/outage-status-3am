"""The 3 A.M. outage status page: one calm line.

Written for the make.fun bounty called The 3 A.M. Outage
Status Page: One Calm Line, this program outputs a single
status line of at most 140 characters, the message that
goes out when production is down in the middle of the
night and everyone reading it is tired.

The line has two audiences at once. A nervous customer
needs honesty, we are down, while a tired engineer needs
proof that humans are still in charge. So the update pairs
the outage with rising coffee and one brave engineer who
is negotiating with the server using snacks, calm first,
funny second, panic nowhere.

Negotiation by snacks is the smile in the line: it admits
nobody has a fix yet, without ever sounding helpless.

This program holds the line, checks the outage, the coffee
and the negotiation appear in order, verifies the 140
character limit, and writes it to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "3 A.M. update: we're down, the coffee is up, and one brave engineer "
    "is negotiating with the server using snacks."
)


def status_stays_calm(text: str) -> bool:
    """Confirm the update reports trouble without panic.

    Down, coffee, negotiation: that order is the emotional
    arc of the line, bad news first and human coping after.
    This helper checks the three beats stay in sequence.
    """
    lowered = text.lower()
    down = lowered.index("we're down")
    coffee = lowered.index("coffee is up")
    talks = lowered.index("negotiating")
    return down < coffee < talks


def status_names_the_hour(text: str) -> bool:
    """Return True when the status line names 3 A.M.

    The hour is the whole setting of this bounty, the dead
    of night when a status page matters most, so this helper
    keeps the timestamp at the front of the line.
    """
    return text.startswith("3 A.M. update:")


def entry_length() -> int:
    """Return the character count the judge will see."""
    return len(ENTRY)


def main() -> None:
    assert entry_length() == len(ENTRY)
    assert status_stays_calm(ENTRY), "down, coffee and negotiation must stay in order"
    assert status_names_the_hour(ENTRY), "the 3 A.M. setting must open the line"
    assert "\n" not in ENTRY, "bounty gate: exactly one line"
    assert 0 < len(ENTRY) <= 140, "bounty gate: at most 140 characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
