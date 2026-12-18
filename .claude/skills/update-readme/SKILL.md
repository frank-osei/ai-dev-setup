---
name: update-readme
description: Check the README matches the code and fix what is out of date. Use before a release.
disable-model-invocation: true
allowed-tools: Read Grep Glob
---

Compare README.md with the code and list every mismatch:

- Tools, functions or commands the README names that no longer exist, or new ones it is missing
- Counts that are wrong (for example "five tools" when there are six)
- Run commands that would fail
- Missing sections: one-line pitch, demo, how to run, how it works, limitations, data credit

Show the list first. Then propose the exact new text for each fix and wait for the human to approve before editing.

Writing style: short sentences, plain words, no em dashes, no buzzwords such as "leverage", "seamless" or "robust".
