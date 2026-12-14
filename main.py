"""The alarm clock presents its defence, digit by digit."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Defence:
    claim: str
    evidence: str

    def render(self) -> str:
        # The defence rests; the snooze button did the rest.
        return f"{self.claim}. {self.evidence}"


ENTRY = Defence(
    claim="I did wake you",
    evidence="You looked me in the digits, said 'five more minutes,' and chose the consequences.",
)


def main() -> None:
    import pathlib

    folder = pathlib.Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(ENTRY.render(), encoding="utf-8")


if __name__ == "__main__":
    main()
