# SPDX-License-Identifier: Apache-2.0
"""Offline structural checks for the curated directory; Python 3 standard library only."""
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parents[1]
text = (root / "README.md").read_text()
assert not re.search(r"^(<<<<<<<|=======|>>>>>>>)", text, re.M), "Unresolved merge conflict"
rows = [line for line in text.splitlines() if line.startswith("| [")]
expected = int(re.search(r"\*\*(\d+) curated projects and resources\.\*\*", text)[1])
assert len(rows) == expected, f"Update the project count: {len(rows)} entries, header says {expected}"
names, sources = [], []
for row in rows:
    cells = row.split("|")[1:-1]
    assert len(cells) == 3 and all(cell.strip() for cell in cells), f"Expected three nonempty columns: {row}"
    match = re.fullmatch(r" \[([^]]+)\]\((https://[^ )]+)\) ", cells[0])
    assert match, f"Use an HTTPS official project link: {cells[0]}"
    names.append(match[1].casefold())
    sources.append(match[2].rstrip("/").casefold())
    assert "https://" in cells[2], f"Link artifact/license evidence: {match[1]}"
assert len(names) == len(set(names)), "Duplicate project names"
assert len(sources) == len(set(sources)), "Duplicate primary project links"
assert "CONTRIBUTING.md" in text, "Link the contribution guide"
for match in re.finditer(r"\]\((?!https?://|#)([^ )]+)\)", text):
    assert (root / match[1].split("#")[0]).exists(), f"Missing local link: {match[1]}"
for file in ["LICENSE", "LICENSE-APACHE", "LICENSING.md", "CONTRIBUTING.md", ".github/pull_request_template.md", ".github/ISSUE_TEMPLATE/suggest-resource.yml", ".github/ISSUE_TEMPLATE/correction.yml"]:
    assert (root / file).is_file(), f"Missing community file: {file}"
assert not (root / ".github/workflows").exists(), "Use local validation; no GitHub Actions workflows"
subprocess.run(["git", "diff", "--check"], cwd=root, check=True)
print(f"Verified {len(rows)} unique entries, table columns, local links and contribution files.")
