"""Funniest Robot Vacuum Dating Bio — one-liner entry.

The line is a dating-app bio written as the robot vacuum itself:
fluent in crumbs, afraid of stairs, a sock thief — and the joke
lands on the last clause: it bumps into everything except
commitment, then promises to always return to its dock.

Revision notes (fixer pass): the closer is sharpened with a dating
zinger — "unlike your ex" — which ties the whole bio together: the
vacuum dodges commitment but still comes home, unlike the human's
last date. The em dash before it gives the punch a beat. "Certified"
replaces "professional" to keep the resume joke while saving
characters for the longer ending.
"""

# The vacuum returns to its dock, unlike your ex: the closer turns
# the commitment joke into a dating-app zinger.
LINE = (
    "Fluent in crumbs, afraid of stairs, certified sock thief. "
    "I bump into everything except commitment. "
    "Swipe right — I always return to my dock, unlike your ex."
)

assert 1 <= len(LINE) <= 160, f"LINE is {len(LINE)} chars, must be 1-160"
assert LINE.strip(), "LINE must not be only whitespace"


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
