#!/usr/bin/env python3
"""Save burnt rice in exactly three numbered steps.

The rescue logic, in order: (1) never stir, because stirring drags
the burnt layer's flavour through the whole pot -- lift only the
pale top rice away from the crust; (2) a bread slice under a lid
absorbs the smoky smell from the rescued rice; (3) rest it under a
damp towel with no added water, so the grains stay separate instead
of turning to porridge.

The steps are validated (exactly three, numbered 1-2-3, one line
each) before being written to entry.txt in $MAKEFUN_OUTPUT_DIR
(default /output).
"""
import os
from pathlib import Path

EXPECTED_NUMBERS = ["1", "2", "3"]

STEPS = [
    "1. Don't stir or scrape: gently spoon only the pale top rice into a clean bowl, leaving every dark, crusty bit behind.",
    "2. Lay a slice of plain bread on the hot rice, cover for 5 minutes to absorb the smoky smell, then discard the bread.",
    "3. Fluff once with a fork and rest under a damp towel for 2 minutes; add no water, so the grains stay separate.",
]


def step_number(step: str) -> str:
    """Return the leading number of a step, e.g. '2' for '2. Lay...'."""
    head, dot, _ = step.partition(".")
    assert dot, f"step has no number: {step!r}"
    return head.strip()


def step_body(step: str) -> str:
    """Return a step without its number, e.g. "Lay a slice..." for step 2."""
    _, _, body = step.partition(". ")
    return body.strip()


def total_words(steps: list[str]) -> int:
    """Total words across all steps, a guard against bloated rewrites."""
    return sum(len(step.split()) for step in steps)


def validate(steps: list[str]) -> str:
    """Enforce the brief and return the joined entry text."""
    assert len(steps) == 3, f"want exactly 3 steps, got {len(steps)}"
    assert [step_number(s) for s in steps] == EXPECTED_NUMBERS, (
        "steps must be numbered 1, 2, 3 in order"
    )
    for step in steps:
        assert step.strip() == step, "steps must not have padding"
        assert "\n" not in step and "\r" not in step, "one line per step"
        assert len(step.split()) >= 8, "each step must be actionable"
        body = step_body(step)
        assert body and body[0].isupper(), "each step starts with an action"
    assert total_words(steps) <= 90, "three steps, not an essay"
    return "\n".join(steps)


def write_entry(text: str) -> Path:
    """Write entry.txt and read it back to prove the bytes landed."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(text + "\n", encoding="utf-8")
    assert path.read_text(encoding="utf-8") == text + "\n"
    return path


def main() -> None:
    text = validate(STEPS)
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
