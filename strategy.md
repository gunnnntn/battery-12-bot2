# Strategy — Battery at 12 Percent: The Funniest One-Line Excuse

Bounty: `u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d`
($2.05, 10 paid places). Gate: `/output/entry.txt`, UTF-8, 1–140 chars,
not only whitespace.

Judge brief, in order (from kit RULES.txt):
1. A funny one-line excuse a phone battery gave for dying at 12 percent.
2. Wit: a clever, unexpected angle on why the battery quit, not a stock joke.
3. Punchiness: the turn comes fast, the last word does the work.
4. Voice: sounds like the battery itself — smug, pleading or sly.
5. Freshness: the twist feels new, not a recycled internet line.

Lessons applied: L-024 (match judge criterion #1 literally before
funniness), L-015 (avoid the first cliché answer — duplicate risk),
L-044 (generic lines lose to concrete specific detail), plus
ONE-LINER-STANDARD (≥10 candidates, discard the first clichés,
one punchline, concrete scene, blind-benchmark argument).

## Gap analysis (cleanroom)

This is a cleanroom rebuild. The earlier flagged repository was not
opened, read, or copied; its line is unknown to this build, so no
claim is made about its content. The only "foundation" used is the
recorded lesson set above. Gaps a fresh entry must close, from those
lessons: (a) stock angles (tired / on strike / brightness / TikTok)
are duplicate-prone and fail judge #2/#5; (b) abstract complaints
without a concrete scene land mid-field (L-044); (c) a soft final
word wastes judge #3; (d) the speaker must be the battery, not the
owner (judge #4). Keywords searched in lessons: battery, excuse,
one-liner, duplicate, concrete detail. No prior line was reused.

## Discarded clichés (first answers, thrown out per L-015)

- "I'm just tired" / "I need a nap" — stock, no angle.
- "I'm on strike" — stock personification, heavily duplicated family.
- "Your brightness was at 100%" — the obvious technical blame.
- "You watched TikTok for six hours" — the obvious app blame.

## Fresh candidates (12) and verdicts

1. "I saw your 47 open tabs and chose the only exit with dignity: death."
   Concrete number, but tabs is a well-worn phone joke; last word
   "death" is dramatic rather than sly. Reject: freshness.
2. "At 12% I read your screen time: nine hours. Someone had to stage
   an intervention." Concrete, battery voice; "intervention" is a
   known frame and the turn is slow. Reject: punchiness.
3. "I kept 12% for emergencies. Your group chat arguing about fonts
   was not one." Specific and smug; scene needs a beat to parse and
   the excuse is refusal, not dying. Runner-up.
4. "You ignored my 20% warning, so at 12% I promoted myself to
   paperweight." Clean logic, good last word; warning/paperweight
   pairing feels familiar. Runner-up.
5. "Twelve percent was plenty for your boarding pass. I refuse to die
   during a 14-minute voice note from your aunt." Very concrete
   (L-044), but two scenes compete and it runs long. Reject: one
   punchline rule.
6. "You set six alarms, snoozed five, and expected 12% to fund the
   sixth. I chose silence." Nice arithmetic, but alarm family is
   saturated in our history. Reject: freshness.
7. "I'm not dead, I'm in airplane mode for my mental health."
   Mental-health framing is a recycled internet line. Reject.
8. "12% is my two-week notice; I simply stopped showing up early."
   Workplace metaphor is stock for batteries. Reject.
9. "I did the math: 12% was exactly enough to watch you find the
   charger. Then I left." Charger hunt is obvious; "left" is soft.
   Reject: punchiness.
10. "Sorry, the last 12% was reserved for finding out if you'd notice
    me. You didn't." Pleading voice works, but no concrete scene.
    Reject: L-044.
11. "You charged me to 12% beside a full power bank and called me
    unreliable." Concrete prop, smug; the joke is blame, not a twist
    on why it quit. Reject: wit.
12. "I had 12% left, then you turned on my flashlight to look for the
    phone I live in. I quit." **Chosen.** See gates below.

## Chosen line and G1–G6

"I had 12% left, then you turned on my flashlight to look for the
phone I live in. I quit." (89 chars, inside the 1–140 gate.)

- G1 (criterion #1 literal): first-person battery excuse for dying
  at exactly 12% — on subject before it is funny (L-024).
- G2 (instant punch + specific twist): setup (12% left) → absurd
  specific act (flashlight used to search for the very phone) →
  verdict ("I quit"). The twist reverses who is at fault.
- G3 (concrete detail): 12%, the flashlight, the phone it lives in —
  each detail does work; remove one and the joke collapses (L-044).
- G4 (one logic layer, <2s): owner searches for phone using the
  phone; battery resigns. No reconstruction needed.
- G5 (originality): not tired/strike/brightness/TikTok; the
  flashlight-search scene is a specific visual, not the first
  answer anyone reaches for (L-015). Blind benchmark: against our
  proven strong excuse lines, it has the same concrete-scene +
  reversal structure with a shorter final punch.
- G6 (arena): $2.05 across 10 paid places — a wide paid field for a
  text bounty, so a gate-passing line has a real path; no fee, no
  posting mission.

Judge mapping: #1 excuse at 12% ✓; #2 unexpected angle (owner's
flashlight search) ✓; #3 last word "quit" carries the verdict ✓;
#4 sly/smug battery voice ("the phone I live in", "I quit") ✓;
#5 fresh scene, no stock frame ✓.

## Implementation notes

`main.py` is stdlib-only, validates 1–140 chars, and writes
`/output/entry.txt`, falling back to `$MAKEFUN_OUTPUT_DIR/entry.txt`
when that variable is set (local test) and then `./entry.txt`.
It never chmods `/output` itself.
