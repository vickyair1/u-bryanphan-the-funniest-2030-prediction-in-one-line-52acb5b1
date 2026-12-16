"""Emit the 2030 one-liner the judges read.

The whole entry is a single sentence: airport face scans get
instant by 2030, yet the traveller still turns up hours early
purely to do the worrying face to face. The program just has to
land that sentence, unchanged, in /output/entry.txt.
"""

from pathlib import Path

PREDICTION = (
    "In 2030, the airport will scan my face in two seconds and "
    "wave me through, and I will still arrive three hours early "
    "just to worry in person."
)
MAX_CHARS = 160
DESTINATION = Path("/output/entry.txt")


def guard(sentence):
    """Refuse to ship anything the sealed gate would reject.

    The gate wants UTF-8 text of 1 to 160 characters that is not
    only whitespace. On top of that, a one-liner must stay on one
    line, so any line break or stray control character is treated
    as a defect worth stopping for rather than writing out.
    """
    if not sentence.strip():
        raise SystemExit("prediction is blank")
    if len(sentence) > MAX_CHARS:
        raise SystemExit(
            "prediction runs %d chars, cap is %d" % (len(sentence), MAX_CHARS)
        )
    for char in sentence:
        if char in "\r\n" or ord(char) < 0x20 or ord(char) == 0x7F:
            raise SystemExit("prediction carries a control character %r" % char)
    # The tie-break counts bytes, so keep the encoded form inside
    # the same budget the character count promises; a sentence of
    # multi-byte characters could otherwise look shorter than the
    # file the judges actually receive.
    encoded = sentence.encode("utf-8")
    if len(encoded) > MAX_CHARS:
        raise SystemExit(
            "prediction encodes to %d bytes, cap is %d"
            % (len(encoded), MAX_CHARS)
        )


def main():
    guard(PREDICTION)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(PREDICTION, encoding="utf-8")


if __name__ == "__main__":
    main()
