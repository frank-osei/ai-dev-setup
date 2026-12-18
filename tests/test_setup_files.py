"""Check the setup files are well formed, so a typo never ships."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def frontmatter(path: Path) -> dict:
    """Read the simple key: value lines between the two --- lines at the top."""
    lines = path.read_text(encoding="utf-8").splitlines()
    assert lines[0] == "---", f"{path} must start with ---"
    end = lines.index("---", 1)
    fields = {}
    for line in lines[1:end]:
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip()
    return fields


def test_settings_json_is_valid():
    settings = json.loads((ROOT / ".claude" / "settings.json").read_text(encoding="utf-8"))
    assert "PreToolUse" in settings["hooks"]
    assert "PostToolUse" in settings["hooks"]


def test_every_skill_has_a_description():
    skills = list((ROOT / ".claude" / "skills").glob("*/SKILL.md"))
    assert len(skills) >= 4
    for skill in skills:
        assert frontmatter(skill).get("description"), f"{skill} has no description"


def test_every_agent_has_name_and_description():
    agents = list((ROOT / ".claude" / "agents").glob("*.md"))
    assert len(agents) >= 2
    for agent in agents:
        fields = frontmatter(agent)
        assert fields.get("name") == agent.stem
        assert fields.get("description")


def test_results_csv_has_the_right_columns():
    header = (ROOT / "shootout" / "results.csv").read_text(encoding="utf-8").splitlines()[0]
    assert header.split(",")[:3] == ["agent", "model", "minutes"]
