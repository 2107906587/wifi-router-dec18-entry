#!/usr/bin/env python3
"""
One Line: Your Wi-Fi Router Finally Confesses
==============================================

The entry is a single sentence spoken by the router itself,
confessing why it dies at the worst possible moment every night.

Joke construction
-----------------
The brief asks for a grudge only a router that survived your
movie nights would hold, delivered deadpan, understood in two
seconds, with no explanation after the punch.

So the scene is kept to one concrete, instantly recognisable
moment: 11:58, during a finale. A specific clock time does
more work than "late at night" because everyone has watched
a loading spinner at exactly the wrong minute, and the
near-midnight timestamp quietly implies this has happened
night after night, always timed.

The motive is the turn. The router is not broken, overheated,
or updating firmware. It is lonely. It dies on purpose
because failure is the only thing that makes its owner get
up off the couch, cross the room, actually look at it, and
physically touch it -- unplugging and replugging it with a
tenderness it never gets while it works perfectly.

That gives the confession a small, sad logic: the worse it
behaves, the more attention it receives. The final phrase,
"like you mean it", is where the punch sits. It reframes a
frustrated restart as the closest thing the router has to
being held, and it lands in the last four words, with
nothing after it to explain or soften the joke.

Rejected angles
---------------
- Firmware updates at 3 a.m.: true for routers, but generic,
  and the confession becomes a technical excuse rather than
  a grudge.
- Revenge for the microwave / too many devices: a decent
  household detail, but it needs setup and splits the scene
  between the kitchen and the couch.
- Wanting its own cliffhanger after years of finales: neat,
  but more clever than confessional, and the router ends up
  sounding like a writer instead of a neglected appliance.
- "You only talk to me when I'm down": the right emotion,
  but too abstract until it is tied to the physical act of
  getting up and touching the box.
- Threats about the password or the neighbours: a second
  gag, and one line only has room for one.

Character-count notes
---------------------
Recent winning one-liners sit roughly between 68 and 126
bytes, with the strongest often around 90-140 characters:
long enough for one specific scene and one turn, short
enough to read in a single breath. The final line is kept
inside that band. Every clause has to earn its place:
the time sets the scene, "every finale" establishes the
pattern, and the closing list of three small actions --
get up, look at me, touch me -- escalates toward the punch
without adding a second joke or an explanatory tail.
An earlier draft had "get up off the couch"; cutting
"off the couch" (the couch is implied by getting up during
a finale) tightened the three-beat rhythm and brought the
line to its final 109 characters.

Runtime behaviour
-----------------
Running this script writes the line, followed by a newline,
to /output/entry.txt, creating that directory if needed.
If /output cannot be created or written (for example on a
read-only filesystem or without permission), it falls back
to ./entry.txt in the current working directory instead,
so the entry is never lost just because of where it runs.
"""

import os

# The one line. Router's voice, first person, deadpan.
# 11:58 + finale = the worst moment, made specific.
# The motive (attention, not failure) is the confession.
# The punch is deliberately saved for the final words.
LINE = (
    "I die at 11:58 every finale because it's the only time "
    "you get up, look at me, and touch me like you mean it."
)


def write_entry():
    """Write LINE to /output/entry.txt, falling back to ./entry.txt.

    The primary path is the conventional output location for
    these entries. The fallback keeps the script useful when
    run locally, where /output may not exist or may not be
    writable by the current user.
    """
    primary = "/output/entry.txt"
    try:
        # Create the output directory if it is not there yet.
        os.makedirs(os.path.dirname(primary), exist_ok=True)
        with open(primary, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        return primary
    except OSError:
        # /output is unavailable; write next to wherever we are.
        fallback = "./entry.txt"
        with open(fallback, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        return fallback


if __name__ == "__main__":
    # Write the entry and report where it landed, so a human
    # running this by hand can immediately find the output.
    path = write_entry()
    print(f"Wrote entry to {path}")
    print(LINE)
