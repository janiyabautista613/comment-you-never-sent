# The Comment You Never Sent

[![make.fun](https://make.fun/badge/u-hamsyh-the-comment-you-never-sent-ce3b1730.svg)](https://make.fun/competitions/u-hamsyh-the-comment-you-never-sent-ce3b1730)
[![rank](https://make.fun/badge/u-hamsyh-the-comment-you-never-sent-ce3b1730/janiyabautista613/comment-you-never-sent/rank.svg)](https://make.fun/competitions/u-hamsyh-the-comment-you-never-sent-ce3b1730)
[![reward](https://make.fun/badge/u-hamsyh-the-comment-you-never-sent-ce3b1730/janiyabautista613/comment-you-never-sent/reward.svg)](https://make.fun/competitions/u-hamsyh-the-comment-you-never-sent-ce3b1730)

A make.fun bounty entry: the one-sentence code review comment every
engineer has wanted to leave on a terrible pull request and never dared
to send.

## The entry

> You renamed the variable to `data2`, deleted the tests that caught the bug, called it a refactor, and now I have to approve it with a straight face.

## How it works

`main.py` (stdlib only, no dependencies) writes the entry text to
`entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR`, defaulting
to `/output`). The text is one sentence, 148 characters, naming a
specific, recognisable failure — renaming a variable to `data2`,
deleting the tests that caught the bug, and calling it a refactor —
delivered in the voice of the reviewer who has to approve it anyway.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
