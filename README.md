# Cold Email Formula Any Sales Team Can Send

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![rank](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/wantakimax6/cold-email-formula-any-sales-team-can-send/rank.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![reward](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/wantakimax6/cold-email-formula-any-sales-team-can-send/reward.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)

Entry for the make.fun bounty
[Cold Email Formula Any Sales Team Can Send](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde).

One reusable cold email formula (under 1000 characters) that works
for any product: four distinct subject line variants, a short
personalized opener template keyed to a trigger event, a proof
paragraph, one low-friction call to action with a one-word reply
option, a wrong-person P.S., and a day-3 follow-up with an easy
out. Every `[bracket]` is a fill-in blank.

`main.py` validates the formula before writing it: UTF-8 text of
1 to 1000 characters; all required pieces present, in order, and
exactly once where the formula calls for one (CTA, P.S., follow-up);
every `[placeholder]` well-formed (no empty, nested, stray, or
multi-line brackets, and `[Name]`/`[pain]` recurring through the
template); four distinct subject variants in numbered order, each
at most 60 characters with a fill-in blank; and copy-paste hygiene
(no tabs, double spaces, trailing spaces, or control characters).
It writes to `/output/entry.txt`, or to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set, and
verifies the written bytes by reading them back.

Run it with:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
