# Explain Your Job to Grandma in One Line

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![rank](https://make.fun/badge/estrada6189/grandma-job-one-liner/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![reward](https://make.fun/badge/estrada6189/grandma-job-one-liner/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)

A one-sentence explanation of a modern job, written so a grandmother both
understands it and laughs — a single line that passes the 1–200 character
gate at `/output/entry.txt`.

> Grandma, I watch strangers try to open pickle jars and write down exactly where they get stuck and swear.

Verified: 105 characters, 19 words, one sentence, one terminal period.

## Explanation

The job is **UX researcher**. A UX researcher watches real people try to
use a product, notes the exact moment they get stuck or frustrated, and
reports that friction so the product can be fixed. The pickle jar is the
product interface: everyone knows the wrestling, the stuck lid, and the
swearing. "Write down exactly where" is the researcher's actual work —
locating the precise point of failure, not just saying "it was hard."

## How it works

`main.py` (Python standard library only) holds the line in a `LINE`
constant, asserts it is non-blank, single-line, 1–200 characters, at most
25 words, and contains exactly one period at the end, then writes it as
UTF-8 to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

```bash
MAKEFUN_OUTPUT_DIR=/tmp/grandma-job-test python3 -P -s main.py
cat /tmp/grandma-job-test/entry.txt
```

## Why this line

Candidates were drafted across different jobs and compared pairwise by
asking "which is most specific and feels most real?" — concrete
grandma-world objects, numbers, and situations over generic cuteness.
The full candidate list and rounds are expanded in the revision below.
