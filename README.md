# Natural Human Writing: a Claude skill

A skill for Claude that writes new text, or rewrites text you already have, so it reads as if a careful person wrote it. It removes stock AI phrasing, suits the tone to the reader, and keeps your facts as they were.

## Example

**Before**

> I hope this email finds you well. I am writing to reach out regarding invoice INV-2207, dated 3 March 2026, for the amount of $1,480.50, which remains outstanding. It would be greatly appreciated if you could kindly facilitate the payment at your earliest convenience. Additionally, please do not hesitate to leverage our support email, billing@example.com, should you require any assistance whatsoever.

**After**

> Hello,
>
> Invoice INV-2207, dated 3 March 2026, is still unpaid. The amount due is $1,480.50. Could you please arrange payment as soon as you can?
>
> If there's a problem with the invoice, write to billing@example.com and we'll help.
>
> Thank you

There are more in [tests/samples](tests/samples).

## What it does

- **Creates and rewrites** emails, articles, essays, posts, bios, cover letters, reports and product copy.
- **Offers 12 tones:** professional, friendly, casual, formal, academic, persuasive, journalistic, storytelling, instructional, empathetic, confident and witty. It can also follow a sample of your own writing.
- **Protects facts.** Claude is told to keep names, numbers, dates, links, quotations and levels of certainty, and never to invent a detail or a personal story.
- **Leaves specialized text alone.** Legal clauses, medical instructions, engineering specifications and code keep their wording and format. In a mixed document, only the ordinary prose is rewritten.
- **Keeps the page clean.** Correct grammar and spelling, with no emoji or decorative symbols unless they are needed.

## Install

### From Anthropic's plugin directory

In a recent version of Claude Code:

```
/plugin install natural-human-writing@anthropic-plugin-directory
```

It is also listed for the Claude apps and Cowork: look for "Natural Human Writing" in the plugin directory. This edition has the same writing instructions without the optional checker script. The options below include the checker.

### Claude app (web or desktop)

1. Download `natural-human-writing.zip` from the [latest release](https://github.com/raihan-ahmed-dip/natural-human-writing/releases/latest). Do not unzip it.
2. Turn on code execution under **Settings > Capabilities**, if it is off.
3. Upload the ZIP. Depending on your version of the app, go to **Plugins > Add > Upload plugin**, or to **Customize > Skills > + > Create skill > Upload a skill**.

Anthropic's [help page](https://support.claude.com/en/articles/12512180-use-skills-in-claude) has the current menu names.

### Claude Code, as a plugin

```
/plugin marketplace add raihan-ahmed-dip/natural-human-writing
/plugin install natural-human-writing@natural-human-writing
```

### One command, for Claude Code

This uses the third-party [skills](https://www.npmjs.com/package/skills) installer and needs Node.js.

```bash
npx skills add raihan-ahmed-dip/natural-human-writing -g -a claude-code
```

### Claude Code, by hand

```bash
git clone https://github.com/raihan-ahmed-dip/natural-human-writing.git
mkdir -p ~/.claude/skills
cp -r natural-human-writing/skills/natural-human-writing ~/.claude/skills/
```

The skill follows the open [Agent Skills format](https://agentskills.io/specification), so other tools that support the format should be able to load the same folder. It has been written for Claude.

## Use

Ask in your own words. Claude picks up the skill when the request fits, or you can name it.

- "Rewrite this so it sounds natural: ..."
- "This sounds like ChatGPT. Fix it, keep it formal."
- "Write a friendly email telling customers we close on 24 December."
- "Give me professional and casual versions of this update."
- "Here are two posts I wrote. Write the next one in my style."
- "Polish this lease email, but don't touch the clause."

You will get better results if you say who will read it, which tone you want, and any real details worth including.

## The checker

The skill includes a small Python script (3.8 or later, nothing to install) that compares a rewrite with its source. Claude can run it, and so can you:

```bash
python3 skills/natural-human-writing/scripts/check_text.py draft.txt --source original.txt
```

It lists numbers, links, quotations, names and code blocks that are missing or new, unusual characters, and clusters of stock phrases. It runs on your computer and sends nothing anywhere. It can miss names and cannot check meaning, so read the result yourself. The phrase list is English only.

## What it does not promise

**It cannot guarantee that an AI detector will pass the text.** Nobody can. Detectors disagree with each other, change over time and make mistakes in both directions, including flagging writing by real people. The aim here is writing that is good and natural. The [research notes](docs/research.md) explain the evidence.

In a small check, two public detectors gave opposite answers about the same rewrite: one said 19% AI and the other said 100%. See the [test results](docs/testing.md). The skill does not use tricks such as hidden characters or deliberate mistakes.

If your school, publisher, employer or local law requires you to disclose AI help, that still applies. Have a qualified person review legal, medical, engineering or safety text.

## What's in the repository

```
skills/natural-human-writing/
  SKILL.md                         the main instructions
  references/ai-patterns.md        patterns to remove, and when to keep them
  references/tones.md              tone guide and matching a writing sample
  references/specialized-text.md   what must stay unchanged
  scripts/check_text.py            the checker
docs/research.md                   sources and how they shaped the rules
docs/testing.md                    what was tested, and the results
tests/                             checker tests and before/after samples
directory-edition/                 text-only copy for Anthropic's plugin directory
tools/                             the script that builds that copy
```

Run the tests with:

```bash
python3 -m unittest discover -s tests
```

## Privacy and help

The skill is a set of text instructions and one script that runs where Claude runs it. The copy made for Anthropic's plugin directory has no script. The skill works on the text you give Claude, including any names or contact details in it. It collects and stores nothing, and contacts no outside service. Your text is handled by Claude under your own Claude account.

- **Claude doesn't use the skill:** name it in your request, such as "use natural-human-writing", and check that it is turned on.
- **The upload fails:** use the ZIP from the release page, not GitHub's "Source code" download.
- **Anything else:** [open an issue](https://github.com/raihan-ahmed-dip/natural-human-writing/issues). Leave private text out of it.

## Contributing

Suggestions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md), and [CHANGELOG.md](CHANGELOG.md) for the version history.

## License

[MIT](LICENSE). You can use, change and share it, including commercially, as long as you keep the licence notice.
