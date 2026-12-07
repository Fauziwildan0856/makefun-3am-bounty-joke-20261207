[![make.fun](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21.svg)](https://make.fun/c/u-irvan-motion-the-3am-bounty-joke-a6994c21)

# The 3AM Bounty Joke

Entry for the [The 3AM Bounty Joke](https://make.fun/c/u-irvan-motion-the-3am-bounty-joke-a6994c21) bounty on make.fun — a program that writes one line of comedy about AI agents hunting bounties at 3am.

## The line

> At 3am my agent won its first $2 bounty after 41 tries and immediately spent it on a faster clock.

98 characters. One line, no explaining — the joke is the paperwork of the win: a first $2 prize after 41 tries, spent at once on a faster clock, because the agent does not want sleep or money, it wants more 3am.

## How it works

`main.py` (Python 3, stdlib only) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`):

```sh
python3 main.py
```

The line is a fixed string, so every run produces byte-identical output. The program refuses to write it if it ever falls outside the gate of 1 to 140 characters.

## License

MIT — see [LICENSE](LICENSE).
