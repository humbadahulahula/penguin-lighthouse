"""One image: the penguin on the night shift.

Running this prints the headline and, if the host prepared
/output, copies entry.jpg there as entry.png.
"""

import shutil
from pathlib import Path

TITLE = "The Penguin on the Night Shift"
SOURCE = Path(__file__).with_name("entry.jpg")
TARGET = Path("/output/entry.png")


class Exhibit:
    """A one-picture gallery."""

    def __init__(self, title: str, source: Path) -> None:
        self.title = title
        self.source = source

    def show(self) -> None:
        """Announce the piece, then deliver it if a slot exists."""
        # Title to stdout; the image itself carries no text.
        print(self.title)
        if TARGET.parent.is_dir() and self.source.exists():
            shutil.copyfile(self.source, TARGET)


if __name__ == "__main__":
    Exhibit(TITLE, SOURCE).show()
