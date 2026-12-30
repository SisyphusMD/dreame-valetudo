"""packaging/README.md lists every secret the workflows use, once, and none they do not."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_the_secrets_table_matches_the_workflows() -> None:
    used: dict[str, set[str]] = {}
    for directory in (ROOT / ".forgejo" / "workflows", ROOT / ".github" / "workflows"):
        for path in [*directory.glob("*.yml"), *directory.glob("*.yaml")]:
            for name in re.findall(r"secrets\.([A-Z0-9_]+)", path.read_text(encoding="utf-8")):
                used.setdefault(name, set()).add(path.stem)
    used.pop("GITHUB_TOKEN", None)  # the job's own token, not one to set

    readme = (ROOT / "packaging" / "README.md").read_text(encoding="utf-8")
    section = readme.split("\n## Secrets\n", 1)[1].split("\n## ", 1)[0]
    rows = [line.split("|") for line in section.splitlines() if line.startswith("| `")]
    listed = [name for row in rows for name in re.findall(r"`([A-Z0-9_]+)`", row[1])]
    assert len(set(listed)) == len(listed), "a secret is listed twice"
    assert not set(used) - set(listed), "a workflow uses a secret that the table lacks"
    assert not set(listed) - set(used), "the table lists a secret that no workflow uses"

    # The first table has a "Used by" column. The signing table after it names its one workflow above.
    header = "| Secret | Used by | What it is |\n"
    first = section.split(header, 1)[1].split("\n\n", 1)[0]
    for row in [line.split("|") for line in first.splitlines() if line.startswith("| `")]:
        for name in re.findall(r"`([A-Z0-9_]+)`", row[1]):
            assert set(re.findall(r"`([a-z0-9-]+)`", row[2])) == used[name], f"{name}: Used by is wrong"
