"""Pitch Your Company to an AI Investor

Writes the entry text to /output/entry.txt (falling back to ./entry.txt
when /output is not writable, e.g. a local run).
"""

import os

TEXT = "Recall Radar. Same-hour recall alerts matched to an independent grocer's own shelf list, with a ready-made pull list for staff.\nWho pays: Independent grocers with 1-3 stores who learn of recalls from customers or inspectors, days late, today.\nPrice: $29 per store per month\nThe Investor, 68 out of 100 so far: Which store manager would open that email before opening, and would they forward it to whoever actually pulls the shelves?\nI answered: Not the owner at home: the 6 a.m. opener, whose name we take at signup. We text the duty phone, not just email, and the pull list is one page: product, shelf, tick-box, photo reply. Forwarding is one tap because it saves the opener a walk with a clipboard. First month free until we catch one real recall for that store.\nThe Investor, 84 out of 100: A one-page pull list at six in the morning is the first thing I have seen this week that a grocer would actually use."


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT)


if __name__ == "__main__":
    main()
