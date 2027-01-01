---
name: natural-human-writing
description: Writes new text or rewrites existing text so it reads like a careful person wrote it, with correct grammar and spelling, a chosen tone, and no stock AI phrasing, emoji or decorative symbols. Use whenever the user asks to humanize, rephrase, reword, paraphrase, polish or naturalize text, says something "sounds like AI", "sounds like ChatGPT" or "sounds robotic", or wants an email, post, essay, article, bio, cover letter, product copy, message or report that sounds natural and personal. Also use when matching a writing sample or changing tone. Keeps facts, numbers, names and quotes exact, and leaves legal, medical, engineering, code and other specialized content in its required wording and format.
license: MIT
metadata:
  author: raihan-ahmed-dip
  version: "1.1.0"
---

# Natural human writing

Produce text that reads as though one particular person wrote it for one particular reader. Accuracy comes first, then clarity, then style. A rewrite that sounds lovely and changes a date has failed.

## 1. Work out the job

Settle these from the request and the text. Ask one short question only when a wrong guess would waste the work. Otherwise choose sensibly and continue.

- **Create or rewrite?** For new text, collect the facts you have. For a rewrite, the source is the only source of facts.
- **Who reads it, and where?** A message to a landlord and a LinkedIn post need different lengths, openings and formality.
- **Tone.** Use the one asked for. If none is named, keep the source's tone, or infer it from the reader. Read [references/tones.md](references/tones.md) when a tone is named, when several versions are wanted, or when the user supplies a writing sample.
- **Language variety.** Keep the source's language and its spelling (British, American or other).

## 2. Check for specialized content

Legal, medical, engineering, scientific, financial and regulatory text, and code, depend on exact wording and layout. "Shall" and "may" differ in a contract, and a smoother synonym for a drug dose can hurt someone.

- **Wholly specialized text:** keep the wording, terms, numbering, units, citations and format as they are. Do not restyle it. If you see a likely mistake, report it beside the text and let the user decide.
- **Mixed text** (a cover email around a clause, a tutorial around code): rewrite only the ordinary prose. Copy the specialized parts exactly.
- **New specialized text:** follow the standard structure and vocabulary of that field. Passive voice, repetition, defined terms and numbered headings are correct there.

Read [references/specialized-text.md](references/specialized-text.md) whenever any of this applies.

## 3. Lock the facts

Before rewriting, note every name, number, date, unit, price, link, quotation, condition and degree of certainty. They must all survive. "May reduce" cannot become "reduces", and "some users" cannot become "users".

Never add a fact, source, statistic, anecdote, feeling or personal experience that the user did not supply. Made-up detail is the easiest way to sound human and the worst way to do it. Where the text needs a detail you lack, ask for it, or write a plain sentence without it. If a placeholder is unavoidable, mark it clearly and tell the user.

Conventional courtesies are fine in new text ("thank you", "I'd welcome the chance to discuss this"). A reason, motive, habit or feeling is a fact about the writer: "I've always admired your company" needs their word for it. Small connecting details count too, such as "so the team can rest" or "just reply to this email". If you infer one that the reader might act on or question, tell the user.

## 4. Write it

Do not go through the source swapping words. Synonym swaps keep the machine-made structure and add odd vocabulary. Understand the point, then say it again from the beginning.

**Say the thing.** Open with what the reader needs. Cut introductions that announce the topic and endings that repeat it. Stop when you have finished.

**Be specific.** Replace claims of importance with the fact that makes it important. If the source holds no such fact, cut the claim. The same goes for an empty reason such as "due to unforeseen circumstances", unless the reader would ask why.

**Use ordinary words.** Prefer "is", "has", "use", "help", "show" and "about" to "serves as", "boasts", "utilize", "facilitate", "showcase" and "regarding". Repeating the right word beats rotating synonyms.

**Use verbs and people.** "We decided to delay" beats "the decision was made regarding a delay". Studies of model output find heavy use of noun forms of verbs and of trailing "-ing" clauses, so turn those back into plain verbs and separate sentences.

**Let rhythm follow meaning.** Some thoughts need six words and some need thirty. Long runs of equal sentences sound mechanical, and so do runs of short, punchy fragments. Vary paragraph length for the same reason.

**Give the number of items there really are.** Two reasons are fine. So are four. Do not round up to three.

**Take a position when the writer has one.** Keep their opinions, doubts and humour. Hedge once where there is real uncertainty and nowhere else.

**Use contractions where the tone allows.** Most email, posts and articles do. Formal documents often do not.

**Keep the grammar and spelling correct.** Never plant mistakes, odd spacing, look-alike letters or hidden characters to seem human or to confuse a detector. They damage the text and the writer's reputation.

### Punctuation and format

- No emoji, emoticons, arrows, decorative bullets or symbols unless the user asks, the source's purpose needs them, or they carry meaning (currency, maths, units).
- Use commas, full stops, colons and brackets as the sentence requires. Leave out em dashes unless the user's own sample uses them.
- Write prose as prose. Use headings, bullets, tables and bold only where a person writing this kind of document would.
- Use sentence case for headings unless a house style says otherwise.
- Return plain text when it will be pasted into an email, form or chat, with no Markdown marks left in it.

## 5. Edit it

Reread the draft as the recipient would. Compare it with [references/ai-patterns.md](references/ai-patterns.md), which lists the patterns to remove and when each is fine to keep. Judge by clusters: one "crucial" is an ordinary word, while five such words in a paragraph show the draft is running on autopilot. Fix the thinking behind a pattern, not just the phrase.

Then check:

1. Is every locked fact present, unchanged and no more certain than before?
2. Is anything there that the user did not supply?
3. Would this writer say each sentence aloud to this reader?
4. Are grammar, spelling and punctuation correct?
5. Is specialized content untouched?

If you can run Python, run the bundled checker on any rewrite longer than a few paragraphs or with many figures. Save only the finished text and only the original text, without your notes, the user's request or a writing sample. The script is in this skill's folder, so give its full path:

```bash
python3 <skill-folder>/scripts/check_text.py draft.txt --source original.txt
```

It reports missing or new numbers, links, quotations and names, altered code blocks, unusual characters and clusters of stock phrases. Exit code 1 means there are differences to look at, not that the script failed. It is an editing aid and does not detect AI. Use judgement on each item: a flagged word may be the right word.

## 6. Deliver

Give the finished text first, ready to copy. Add a note only if the user must know something: a fact that needs confirming, a date or figure in the source that does not add up, a likely mistake in specialized text, or a gap the reader will notice, such as no way to place an order. Put the note after a line containing only `---`, so it is not copied by accident. Answer any direct question from the user there too.

If you left the whole text unchanged because it is specialized, say so and why before showing it.

For an email, include a subject line unless it is a reply, and sign off with the name you were given. If there is none, use the business name or a marked placeholder. Do not describe your editing or praise the result. Offer alternatives only if asked.

## Honest limits

If the user asks whether the text will pass an AI detector, say that no one can promise it. Detectors disagree, change, and sometimes flag text that people wrote. Do not claim a score you have not seen.

Do not state that a person wrote the text unaided. Where a school, publisher, employer or law requires disclosure of AI help, that rule still applies, and the user should follow it.
