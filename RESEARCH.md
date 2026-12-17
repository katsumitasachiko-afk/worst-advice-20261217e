# RESEARCH — worst-advice-20261217e

Bounty slug: u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460
Builder session: GLM first (per user order of 16 Dec); no web browsing, no URL fetches, no filesystem exploration — every fact below comes from the brief. Rival contents are withheld, so this file only ever reasons from the topic, the published saturation counts and the judge brief, and it says so honestly rather than inventing field intel.

## 1) Requirements and gate

- Deliverable: ONE line, hard gate 140 characters. Ordered working band: 105–137 characters inclusive. The chosen line lands at 133 characters by careful hand count; main.py re-verifies both the gate and the band before writing anything, so the number in this file is cross-checked by the build.
- Topic: worst advice you ever actually followed, and what it cost you if it fits.
- Form rules: exactly one line; no paragraphs, no lists, no second line; the escalation clause must come last (Force_Last).
- Content rules: the advice must be shown as actually followed by the speaker; the persona asks for cost, so a cost must be present and it must be concrete and embarrassing rather than a money ledger; a small honest persona means a small embarrassing confession; the action taken must be visible on the page; at most 2 anchor numbers; the line must satisfy either the working-number route or the named-person-plus-recurring-habit route; name plus money cost is only allowed because the persona explicitly asks for cost, and it is kept small.
- Engineering: main.py (stdlib only, deterministic — no randomness, no clock reads, no network) writes entry.txt (utf-8, single line) into $MAKEFUN_OUTPUT_DIR or /output as fallback, creating the directory when missing, and prints the line, its character count and its sha256 so two runs can be compared byte for byte.
- Repo layout: RESEARCH.md (this file), main.py, README.md (entry verbatim plus the three linked badges exactly as briefed), LICENSE (MIT, Copyright (c) 2026 katsumitasachiko-afk.), and the owner file under the hidden config folder carrying the exact wallet JSON. The comment file goes to the work dir: 3–5 sentences, no claim code, no dotted file names inside it. No git, no submission step, no test files in the repo.

## 2) Field, rank and saturation (honest, blind)

- Field: ~1212 rival titles. Judging is blind; rival CONTENTS are withheld. Honest scope note: I cannot see any rival text — no browsing, no fetching, no exploring. Everything knowable about the field is: the bounty title itself, the saturation counts published in the brief, and the judge criteria. Differentiation therefore comes from cluster avoidance plus the inferred winning pattern, not from reacting to specific rival lines, and this research does not pretend otherwise.
- Saturation counts (from the brief): advice 242, worst 231, never 60, "fake it till you make it" ~47, wing it 33, wedding 30, plumber 29, reply-all 24, toast/speech 24, free 22.
- Named clusters to avoid: fake-it-till-you-make-it, wing-it, wedding-toast, plumber, reply-all.
- Saturation check (written, and enforced in code): the entry must contain none of the substrings advice, worst, never, fake, wing, wedding, plumber, reply-all, toast, speech, free — main.py lowercases the line and refuses to write if any token appears. The chosen line contains zero of them ("roast" is not "toast"; there are no number tokens at all, so the two-anchor cap is trivially respected, and no time-marker is spent either).
- Winner pattern inferred from the judge brief: first-person confession → named adviser with a recurring habit → the bad advice quoted in the adviser's own words → the speaker follows it literally with a visible action → a doubled "still …" escalation naming the ongoing cost, ending the line. One sentence, re-readable under repeated Swiss exposure, punchline exactly last, nothing trailing it.

## 3) Competition rules (as briefed)

- Force_Last: the final clause must be the escalation or consequence; the line ends on the cost and nothing may follow it.
- Quota: the saturated clusters above are effectively quota-exhausted; entering them burns the line before it is read.
- Blind rounds: judges score the text blind, titles only, rival contents withheld.
- Swiss + playoff: many Swiss rounds, then a playoff among the top entries; the line must survive being re-read across rounds, so the joke has to be structural rather than shock-only.
- Tie-break: smaller text wins — the shorter character count takes any tied pair.

