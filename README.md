# Explain Your Job to Grandma in One Line

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![rank](https://make.fun/badge/estrada6189/grandma-job-one-liner/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![reward](https://make.fun/badge/estrada6189/grandma-job-one-liner/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)

A one-sentence explanation of a modern job, written so a grandmother both
understands it and laughs — a single line that passes the 1–200 character
gate at `/output/entry.txt`.

> Grandma, I watch 12 strangers wrestle one pickle jar and write down the exact twist where each one starts swearing.

Verified: 115 characters, 20 words, one sentence, one terminal period.

## Explanation

The job is **UX researcher**. A UX researcher watches real people try to
use a product, notes the exact moment they get stuck or frustrated, and
reports that friction so the product can be fixed. The mapping is
one-to-one: 12 strangers are the test participants, one pickle jar is
the single product under test, wrestling is the struggle with the
interface, and "the exact twist where each one starts swearing" is the
precise friction point the researcher records — not just "it was hard,"
but the specific step where it broke. Grandma needs no tech vocabulary:
she has watched that exact scene at her own kitchen counter.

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
Any line that could fit any bounty was discarded.

### All candidates

1. Data analyst — "Grandma, I count how many jars of jam we sold so the shop knows which flavor to stop making." (92 chars, 19 words)
2. Cloud engineer — "Grandma, I fix the invisible filing cabinet in the sky when 3000 office computers cannot find their homework." (109 chars, 18 words)
3. UX researcher — "Grandma, I watch strangers try to open pickle jars and write down exactly where they get stuck and swear." (105 chars, 19 words)
4. Prompt engineer — "Grandma, I teach a very fast parrot to answer letters by showing it 47 examples of polite replies." (98 chars, 18 words)
5. DevOps — "Grandma, I am the church hall janitor who unlocks doors at 3 a.m. so 200 bakers can bake at once." (97 chars, 20 words — discarded: "a.m." breaks the one-period rule)
6. Data analyst — "Grandma, I read 9000 grocery receipts to tell the shop which aisle makes people give up and go home." (100 chars, 19 words)
7. Cloud engineer — "Grandma, I label every pantry jar so 40 cousins can find the cinnamon without calling me at midnight." (101 chars, 18 words)
8. Cybersecurity analyst — "Grandma, I guard the bingo hall doors and check every ticket twice so nobody sneaks in with a fake card." (104 chars, 20 words)
9. UX researcher, sharpened — "Grandma, I watch 12 strangers wrestle one pickle jar and write down the exact twist where each one starts swearing." (115 chars, 20 words)

### Pairwise specificity rounds

- **Round 1 — concrete object check.** Candidate 1 (jam jars) beat
  candidate 6 (9000 receipts): a jam jar is something Grandma has held,
  while 9000 receipts is a number without a picture. Candidate 7
  (pantry labels, cinnamon, 40 cousins, midnight call) beat candidate 2
  (filing cabinet in the sky): the pantry is real, the sky cabinet is a
  metaphor she has to decode. Candidate 3 (pickle jars, swearing) beat
  candidate 4 (parrot, 47 polite replies): the parrot is cute but the
  job mapping (examples in, replies out) is murky, while watching
  people struggle is literally the job. Candidate 8 (bingo doors, fake
  card) survived on specificity but "guard/check" describes security
  generically — it could fit a bouncer bounty.
- **Round 2 — does the analogy actually explain the job?** Candidate 7
  fell here: labeling jars explains organizing files, but cloud
  engineering is mostly keeping systems running, not labeling them.
  Candidate 1 fell too: counting jam sales explains "counting things,"
  which fits any counting job, not data analysis specifically.
  Candidate 3 advanced: observe users, find the exact failure point,
  write it down — that is a UX research session in one image.
- **Final — candidate 3 vs candidate 8.** The bingo line is specific
  but static (standing at a door). The pickle line has motion, a
  visible struggle, and a precise observation target ("exactly where").
  The swearing gives it the slightly personal, real edge: Grandma has
  heard that exact moment in her own kitchen. Candidate 3 won.

### Sharpening

- **Before:** "Grandma, I watch strangers try to open pickle jars and write down exactly where they get stuck and swear." (105 chars, 19 words)
- **After:** "Grandma, I watch 12 strangers wrestle one pickle jar and write down the exact twist where each one starts swearing." (115 chars, 20 words)

Three changes: "12 strangers" and "one pickle jar" turn a vague scene
into a countable usability test (many participants, one product — how
UX research actually runs); "wrestle" replaces "try to open" with a
physical verb Grandma can see; and "the exact twist where each one
starts swearing" replaces "where they get stuck and swear" with the
single measurable moment a researcher records — the friction point,
named as a twist of the lid.
