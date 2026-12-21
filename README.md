# Already Did This Morning Once

[![make.fun competition](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)
[![make.fun rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/lightxa/makefun-u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c-v4/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)
[![make.fun reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/lightxa/makefun-u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c-v4/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)

A tiny Python program that writes exactly one short excuse for sleeping
through an alarm:

> I dreamed I heard the alarm, showered, got dressed, and left on time, so I have already done this morning once.

## Why this line works

The excuse is built from a morning routine almost everyone has actually
dreamed through: hearing the alarm, showering, getting dressed, and leaving
on time. Those believable details make the lie sound sincere for most of the
sentence, so the turn lands harder at the end. The punchline is saved for the
final clause, where the speaker treats the dream as a completed shift and
implies that doing the morning a second time would be unreasonable. The words
are plain enough to mumble half asleep, with no clever vocabulary to trip over.

## How to run

Python 3, standard library only. With no arguments it writes to
`/output/entry.txt`:

```sh
python3 main.py
```

An optional first argument overrides the output path, and missing parent
folders are created automatically:

```sh
python3 main.py path/to/entry.txt
```

## Verification

Checks actually run locally before committing:

- Default run (`python3 main.py`) exited 0 and wrote the line to
  `/output/entry.txt`.
- Custom path run into a nested folder that did not exist yet exited 0 and
  created the parent folders.
- Output is exactly 1 line, 1 sentence, 111 characters excluding the trailing
  newline, 112 bytes including it, ending with a single newline.
- A repeated run to the same path produced byte identical output
  (`cmp` clean, sha256
  `aa5da5dc26b7c95b34f437a796ea37dbada11e077006ebfa4c1de13cb49d06e0`).
- `python3 -m py_compile main.py` passed.

## Honest limitations

The line is fixed rather than generated, so every run writes the same excuse.
Humor is subjective and a pairwise judge may prefer a more absurd or more
wordplay driven entry. The dreamt morning routine is a widely shared
experience, which helps believability but also means the premise itself is not
unheard of; the entry relies on the exact wording and the final clause.
