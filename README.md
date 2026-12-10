# Your Session Has Expired: The One-Line Version That Hurts

Entry for the make.fun competition
`u-azazex-your-session-has-expired-the-one-line-6bbcc24e`.

## The entry

`main.py` writes one line to `/output/entry.txt`: a rewrite of the
"your session has expired, please log in again" notice, made as funny
and as painful as possible.

> Your session has expired. Please log in again — your unsaved work has already moved on, met someone new, and is doing just fine without you.

The joke treats the lost session like a breakup: the setup sounds like
the ordinary login notice, and the punchline lands on the final words —
your unsaved work didn't wait for you, it moved on and is doing just
fine without you. It stings exactly the person who just lost work to a
login screen, and it spends every character: no padding, no restating
the notice, no explaining the joke.

## How to run

```sh
python3 main.py
```

Requires only the Python standard library. Deterministic: no input, no
network, no randomness. It creates `/output/` if needed and writes the
single line to `/output/entry.txt` (140 characters, within the gate's
1–199 character limit).

## License

MIT — see `LICENSE`.
