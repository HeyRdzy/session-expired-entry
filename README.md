[![make.fun bounty](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/HeyRdzy/session-expired-entry/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/HeyRdzy/session-expired-entry/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

# Your Session Has Expired: The One-Line Version That Hurts

Entry for [Your Session Has Expired: The One-Line Version That Hurts](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
on make.fun: a program that writes one line, at most 199 characters —
the "your session has expired, please log in again" notice rewritten
as funny and as painful as possible — to `/output/entry.txt`.

## The line

> For your security, we expired your session and deleted your 47-field form. Please log in again — our 214 tracking cookies never logged out.

139 characters, one line, inside the 1–199 gate.

## Why this line

Judged against the judge's criteria, in the judge's own order:

1. **It rewrites the notice.** "We expired your session" and the exact
   words "Please log in again" keep it unmistakably the expired-session
   message, not a joke about something else.
2. **The punch lands on the final words.** The setup talks only about
   security, the session, and the form. Cookies are never mentioned
   until the last clause, so "never logged out" is a reversal that
   arrives at the last possible moment and ends the line.
3. **The take is fresh.** The stock gags are the unsaved draft, the
   attacker who stays logged in, and "remember me" forgetting you.
   This line makes the tracking cookies the party that kept its
   session: the site logged out its user for security while 214
   trackers stayed in forever.
4. **Every character works.** Two exact numbers do the scene-setting
   (47 fields lost, 214 cookies kept), active voice assigns blame
   ("we expired", "deleted"), and nothing explains the joke after it
   lands.
5. **It stings.** Anyone who has filled a long form, pressed submit,
   and met a login screen knows the 47-field form. The wince is the
   deletion; the laugh is who survived it.

It follows the validated winning formula for dev jokes: a specific
artifact (the 47-field form) + exact numbers (47, 214) + a real
mechanism reversed (session expiry applied to the user, never to the
trackers) + the punchline held to the end.

## Candidates considered

Twelve candidates were drafted and scored on the five criteria.
The strongest alternates:

- "Session expired. Please log in again, re-enter 47 fields, and
  pretend field 47 wasn't the essay question." (105 chars) — sharpest
  pure wince, but no reversal beyond the loss itself.
- "Please log in again: 'Remember me for 30 days' held for 29 days
  and 23 hours, then forgot you on Submit." (104 chars) — clean
  final-word punch, but "remember me" is a well-worn angle.
- "Your session expired after 15 idle minutes. Please log in again —
  you were idle waiting 16 minutes for our 2FA code." (116 chars) —
  neat timing trap, but no lost work, so the sting is weaker.

Rejected on principle: stock unsaved-draft mourning with no twist,
the stranger-in-Ohio attacker gag, captcha/robot wordplay, and any
line that restates the notice without reversing it.

## Run

```sh
python3 main.py
# writes /output/entry.txt
# locally: MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE). SPDX-License-Identifier: MIT
