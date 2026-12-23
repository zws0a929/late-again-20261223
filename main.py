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


def validate(line):
    """Return the cleaned line, or raise ValueError if it breaks rules."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, cap is %d" % (len(cleaned), MAX_CHARS)
        )
    # The brief, checked in code so a future edit cannot drift:
    lowered = cleaned.lower()
    if "late" not in lowered:
        raise ValueError("the excuse must admit to being late")
    if "sorry" not in lowered:
        raise ValueError("the excuse should open with an apology")
    if "sequel" not in lowered:
        raise ValueError("the punchline must stay in the line")
    return cleaned


def output_path():
    """Pick /output/entry.txt when that mount exists, else ./entry.txt."""
    import os

    if os.path.isdir("/output"):
        return os.path.join("/output", "entry.txt")
    return os.path.join(os.getcwd(), "entry.txt")


def write_entry(line, path):
    """Write the line plus one trailing newline, mode 0644."""
    import os

    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        # Some mounts ignore chmod; the file content still counts.
        pass
    return path


def main():
    """Validate the line, write entry.txt, and print the line."""
    line = validate(LINE)
    path = output_path()
    write_entry(line, path)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
