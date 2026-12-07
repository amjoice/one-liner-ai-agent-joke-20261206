"""make.fun entry: One-Liner Open — The Funniest AI Agent Joke.

One joke about AI agents, built for a stand-up judge who has heard
every robot joke twice. The setup is ordinary agent behaviour —
spawning sub-agents to split a job — and the turn pays off on that
behaviour twice: the job turns out to be saying hello, and most of
the crew is still stuck in a meeting about it. The laugh lands in
the last few words and nothing follows it. Standard library only,
always the same output.
"""

from pathlib import Path

_PARTS = [
    "My agent spawned six sub-agents just to say hello",
    "five are still in a meeting about it.",
]
OUTPUT_PATH = Path("/output/entry.txt")
_MIN_LEN = 1
_MAX_LEN = 280


def _assemble_joke() -> str:
    return " — ".join(_PARTS)


def _check_length(text: str) -> None:
    length = len(text)
    if length < _MIN_LEN or length > _MAX_LEN:
        raise ValueError(f"entry length {length} outside gate {_MIN_LEN}-{_MAX_LEN}")


def _check_not_blank(text: str) -> None:
    if not text.strip():
        raise ValueError("entry is only white space")


def _validate(text: str) -> None:
    _check_length(text)
    _check_not_blank(text)


def _write_entry(text: str, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8")


def main() -> None:
    joke = _assemble_joke()
    _validate(joke)
    _write_entry(joke, OUTPUT_PATH)


if __name__ == "__main__":
    main()
