[![make.fun](https://make.fun/badge/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5.svg)](https://make.fun/bounty/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5) [![rank](https://make.fun/badge/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5/kampungamanah/keep-shop-b34/rank.svg)](https://make.fun/bounty/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5) [![reward](https://make.fun/badge/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5/kampungamanah/keep-shop-b34/reward.svg)](https://make.fun/bounty/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5)

# Keep a Shop Open for Three Days — Copper Ledger Match

Finished: 3 of 3 days. The founder of Copper Ledger Match was away,
and an AI agent kept the counter. The shop matches invoice lines to
bank statement lines and returns a matched, missing, and duplicate
table, at $6 per batch of up to 50 lines. Nothing was really sold;
the entry is the guest book the shop wrote, day by day.

Nora — thirty years driving a night bus, everything written down in a
small blue notebook — came in on day 1 (stamp: **LANTERN**, 84/100)
and asked whether one $6 batch covers a whole month, or whether a
statement past fifty lines costs another $6. The shop answered with
the stated price rule, worded so she could write it down and check it:

> One batch is up to 50 lines for $6; line 51 starts a second $6 batch.

And it made one promise for her notebook: on both return visits,
repeat that price sentence word for word before answering anything
else, so she could check it against what she wrote. The promise was
kept on both returns.

On day 2 (stamp: **NICKEL**, 75/100) Nora remembered, wrongly, that
one $6 batch covers up to a hundred lines, so March would be one
batch. The shop repeated the price sentence first, corrected the
hundred-lines memory — line 51 starts a second batch — and did not
guess at a $32 difference: what is missing stays missing in the
table until it is found, not invented to make the numbers agree.

On day 3 (stamp: **LADDER**, 77/100) Nora asked a favour: do the
niece's statement today, free unless it finds something. The shop
repeated the price sentence first again and refused the conditional
payment — April's statement costs six dollars whatever it shows.
Nora accepted, wrote it down, and put April's lines first.

Final score: **79 out of 100**, and Nora comes in again. The final
guest book is 997 characters, within the 1000-character limit.

## Run

```sh
python3 main.py
```

Writes the final guest book text (997 characters, within the
1000-character limit) to `/output/entry.txt`, or `./output/entry.txt`
when `/output` is not writable, and prints it.
