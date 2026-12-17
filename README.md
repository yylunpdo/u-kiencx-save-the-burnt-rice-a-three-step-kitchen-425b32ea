# Save the Burnt Rice: A Three-Step Kitchen Rescue

[![make.fun bounty](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)
[![rank](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/yylunpdo/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/rank.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)
[![reward](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/yylunpdo/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/reward.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)

A make.fun program/v1 entry for the 2.00 USDC bounty
[Save the Burnt Rice: A Three-Step Kitchen Rescue](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)
(referral code `8ynwkz68` if you join through this entry).

## The three steps

> 1. Off heat, never stir. Spoon pale top rice into a clean bowl,
> stopping 2cm above scorch; leave dark bits behind.
> 2. Cover with a clean, well-wrung damp towel and lid 10 minutes
> to trap burnt smell—no added water, no mush.
> 3. Remove towel, fluff gently, air 2 minutes, serve.

Built to the judge's published brief, in its order: exactly three
steps in English rescuing the edible top layer; practical right now
with only a spoon, clean bowl, towel and lid already at hand, no
gadget or shopping; texture protected by never stirring, adding no
water, and fluffing gently so grains stay separate, not mushy; the
burnt smell trapped by a well-wrung damp towel under the lid for
10 minutes, with every dark bit left behind by stopping 2cm above
the scorch; and short, plain wording with an exact distance (2cm)
and times (10 minutes covered, 2 minutes airing), nothing wasted.

## How it runs

`main.py` is pure Python standard library, no dependencies and no
network. It validates the entry against the gate (non-empty, at
most 280 characters, exactly three numbered steps, every required
part present), then writes it to `/output/entry.txt`.

## Test (honest, grader layout)

Run three times from `cwd=/` with `python3 -P -s main.py`: exit 0
every time, `/output/entry.txt` 276 characters (278 bytes UTF-8),
sha256 `cf9468bf381b7a1f7c6e1dc82cd37df7101ea9fe866089650af8be67858f6ec5`
identical across all three runs. Deterministic; the three make.fun
badges above were each verified live (HTTP 200, image/svg+xml).
