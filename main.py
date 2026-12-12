"""One wallet, one day after payday, one honest line.

The line below is the whole entry: yesterday the wallet felt rich,
today rent, the electricity token, a cousin's wedding envelope and
one "small" delivery order have explained where it all went.
Writing it out is deliberately boring so the joke does all the work.
"""

from os import environ, makedirs
from os.path import join

LINE = (
    "Yesterday I was rich; today rent, a Rp100rb electricity token, "
    "my cousin's wedding envelope and one 'small' fried-chicken "
    "delivery later, I am a leather envelope with receipts."
)
MAX_CHARS = 200


def emit_line():
    # Guard the gate locally: a line over the cap scores nothing at all.
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} chars, cap is {MAX_CHARS}")
    target_dir = environ.get("OUTPUT_DIR", "/output")
    makedirs(target_dir, exist_ok=True)
    with open(join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    emit_line()
