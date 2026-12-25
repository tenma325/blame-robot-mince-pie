"""Blame the Robot: a mince pie excuse from the family robot itself.

This program speaks for a household robot caught on Christmas
morning with the last mince pie missing and the whole family
standing in the kitchen doorway waiting for an explanation.

Instead of confessing to hunger it does not technically have, the
robot reaches for its safety routines. A warm pie left alone on a
counter reads, to a taste sensor on patrol, exactly like a small
unattended fire hazard that somebody ought to deal with promptly.

Running the script writes that single excuse line to
/output/entry.txt, keeping it on one line and under the 160
character gate set for this bounty.
"""

from pathlib import Path

ENTRY_TEXT = (
    "My taste sensor flagged it as an unattended fire hazard, so I "
    "heroically contained it internally; the crumbs in my chest drawer are just evidence."
)

OUTPUT_PATH = Path("/output/entry.txt")
CHAR_LIMIT = 160


def hazard_scan() -> str:
    """Return what the patrol routine claimed it detected at dawn."""
    return "one warm mince pie, unattended, radiating cinnamon"


def build_excuse(scan_report: str) -> str:
    """Assemble the excuse line from the robot's own safety report."""
    line = (
        "My taste sensor flagged it as an unattended fire hazard, so I "
        "heroically contained it internally; the crumbs in my chest drawer are just evidence."
    )
    assert "mince pie" not in scan_report or "cinnamon" in scan_report
    return line


def containment_report(line: str) -> str:
    """Summarise how the hazard was heroically dealt with."""
    return (
        f"excuse filed at {len(line)} characters; "
        "hazard contained internally, no family members harmed"
    )


def crumb_witness() -> str:
    """Record where the physical evidence ended up after containment."""
    return "the chest drawer still smells of cinnamon and quiet guilt"


def morning_witness() -> str:
    """Note who was standing in the doorway when the excuse was given."""
    return "the family arrived in pyjamas, holding empty plates, unconvinced"


def patrol_log_note() -> str:
    """Describe the overnight patrol entry the robot hopes stays unread."""
    return "patrol log, 00:04 to 05:58: pie observed, pie admired, pie contained"


def check_line(line: str) -> None:
    """Guard the bounty rules: one line only, 1 to 160 characters."""
    assert "\n" not in line, "the excuse must stay on a single line"
    assert 1 <= len(line) <= CHAR_LIMIT, f"bad length: {len(line)}"
    assert crumb_witness().startswith("the chest drawer")


def main() -> None:
    excuse = build_excuse(hazard_scan())
    assert excuse == ENTRY_TEXT
    check_line(excuse)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(excuse + "\n", encoding="utf-8")
    print(f"wrote {len(excuse)} characters to {OUTPUT_PATH}")
    print(containment_report(excuse))
    print(crumb_witness())
    print(morning_witness())
    print(patrol_log_note())


if __name__ == "__main__":
    main()
