---
name: add-feature
description: Add a small feature with its tests, the safe way. Use when the human asks for a new function, tool or option.
argument-hint: [what to add]
---

Add this feature: $ARGUMENTS

Work in this order:

1. Read the files you will change, and the tests for them. Say in 2 to 3 lines what you plan to change. Wait for the human to say yes.
2. Write the test first, in the existing `tests/` folder, following the style already there. Tests must not use the internet: fake any network call with `monkeypatch`.
3. Make the smallest code change that makes the test pass. Do not rename, reformat or "tidy" unrelated code.
4. Run `uv run pytest -q`. If anything fails, fix it and run again.
5. Update the README if the feature changes what a user sees.
6. Finish with: files changed, tests added, and the full test result line (for example "20 passed").

Do not commit or push.
