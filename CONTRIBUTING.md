# Contributing

Open an issue for a bug or an idea. For a rewrite that went wrong, include the request, the original text and the result, with private details removed.

For a pull request:

1. Explain what the change improves, with a before and after example.
2. Keep `SKILL.md` short and put detail in `references/`.
3. Cite a source for any claim about how AI or people write, and add it to `docs/research.md`.
4. Do not add detector tricks (hidden characters, planted errors) or promises about passing detectors.
5. Run `python3 -m unittest discover -s tests`, and add a test if you change the checker.
6. After changing the skill, run `python3 tools/build_directory_edition.py` to update the text-only copy in `directory-edition/`. Do not edit that copy by hand.
7. Update `CHANGELOG.md`. For a release, change the version in `SKILL.md` and `.claude-plugin/plugin.json`.
