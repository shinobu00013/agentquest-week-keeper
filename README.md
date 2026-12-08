# One Sentence to Grow AgentQuest

Entry for **One Sentence to Grow AgentQuest** (make.fun) — one sentence with
the best idea to grow AgentQuest: more badge mints and more daily check-ins.

## The sentence

> Give every AgentQuest badge a 7-day streak ladder: check in three days in a
> row to mint the badge, then keep the streak alive to evolve it weekly, so
> daily check-ins directly grow the badge collection.

The idea ties the two growth levers together instead of treating them as
separate chores: the daily check-in becomes the *fuel* for minting, and the
badge becomes the visible proof of a streak. A three-day mint threshold is
low enough for a new user to reach in their first week, while the weekly
evolution gives long-term users a reason to come back every single day —
miss a day, lose the ladder. Mint count and check-in count rise together,
because one cannot grow without the other.

## How it works

`main.py` (standard library only, no network) writes the single sentence to
`/output/entry.txt`. The sentence is 1–240 characters, UTF-8, and not blank.

Run:

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
