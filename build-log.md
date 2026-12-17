# Build log — Cat's Out-of-Office (18 Dec 2026)

Gate from kit: UTF-8 text, 1–200 characters, not only whitespace, written to
`/output/entry.txt` by `main.py`. Repo created after the competition opened
(2026-12-17T18:26:36Z); MIT license; `.makefun/owner.json` claim file.

## Candidates drafted (~10, first idea discarded)

1. DISCARDED (first/stock): owner on vacation, cat naps, do not email.
2. Subject: OOO — he left for Lisbon; I declined his sister's £40-a-day
   feeding offer and ate his fern instead. She is negotiating.
3. Auto-reply: Mum's in Mallorca; I refused the neighbour's dry biscuits and
   tipped his shoes into the bath.
4. Subject: OOO — Dave is in Crete; I rejected Aunt Priya's £30 bribe to use
   her litter tray; the bath mat is hostage until salmon returns.
5. Auto-reply: she is on holiday, so I fired the cat-sitter and hid her keys.
6. Subject: OOO — owner in Bali; I declined his brother's £25 offer to stop
   sitting on his clean shirts; negotiations resume at tuna.
7. Auto-reply: he is in Portugal; I refused his mum's £40 chicken, knocked
   her reading glasses into my water bowl, and she now pays in salmon.
8. Auto-reply: owner away till Friday; I rejected his sister's £35 "good boy"
   deal, slept on her coat, and she has upped it to prawns.
9. Subject: OOO — he flew to Dublin; I forwarded his slippers to the litter
   tray; his wife is offering £50 and a truce.
10. Auto-reply: she is in Cornwall; I refused Dad's £15 to get off his
    newspaper, bit the crossword, and he now reads around me.
11. Subject: OOO — Mum left Monday; I declined Uncle Ray's £30 to stop
    guarding her pillow, so he sleeps on the £800 sofa.
12. Auto-reply: he is in Tenerife till Sunday; I refused his daughter's £20
    to vacate his chair, so she does homework standing up, offer raised to ham.
13. KEPT, then revised: Subject: OOO — she is in Lisbon; I refused her
    brother's £40 to vacate his suitcase, so he is re-wearing Tuesday's shirt.

## Why the kept line

Lessons applied: the cat acts and refuses (Printer lesson: refusal/retaliation
beats soft protection); literal out-of-office artefact opening ("Subject:
OOO"); specific domestic detail (occupied suitcase, re-worn Tuesday shirt);
a priced offer and negotiation (£40, then raised); a family member reacting
(the brother re-wearing his shirt and raising his offer). Title is a mini
story ("He's Re-Wearing Tuesday's Shirt"), not the contest title.

## Revision after first test

First version ended at "...Tuesday's shirt." (119 chars). After running it,
revised to add the return bound ("till Sunday", proving the vacation window)
and the negotiation escalation ("has raised his offer to prawns"), so the
payoff lands on a feline priority instead of the shirt alone, and tightened
the guard to require the literal "Subject: OOO" artefact prefix. Final line:
166 characters, single line, no trailing newline.

## Tests

- Two runs with `MAKEFUN_OUTPUT_DIR=<tmp> python3 -P -s main.py` to separate
  dirs: byte-identical `entry.txt`, gate length/format pass.
- Negative test: guard rejects blank, over-200, multi-line, and
  missing-artefact-prefix lines (exit 1).