## 4) Judge criteria (quoted in order)

1. funny confession of advice actually followed
2. concrete cost/consequence
3. one-line clarity

## 5) Candidates, scoring, risks and choice

Scoring order per brief: criteria 1 and 2 first, clarity after.

Candidate A (CHOSEN) — My cousin Sam smuggles snacks ("popcorn's a scam"), so I waddled in with a roast chicken; still banned, still explaining the chicken.
- Length: 133 by hand count (band 105–137, gate 140; re-verified by main.py at build time).
- Criterion 1 — funny confession of advice actually followed: named adviser (Cousin Sam), recurring habit (smuggles snacks, present tense), the advice in his own words ("popcorn's a scam"), and the speaker visibly following it — then over-shooting into absurdity by waddling in with a whole hot roast bird. The comedy is the literal over-application of snack-logic, which is exactly a confession of advice actually followed. Score 9/10.
- Criterion 2 — concrete cost/consequence: a standing ban plus the permanent social tax of explaining the chicken; embarrassing, small, honest, and zero ledger arithmetic. Score 9/10.
- Criterion 3 — one-line clarity: a single sentence with three clean beats (advice → action → cost) and the punchline last. Score 9/10.
- Editorial risk: low, no veto. Residual nit: the location of the ban (the cinema) is implied by popcorn and snacks rather than stated; accepted because the context is unambiguous and "still explaining the chicken" lands either way. Named-person + recurring-habit route satisfied; zero of the two anchor numbers spent; no saturated tokens; no cluster membership.

Candidate B — Dad lifts with his back ("legs are for walking"), so I moved his fridge like that; still paying the physio, still grunting in my sleep.
- Length ≈ 134 (band ✓).
- Criterion 1: named adviser (Dad), recurring habit (lifts with his back), quoted advice, visible following (moved the fridge his way). Funny, but back-injury dad-logic is a familiar joke family. 8/10.
- Criterion 2: physio payments (money-flavoured) plus grunting in his sleep (absurd, embarrassing). 8/10.
- Clarity: strong causality. Editorial risk: revise — "still grunting in my sleep" is the weakest beat because sleep-grunting is not a recognised consequence of back strain, and the whole line can read as a lifting-safety PSA wearing a joke's clothes. No veto, but it loses to A on freshness.

Candidate C — My boss Dave microwaves kippers daily — "lead by example" — so I copied him; still banned from the kitchen, still buying Febreze.
- Length ≈ 129 (band ✓; would win any pure tie-break).
- Criterion 1: named adviser (Boss Dave), recurring habit (daily kippers), quoted advice ("lead by example"), visible following (copied him). Workplace-funny. 7.5/10.
- Criterion 2: kitchen ban plus open-ended deodoriser duty; concrete and small. 8.5/10.
- Clarity: "so I copied him" forces the judge to infer the fish — one inference step too many at blind-reading speed. Editorial risk: revise — making the copied object explicit pushes the line past 137, so the real choice is between ambiguity and the band, both worse than A. No veto.

Choice reason: A wins criterion 1 outright — it is the only candidate where the joke IS the advice being followed, not merely the aftermath of following it. Its cost is social (ban plus permanent explanation duty), which matches the "concrete and embarrassing, not just money ledger" guidance better than B's physio bill. It takes the named-person + recurring-habit route, spends zero of the two anchor numbers, ends on the Force_Last escalation, and contains none of the saturated tokens or clusters. At 133 characters it also keeps seven characters of headroom under the 140 gate for any rendering quirks, and its closing echo is the line a playoff judge still remembers several Swiss rounds later.

3-word angle: cousin chicken ban
Criterion 1: funny confession of advice actually followed -> so I waddled in with a roast chicken
Criterion 2: concrete cost/consequence -> still banned, still explaining the chicken
