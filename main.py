"""make.fun entry: "The Funniest Three-Word Production Outage Alert".

The alert itself is exactly three words -- "Homepage Shows
Yesterday" -- flat, plausible, and quietly alarming. The laugh is
not a term pun but a scene with a person, a time, and a cost: the
mayor cuts the ribbon at eleven while the stale homepage still
shows last year's flood warning, and his aide hisses, "Don't look
up." The concrete consequence (a public ceremony under a wrong
emergency banner) does the work that a developer in-joke cannot:
anyone can picture who is waiting, when it happens, and what goes
wrong if somebody looks up.
"""

import os

ENTRY = (
    'Homepage Shows Yesterday (the mayor cuts the ribbon at eleven; '
    'his aide hisses, "Don\'t look up, it\'s last year\'s flood warning")'
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 characters, got {len(ENTRY)}"
    alert = ENTRY.split(" (", 1)[0]
    assert len(alert.split()) == 3, f"alert must be exactly three words, got {alert!r}"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
