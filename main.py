"""A midnight toast recipe, packaged as a small self-checking entry.

Why this shape: the recipe itself is kept as an ordered list of
cooking steps, because a recipe is a procedure, not a paragraph —
each step is one action in the kitchen, and the finished line is
just those steps spoken in order. The assembly, the checks, and
the writing to disk live in separate methods on one small class,
so a malformed entry can never reach the file: compose first,
prove the result is a single well-formed line second, and only
then touch the output directory. The destination comes from the
environment so the same code can be exercised against a throwaway
folder during development and against the harness mount in
production without editing anything.
"""

from pathlib import Path

STEPS = [
    "Toast one thick slice of white bread until golden,",
    "spread it hot with a tablespoon of salted butter so it melts into every pore,",
    "drizzle over a teaspoon of honey,",
    "dust with a pinch of cinnamon,",
    "then slide it back under the grill for 30 seconds until the honey bubbles into dark toffee at the edges — finish with a pinch of flaky sea salt and eat it standing in the kitchen, still crackling.",
]


class ToastPublisher:
    """Composes the recipe line, verifies it, and publishes it."""

    def __init__(self, destination: str) -> None:
        self.destination = Path(destination)

    def compose(self) -> str:
        """Speak the steps in order, separated by single spaces."""
        return " ".join(STEPS)

    def verify(self, line: str) -> None:
        """Reject anything that is not one complete recipe line."""
        if not 1 <= len(line) <= 600:
            raise ValueError("entry must be between 1 and 600 characters")
        if "\n" in line or "\r" in line:
            raise ValueError("entry must be a single line")
        if not line.endswith("."):
            raise ValueError("entry must end with a full stop")
        if "—" not in line:
            raise ValueError("entry is missing its em dash")
        if len(line.split()) < 50:
            raise ValueError("entry looks truncated")

    def publish(self, line: str) -> Path:
        """Write the line to entry.txt and echo it to stdout."""
        self.destination.mkdir(parents=True, exist_ok=True)
        target = self.destination / "entry.txt"
        target.write_text(line + "\n", encoding="utf-8")
        print(line)
        return target

    def run(self) -> Path:
        line = self.compose()
        self.verify(line)
        return self.publish(line)


def run() -> Path:
    import os

    return ToastPublisher(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")).run()


if __name__ == "__main__":
    run()
