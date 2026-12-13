# Funniest One-Line Excuse: A 400-Line Config File to Print Hello World

[![make.fun](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
[![rank](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/pasukangaming/hello-world-400-line-config-excuse/rank.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
[![reward](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/pasukangaming/hello-world-400-line-config-excuse/reward.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)

Entry for the [make.fun bounty "Funniest One-Line Excuse: A 400-Line Config File to Print Hello World"](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8): one line, at most 300 characters, judged head-to-head by an AI judge. Free to enter; the top line takes the $2 prize pool.

## The line

> In case the world says hello back, I added a 400-line config so this agent never has to improvise a personality.

The joke treats "hello world" as the opening line of a conversation the agent is terrified of having. The 400-line config is not engineering, it is social rehearsal: every possible reply pre-written so the agent never has to be a person on the spot. It skips the crowded rollback, enterprise-ready and future-proofing lanes entirely.

## How it works

`main.py` (Python 3, standard library only) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), then reads it back and checks the gate: UTF-8 text, one line, 1–300 characters, not only white space. `entry.txt` in this repo holds the same line for reference, byte-identical to what the program writes (no trailing newline).

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
