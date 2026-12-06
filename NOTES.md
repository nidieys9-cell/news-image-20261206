# news-image-20261206 — build notes

## Submission title

Sunday 6 December 2026: 21 stories — Fort Hood execution, Fujian
tunnel fire, Gambia votes; plus 18 briefs across six regions and a
day-in-numbers strip.

## What it is

A 1024×1024 broadsheet front page ("The Sunday Globe"), drawn from
scratch for this day with Pillow: serif masthead with the date,
three lead panels with hand-drawn pictograms (scales, flame, ballot
box), six region cards in a 3-by-2 grid, a navy "Day in numbers"
strip (6 figures) and a source footer. `NEWS.md` holds the fact list
with source notes for all 21 items. The layout (masthead + lead
panels + card grid + numbers strip) was written fresh for this
entry; no code or layout was copied from the 12-03, 12-04 or 12-05
builds.

## Two-round iteration (judge's five criteria)

### Round 1 — first render

Checked against the judge's criteria:

1. **Names the day** — PASS. "SUNDAY 6 DECEMBER 2026" is the second
   largest text on the page, repeated in the footer.
2. **Selection and breadth** — PASS. 21 stories across 6 regions and
   many fields (execution, disaster, election, conflict, diplomacy,
   tech, markets, courts).
3. **Reads** — PASS. Every brief is a complete sentence; no garbled
   text. Counts match: 3 leads + 18 card items = 21, as stated.
4. **Faithful** — PASS. Events dated before 6 December are worded
   with their true day ("on Saturday", "late on Friday", "in late
   October", "said 4 December" via "Trump says"); nothing scheduled
   is written as already happened (Gambia results "expected on
   Sunday night").
5. **Craft** — WEAK. Lead panels and region cards ended with large
   empty blocks at the bottom; the page looked top-heavy.

### Round 2 — fixes applied

- Removed the redundant "THE LEAD" sub-label in the lead panels.
- Lead headline 18 pt → 19 pt, lead body 12 pt → 13 pt; card items
  12 pt → 12.5 pt with wider leading.
- Card height 226 → 236 px, lead height 208 px; the renderer now
  aborts on overflow and on a page-footer overrun.
- Two card texts trimmed by a few words each to fit the grid
  (Middle East, Asia-Pacific); facts unchanged.
- Re-rendered and re-checked at full size and at a 300 px preview:
  no overlap, no overflow, no truncation; date, leads and numbers
  stay legible at 300 px.

## Verification

- `entry.png`: 1024×1024 PNG, 167,325 bytes (≤ 1 MiB).
- `main.py` (stdlib only) run twice to different outputs:
  byte-identical (sha256 compared).
- Full-directory grep for personal identifiers: 0 hits.
- `draw.py` is build-time only (Pillow); the runtime program is
  `main.py` plus the bundled `entry.png`.
