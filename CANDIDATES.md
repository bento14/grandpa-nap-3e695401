# Candidates — Grandpa Napping Through His Own Birthday Surprise

Slug: `u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401`
Gate (RULES.txt): `/output/entry.png`, whole PNG or JPEG, 1024x1024, <= 1 MiB.
Fee: `makefun fee show` -> HTTP 404 `no_entry_fee` (free).
Skills: ai-image-prompting + illustrator (methodology only, security-checked;
no skill scripts run). Brief first, 5-layer prompts, negative constraints
(no text/letters/watermark), limited palette, focal point < 2 s, compose
square for the gate, iterate one variable at a time.

## Judge criteria (from RULES.txt, in order)
1. On-subject: grandpa asleep in his chair, family surprise birthday, cake + balloons.
2. Funnier: joke reads in one glance, calm sleeper vs celebration bursting around.
3. Warmer: family surprise feels affectionate and loving.
4. Instantly readable: sleeper center, celebration around, no explanation.
5. One specific funny detail noticed second; busy does not count as funny.

## Analysis passes
1. Criteria/judge: pairwise vision judge, no tie; subject first, then funny,
   warm, readable, one second detail. Busyness explicitly penalized, so a
   clean background and one big calm sleeper beat a detailed room.
2. Winning pattern / differentiation: most entries will be a busy party
   scene; differentiation = frozen whisper-shout body language (shush,
   hands over mouths, mid-jump kids) plus ONE memorable second detail
   (a pet asleep mirroring grandpa) on an uncluttered ground.
3. Weakness hunt: AI faces/hands, gibberish text on banners, grandpa too
   small or merely eyes-closed (not clearly asleep), celebration reading
   as a normal party instead of a frozen surprise, clutter at thumbnail.

## Concepts compared (rubric: subject/funny/warm/readable/detail, each /5)
- V1 warm 3D film still, cozy room, corgi belly-up mirroring: 5/5/5/4/5 = 24.
  Warm and funny; background shelves/frames slightly busy.
- V2 flat editorial illustration, cat asleep on slippers: 5/4/4/5/4 = 22.
  Very readable; grandpa upright, sleep reads weaker, family less frozen.
- V3 watercolor storybook, candle flame bending to the snore: 5/4/5/3/4 = 21.
  Warmest, but detailed/muted; muddiest at thumbnail, grandpa less dominant.
- V4 clay render, mouse asleep on chair arm: 5/4/4/5/3 = 21.
  Readable; second detail tiny, popper already popping reads odd.
- V5 iteration of V1, one variable changed (clean plain background,
  bigger grandpa, same corgi detail): 5/5/4/5/5 = 24. WINNER.
- V6 iteration, snore bubble + corgi + popper: 5/5/5/4/5 = 24.
  Bubble is charming but room/confetti busier; two second-details compete.

Tie-break by criteria order: V1/V5/V6 tie on funny; V1/V6 marginally
warmer, V5 clearly more instantly readable with the least busyness —
the later-criterion gap is larger than the warmth gap, and RULES.txt
says busyness does not count. V5 chosen.

## Judge-perspective QC of winner (V5)
- Joke < 2 s: big snoring grandpa center, shushing grandma, cake,
  stifled laugh, mid-jump kids — yes at full size and thumbnail.
- No text/gibberish: none; garland and hats carry no lettering.
- Anatomy: faces, hands (folded, shushing, cake grip, over mouth),
  kids' limbs all clean; corgi paws/tongue correct.
- One image, square, warm limited palette (cream/sage/coral/mustard).
- Second detail: corgi in party hat asleep on its back, mirroring grandpa.

## File reviews (3x before submit)
1. Compliance vs criteria/rules: one image, on-subject, gate format/size
   verified by main.py (JPEG SOF dimensions + 1 MiB check).
2. Entry file content: entry.jpg is the QC'd V5 winner, 1024x1024.
3. Package: README with 3 make.fun badges, MIT LICENSE, this file,
   hand-written main.py with a genuine second editing pass
   (JPEG dimension validation added after first write).
