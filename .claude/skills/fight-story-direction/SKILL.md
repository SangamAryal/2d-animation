---
name: fight-story-direction
description: Direct a stick-figure fight in fights/choreo_*.py as a short film, not a string of exchanges. Use when planning or revising a fight's beats, momentum, personality, camera and ending, before keying it with stick-fight-animation.
---

# Fight story direction

This skill came out of the Ninja vs Viking v1 critique (2026-12-14). V1 was technically clean:
every contact touched. It still read as random. These were the notes:
- no story beats or rising tension
- both fighters equally strong the whole time
- attacks repetitive and not reactive
- a static wide camera
- no personality
- an ending that just appears
- a passive background

It also borrows from the vendored `stick-figure-film` and `opus-js-animations` skills.
Use it before `stick-fight-animation` (keys) and `hand-drawn-animation-director` (motion polish).

## 1. Write the beat sheet first (the contract)

One row per beat, with times, written before any keys. Use 5–6 beats in 40–50 s:

| Beat | Purpose | Who has momentum | Camera |
|---|---|---|---|
| Setup 0–4 s | Show who they are: the stronger one is cocky, the other is calm | neutral | medium-wide, title |
| First clash 4–8 s | The underdog proves they can hurt him | underdog | push-in on the counter |
| Momentum shift 8–18 s | Anger, a big hit, the underdog is hurt and on the ground | favourite | push-in plus bars on the big hit |
| Recovery 18–28 s | The underdog fights smart, using the set; the favourite gets pressured | underdog | follow, low angle on the set piece |
| Climax 28–38 s | The favourite goes all out; a perfect counter breaks his weapon; the finish | underdog | slowmo plus a tight push on the counter |
| Payoff 38–45 s | Fall, slow push on the winner, clean title, exit | — | slow push, hold |

Rules:
- **Momentum must swing at least twice.** Each beat has a winner. The viewer should fear for
  the eventual winner in the middle.
- **Every attack answers the last one.** Write why each move happens: a dodge leads to the
  counter, a wound leads to rage, rage leads to recklessness, and recklessness opens him up.
  Never put the same composition back to back. Vary the height, the line and who is airborne.
- **Escalation is motivated.** A weapon breaks, sticks or is lost because of the choreography.
- **The set is a weapon.** Give each location one or two props the fight uses: a tower to drop
  from, a snowbank to crash into, a roof to stand on, snow to kick into his eyes, a beam the
  axe sticks in. Damage persists.

## 2. Personality is in the timing

- The **heavy/cocky** fighter has slow wind-ups (0.3–0.45 s), big follow-through and drag. He
  laughs, shoulders his weapon, taps his shield and beckons. When he is hurt he looks at the
  wound, then roars.
- The **precise/silent** fighter barely moves between actions. Moves are short and snappy and
  land exactly. One small smug gesture at the end: a head tilt, the blood flick, turning his
  back before the body drops.
- Give each fighter at least one acting beat with no attack in it.

## 3. Camera grammar (render.py `cam` events)

`E(t, "cam", until=t1, zoom=1.5, who="A", dx=40, pull=0.7, ease=0.25, rate=0.1, bars=True)`
pushes in on one fighter for the window t to t1. `frame` events choose who is kept in shot.
`freezeframe` does a slow push and a freeze.
- The default is **medium-wide and always drifting**. Never sit static for more than about 2 s.
- Use 3–4 **push-ins** for the moments that turn the story, such as the first wound, the big
  hit and the decisive counter. Use `bars=True` on one or two of them only.
- End on **one slow push** on the winner. Then the title fades in after the push settles, not
  on the kill frame.
- Use impact frames (red_hits, the radial) for the 3–6 biggest hits only, at least 0.5 s apart.

## 4. Readability (from stick-figure-film)

- Keep the hips 150–260 apart while trading. Step in to strike, then back out.
- Strikes land at full extension. The one who is hit reacts on the same frame, and travels.
- A heavy weapon's reach is its arc radius: anything inside it is cut on the way. Dodges must
  clear the radius, or go under it, before the swing's snap.
- Cover state changes (a weapon breaking, a swap) with an impact frame, a flash or a cut.

## 5. Review before delivery

1. The beat sheet is in the choreo docstring, and the video matches it.
2. Pull one still per beat from the **rendered** video. Convert story time to video time with
   `render.video_time`, because hitstops and slow motion shift it. Check that a muted viewer can
   tell who is winning in each still.
3. Run `audit.py`, `review_contacts.py` and send the proof sheets (see stick-fight-animation).
4. In the delivery message, say what was verified on stills and that the timing feel is
   Sangam's to judge.
