# repeat-charge-note

People billed twice for one order.

Both amounts are on the statement you pasted.

The script is the gate. Claude drafts. The script accepts or rejects. Nothing is sent.

## Install

```bash
npx skills add Arshadiqball/repeat-charge-note
```

Manual:

```bash
cp -r skills/repeat-charge-note ~/.claude/skills/repeat-charge-note
```

## Command

```bash
python skills/repeat-charge-note/scripts/check.py check skills/repeat-charge-note/examples/input.json
```

## Test

```bash
python -m unittest discover -s tests -v
```

Python 3.11 or newer. The standard library is enough.

## What it does not do

It does not send, post, submit, or log into an account. The last step is a question: ship it, or change it?
