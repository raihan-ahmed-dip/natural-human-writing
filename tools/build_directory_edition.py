"""Build directory-edition/, the text-only copy for Anthropic's plugin directory.

The directory accepts scripts only from Verified organizations, so this copy
has no checker and asks Claude to compare the facts by hand instead. Edit the
main skill, then run:

    python3 tools/build_directory_edition.py
"""

import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = "natural-human-writing"
REPO = "https://github.com/raihan-ahmed-dip/natural-human-writing"

START = "If you can run Python, run the bundled checker"
END = "## 6. Deliver"
BY_HAND = """For a rewrite longer than a few paragraphs or with many figures, compare the two versions line by line. List the numbers, dates, links, quotations and names in the source, find each one in the draft, then go through the draft the same way for anything new. Code blocks must match exactly.

"""

README = f"""# Natural Human Writing

A skill for Claude that writes new text, or rewrites text you already have, so it reads as if a careful person wrote it. It removes stock AI phrasing, suits the tone to the reader, and keeps your facts as they were.

## Use

Ask in your own words, or name the skill.

- "Rewrite this so it sounds natural: ..."
- "This sounds like ChatGPT. Fix it, keep it formal."
- "Write a friendly email telling customers we close on 24 December."
- "Polish this lease email, but don't touch the clause."

It offers 12 tones and can follow a sample of your own writing. Legal, medical, engineering and code content keeps its wording and format.

## What it does not promise

It cannot guarantee that an AI detector will pass the text. Detectors disagree with each other and make mistakes in both directions. If your school, publisher, employer or local law requires you to disclose AI help, that still applies. Have a qualified person review legal, medical, engineering or safety text.

## Privacy and help

The plugin contains only text instructions. It collects nothing and contacts no outside service. Your text is handled by Claude under your own Claude account.

For help, [open an issue]({REPO}/issues). Leave private text out of it.

This is the text-only edition. The [full repository]({REPO}) has the research notes, the test results and an optional checker.

## License

MIT. See [LICENSE](LICENSE).
"""


def build(out):
    """Write the edition to the folder out, which must not exist."""
    skill = Path("skills") / NAME
    shutil.copytree(ROOT / skill / "references", out / skill / "references",
                    ignore=shutil.ignore_patterns(".*"))
    text = (ROOT / skill / "SKILL.md").read_text(encoding="utf-8")
    if text.count(START) != 1 or text.count(END) != 1:
        sys.exit("SKILL.md changed: update START and END in this script")
    text = text[:text.index(START)] + BY_HAND + text[text.index(END):]
    (out / skill / "SKILL.md").write_text(text, encoding="utf-8")

    (out / ".claude-plugin").mkdir()
    for name in ("plugin.json", "icon.png"):
        shutil.copy(ROOT / ".claude-plugin" / name, out / ".claude-plugin" / name)
    json.loads((out / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    shutil.copy(ROOT / "LICENSE", out / "LICENSE")
    (out / "README.md").write_text(README, encoding="utf-8")


if __name__ == "__main__":
    target = ROOT / "directory-edition"
    if target.exists():
        shutil.rmtree(target)
    build(target)
    print(f"Built {target}")
