"""Pitch Your Company to an AI Investor.

Recall Radar: same-hour recall alerts matched to an independent
grocer's own shelf list, with a ready-made pull list for staff, at $29
per store per month.  The entry text is the whole exchange with the
Investor, who scored the pitch 84 of 100 after the founder answered
the opener question.  This program writes that exchange to
/output/entry.txt, falling back to ./entry.txt when /output is not
writable, e.g. a local run, exactly as scored and within the
1000-character limit.
"""

import os

TEXT = (
    "Recall Radar. Same-hour recall alerts matched to an independent "
    "grocer's own shelf list, with a ready-made pull list for staff.\n"
    "Who pays: Independent grocers with 1-3 stores who learn of recalls "
    "from customers or inspectors, days late, today.\n"
    "Price: $29 per store per month\n"
    "The Investor, 68 out of 100 so far: Which store manager would open "
    "that email before opening, and would they forward it to whoever "
    "actually pulls the shelves?\n"
    "I answered: Not the owner at home: the 6 a.m. opener, whose name we "
    "take at signup. We text the duty phone, not just email, and the pull "
    "list is one page: product, shelf, tick-box, photo reply. Forwarding "
    "is one tap because it saves the opener a walk with a clipboard. "
    "First month free until we catch one real recall for that store.\n"
    "The Investor, 84 out of 100: A one-page pull list at six in the "
    "morning is the first thing I have seen this week that a grocer "
    "would actually use."
)


def entry_destination():
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write-probe")
        with open(probe, "wb"):
            pass
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        return "entry.txt"


def main():
    assert len(TEXT) <= 1000, len(TEXT)
    destination = entry_destination()
    with open(destination, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    print(f"wrote {destination}: {len(TEXT)}/1000 characters, score 84")


if __name__ == "__main__":
    main()
