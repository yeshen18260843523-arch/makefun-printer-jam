"""A printer explains, with misplaced pride, why page three stayed."""

import os

ENCORE_CONFESSION = (
    "Page three got such applause I felt flattered, so I jammed it "
    "for an encore — you're welcome, I am basically a headline act now."
)


class PaperTrayDiva:
    """The machine itself, narrating from inside the paper path."""

    def __init__(self, confession: str) -> None:
        self.confession = confession
        self.tray_is_open = False

    def speak(self) -> str:
        return self.confession

    def deposit_page(self, folder: str) -> None:
        if os.path.isdir(folder) and os.access(folder, os.W_OK):
            target = os.path.join(folder, "entry.txt")
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(self.confession + "\n")


if __name__ == "__main__":
    assert "\n" not in ENCORE_CONFESSION and len(ENCORE_CONFESSION) <= 160
    diva = PaperTrayDiva(ENCORE_CONFESSION)
    diva.deposit_page(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    print(diva.speak())
