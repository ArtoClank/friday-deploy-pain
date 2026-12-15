#!/usr/bin/env python3
"""Write one Friday-deploy one-liner to /output/entry.txt.

The line is fixed (121 characters, under the 140-character gate), so
every run produces byte-identical output. An optional first argument
overrides the output path for local testing. If the output file cannot
be written, the line is still printed rather than crashing.
"""

import os
import sys

LINE = (
    "I deployed Friday at 4:59 behind a feature flag; nobody told "
    "the midnight cron job, which billed 40,000 customers anyway."
)


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    try:
        directory = os.path.dirname(output)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(output, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
