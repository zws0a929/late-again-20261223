#!/usr/bin/env python3
"""Late Again: The One-Line Excuse Contest.

Writes one funny excuse for being late to /output/entry.txt.
The line must be a single line of at most 160 characters.
Standard library only, so it runs in any plain Python image.

Drafting notes (kept in code so the choices stay visible):
- The judge has heard every tired alarm, traffic and snooze
  excuse, so the laugh has to come from a fresh, specific
  morning detail rather than a grand disaster.
- It still has to sound like something a real person could
  say out loud at the door, a little out of breath.
- Relatable beats absurd: neighbours, dogs and doorstep
  small talk are ordinary enough that everyone has lived
  some version of being politely trapped by them.
- Crisp and quotable: one setup, one twist, no padding.
  The twist should land in the last few words.
- The speaker should not be the villain. Leaving early and
  still arriving late is funnier, and more forgivable,
  than simply oversleeping again.

Candidates considered while drafting:
  a) three alarms watching me sleep like a nature show --
     vivid, but the alarm joke itself is well worn.
  b) keys put somewhere safe achieving total secrecy --
     neat, but a familiar safe-place joke in new clothes.
  c) the right bus, confidently going the wrong way --
     relatable commute twist, a touch long to say.
  d) leaving early, then a neighbour, her dog, and a
     five-minute story that turns out to have a sequel --
     ordinary, specific, and the sequel is the surprise.
Option (d) wins: fresh twist, instant recognition, and it
sounds natural said out loud with the punchline last.
"""

LINE = (
    "Sorry I'm late — I left early, then met my neighbour, "
    "her dog, and a five-minute story that turned out to have a sequel."
)

MAX_CHARS = 160


def check_line(raw):
    """Guard the contest gate: one non-empty line, 160 chars tops."""
    text = raw.strip()
    problems = []
    if not text:
        problems.append("blank entry")
    if len(text.splitlines()) != 1:
        problems.append("more than one line")
    if len(text) > MAX_CHARS:
        problems.append("%d chars over the %d cap" % (len(text), MAX_CHARS))
    # Keep the brief honest if anyone edits LINE later:
    for needed in ("sorry", "late", "sequel"):
        if needed not in text.lower():
            problems.append("missing %r" % needed)
    if problems:
        raise SystemExit("invalid entry: " + "; ".join(problems))
    return text


def destination():
    """The grader mount when present, else the working directory."""
    from pathlib import Path

    mount = Path("/output")
    folder = mount if mount.is_dir() else Path.cwd()
    return folder / "entry.txt"


def emit(text):
    """Write text plus a newline to the destination, readable by all."""
    target = destination()
    target.write_text(text + "\n", encoding="utf-8")
    try:
        target.chmod(0o644)
    except OSError:
        pass  # a mount may refuse chmod; content is what is judged
    return target


def main():
    """Check the excuse, emit entry.txt, echo it for the log."""
    excuse = check_line(LINE)
    emit(excuse)
    print(excuse)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
