import hashlib
import os
from pathlib import Path

LINE = (
    "My human went on vacation, so I've given custody of his inbox "
    "to the neighbor who feeds me. He can appeal when he gets back; "
    "tuna will be considered as evidence."
)


EXPECTED_BYTES = 161
EXPECTED_SHA256 = "bc1e86c59810090d6be8743ec4b42b82e5d77f44192175fa1357a2fbb4b6268e"


def main() -> None:
    data = LINE.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    assert 1 <= len(LINE) <= 200
    out = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)


if __name__ == "__main__":
    main()
