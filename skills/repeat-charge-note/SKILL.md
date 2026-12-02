---
name: repeat-charge-note
description: "Checks a duplicate-subscription note against the two statement lines. Use when asking a company to reverse a repeated charge."
license: MIT
---

# Repeat charge

Both amounts are on the statement you pasted.

This is for People billed twice for one order. The script is the gate. Fix the draft until `pass` is true. Do not send, post, file, or submit it.

## Ask for

Paste the records first. The draft may use only names, dates, and amounts copied from those records.

Do not invent numbers, names, dates, or quotes. If an input is missing, ask for it.

## Draft

Use this shape. The file `examples/input.json` is a passing example.

```json
{
  "records": "Cloud Mail repeated charge 12 on 2026-03-01 and 12 on 2026-03-02.",
  "anchor": "repeated charge",
  "fact": "Cloud Mail",
  "draft": "Cloud Mail shows a repeated charge of 12 on 2026-03-01 and 12 on 2026-03-02. Please reverse one."
}
```

## Check

From this skill directory:

```bash
python scripts/check.py check input.json
```

Read `pass` and `violations`. If `pass` is false, change the draft and run the script again. Do not delete a violation to make it pass.

## Show this, then stop

Show the draft and the record each number came from. Do not send it.

Ask: Ship it, or change it?
