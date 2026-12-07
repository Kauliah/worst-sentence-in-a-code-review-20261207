#!/usr/bin/env python3
"""The Worst Sentence in a Code Review.

Writes the single worst sentence someone could hear in a code review
to /output/entry.txt: one line, said as the line itself, with no setup
or explanation.
"""

import os

# First draft of the entry line. A reviewer has just opened a pull
# request, found the bug is "gone", and worked out how it got gone.
#
# Revision: the first draft named the bug and the test but no concrete
# review artifact. Adding the pull request gives the line a second
# specific anchor (test + PR) and a second sting: the author did not
# just delete the test, they declared the work done. Still one
# sentence, still said in one breath, still the reviewer's voice.
ENTRY = "I see you fixed the bug by deleting the test that caught it, then marked the PR ready for review."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
