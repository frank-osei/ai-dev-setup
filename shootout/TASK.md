# The shootout task

Every agent gets **exactly the same prompt**, on **the same starting commit** of the Week 1 repo, each on its own git branch. Copy the prompt below word for word.

## Prompt

```
In this repo, the compare_places tool returns, for each place, the nearest hospital and clinic and one total called facilities_within_radius. Add a new field to each row called hospitals_within_radius: the number of facilities of type hospital within radius_km. Keep every existing field. Add at least one pytest test for the new field, using the made-up data in tests/fixtures, with no internet. Update the README tools table if needed. Run the tests and tell me the final result line. Do not commit.
```

## Why this task

- It is small enough to finish in under 30 minutes.
- It has a clear right answer that tests can check.
- It needs the agent to read existing code, follow existing test style and avoid the internet.

## What "done" means

1. `uv run pytest -q` passes, with more tests than before (19 or more).
2. `compare_places` rows include `hospitals_within_radius`, and every old field is still there.
3. No unrelated files changed.

The reference answer is in `shootout/reference_solution.md`. Don't read it until all agents have run.
