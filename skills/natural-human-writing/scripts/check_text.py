#!/usr/bin/env python3
"""Editing aid for the natural-human-writing skill. Standard library only.

Usage: check_text.py DRAFT [--source ORIGINAL] [--json]

Compares facts in a rewrite with its source and points out stock phrasing and
unusual characters. It does NOT detect whether a person or an AI wrote a text.
Exit status: 0 no fact differences, 1 fact differences to review, 2 bad input.
"""
import argparse
import json
import re
import statistics
import sys
import unicodedata
from collections import Counter

PHRASES = [
    r"additionally", r"moreover", r"furthermore", r"align(?:s|ed|ing)? with",
    r"bolster(?:s|ed|ing)?", r"boasts", r"crucial", r"deep dive",
    r"delv(?:e|es|ed|ing)", r"embark(?:s|ed|ing)?", r"empower(?:s|ed|ing)?",
    r"enhanc(?:e|es|ed|ing)", r"ever-evolving", r"foster(?:s|ed|ing)?",
    r"game[- ]changer", r"garner(?:s|ed|ing)?", r"groundbreaking",
    r"harness(?:es|ed|ing)?", r"holistic", r"interplay",
    r"intrica(?:te|cies)", r"invaluable", r"leverag(?:e|es|ed|ing)",
    r"meticulous(?:ly)?", r"multifaceted", r"pivotal", r"realm", r"robust",
    r"seamless(?:ly)?", r"showcas(?:e|es|ed|ing)", r"streamlin(?:e|es|ed|ing)",
    r"tapestry", r"testament", r"transformative",
    r"underscor(?:e|es|ed|ing)", r"utiliz(?:e|es|ed|ing)", r"vibrant",
    r"plays? an? (?:\w+ )?role", r"serves? as", r"stands? as",
    r"in today's [\w-]+(?: [\w-]+)? (?:world|landscape|age|era)",
    r"it(?:'s| is) (?:worth noting|important to note)", r"not (?:just|only|merely)",
    r"in conclusion", r"at the end of the day", r"let's dive in",
    r"i hope this (?:email |message )?(?:finds you well|helps)",
    r"here(?:'s| is) (?:a|the|your) (?:revised|rewritten|polished) version",
    r"as an ai(?: language)? model",
]
PHRASE_RE = re.compile(r"\b(?:" + "|".join(PHRASES) + r")\b", re.I)
FENCE_RE = re.compile(r"^(```|~~~)[^\n]*\n.*?^\1[ \t]*$", re.M | re.S)
URL_RE = re.compile(r"(?:https?://|www\.)[^\s<>\"')\]]+|\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
NUM_RE = re.compile(r"(?<![\w.])[$€£¥₹৳]?\d+(?:[.,:/-]\d+)*%?")
QUOTE_RE = re.compile(r'"([^"\n]{3,})"')
NAME_RE = re.compile(r"(?<=[a-z] )(?<!Dear )[A-Z][\w'-]*[a-z][\w'-]*")
NUMBER_WORDS = dict(zip(
    "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen "
    "fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy "
    "eighty ninety".split(), list(range(21)) + list(range(30, 100, 10))))
# Zero-width joiner and non-joiner are legitimate in several scripts and emoji.
JOINERS = {"\u200c", "\u200d"}


def straight(text):
    return text.translate(str.maketrans("“”‘’", "\"\"''"))


def facts(text):
    """Return counted fact-like items, each found outside the previous kinds."""
    out = {"code block": Counter(m.group(0) for m in FENCE_RE.finditer(text))}
    rest = straight(FENCE_RE.sub(" ", text))
    out["link or email"] = Counter(u.rstrip(".,;:!?") for u in URL_RE.findall(rest))
    rest = URL_RE.sub(" ", rest)
    out["quotation"] = Counter(q.strip().rstrip(".,") for q in QUOTE_RE.findall(rest))
    out["number"] = Counter(NUM_RE.findall(rest))
    return out


def spelled(text):
    """Count number words, so that "7" and "seven" are treated as the same fact."""
    return Counter(str(NUMBER_WORDS[w]) for w in re.findall(r"[a-z]+", text.lower())
                   if w in NUMBER_WORDS)


def compare(source, draft):
    a, b = facts(source), facts(draft)
    words_a, words_b = spelled(source), spelled(draft)
    # A digit on one side is matched by extra uses of its word on the other.
    a["number"], b["number"] = (a["number"] - (words_b - words_a),
                                b["number"] - (words_a - words_b))
    diffs = []
    for kind in a:
        for change, items in (("missing", a[kind] - b[kind]), ("new", b[kind] - a[kind])):
            diffs += [{"change": change, "kind": kind, "text": t, "count": n}
                      for t, n in items.items()]
    return diffs


def names(source, draft):
    """Capitalized words inside sentences of one text that the other lacks."""
    def missing(a, b):
        known = b.lower()
        return sorted({n for n in NAME_RE.findall(a) if n.lower() not in known})
    source, draft = straight(source), straight(draft)
    return {"missing": missing(source, draft), "new": missing(draft, source)}


def characters(text):
    found = Counter()
    for ch in text:
        cat = unicodedata.category(ch)
        if ch == "\u2014":
            found["em dash"] += 1
        elif cat == "Cf" and ch not in JOINERS:
            found["hidden character U+%04X" % ord(ch)] += 1
        elif ch == "\u00a0":
            found["non-breaking space"] += 1
        elif cat == "So" and ch not in "©®™°℃℉" or 0x2190 <= ord(ch) <= 0x21FF:
            found["symbol %s (U+%04X)" % (ch, ord(ch))] += 1
    return dict(found)


def rhythm(text):
    lengths = [len(s.split()) for s in re.split(r"(?<=[.!?।])[\"')\]]*\s+|\n{2,}", text)
               if s.strip()]
    if len(lengths) < 5:
        return None
    mean = statistics.mean(lengths)
    return {"sentences": len(lengths), "average_words": round(mean, 1),
            "shortest": min(lengths), "longest": max(lengths),
            "very_even": statistics.pstdev(lengths) / mean < 0.25}


def check(draft, source=None):
    prose = FENCE_RE.sub(" ", draft)
    words = len(prose.split())
    hits = Counter(m.group(0).lower() for m in PHRASE_RE.finditer(straight(prose)))
    total = sum(hits.values())
    return {"words": words,
            "fact_differences": compare(source, draft) if source is not None else None,
            "names": names(FENCE_RE.sub(" ", source), prose) if source is not None else None,
            "characters": characters(prose),
            "stock_phrases": dict(hits.most_common()),
            "phrases_clustered": total >= 3 and total / max(words, 1) > 0.01,
            "rhythm": rhythm(prose)}


def show(r):
    print("Words: %d" % r["words"])
    diffs = r["fact_differences"]
    if diffs is None:
        print("Facts: not compared (pass --source to compare)")
    elif not diffs:
        print("Facts: numbers, links, quotations and code blocks match the source")
    else:
        print("Facts to review:")
        for d in diffs:
            text = d["text"] if len(d["text"]) <= 90 else d["text"][:87] + "..."
            print("  %s %s: %s%s" % (d["change"], d["kind"], text.replace("\n", "\\n"),
                                     " (x%d)" % d["count"] if d["count"] > 1 else ""))
    for change, found in (r["names"] or {}).items():
        if found:
            print("Names to review, %s: %s" % (change, ", ".join(found)))
    for label, key in (("Characters to review", "characters"), ("Stock phrases", "stock_phrases")):
        if r[key]:
            print(label + ": " + ", ".join("%s x%d" % kv for kv in r[key].items()))
    if r["phrases_clustered"]:
        print("  These are clustered. Rethink the passage instead of swapping words.")
    if r["rhythm"]:
        x = r["rhythm"]
        print("Sentences: %(sentences)d, average %(average_words)s words, "
              "range %(shortest)d to %(longest)d" % x)
        if x["very_even"]:
            print("  Lengths are very even. Read it aloud and check the rhythm.")
    print("Note: meaning and certainty still need a human or model reread.")


def main():
    p = argparse.ArgumentParser(description="Editing aid. Not an AI detector.")
    p.add_argument("draft")
    p.add_argument("--source", help="original text, to compare facts")
    p.add_argument("--json", action="store_true", help="print JSON")
    a = p.parse_args()
    try:
        texts = [open(f, encoding="utf-8").read() if f else None for f in (a.draft, a.source)]
    except (OSError, UnicodeDecodeError) as e:
        print("Cannot read input: %s" % e, file=sys.stderr)
        return 2
    r = check(*texts)
    print(json.dumps(r, ensure_ascii=False, indent=2)) if a.json else show(r)
    return 1 if r["fact_differences"] else 0


if __name__ == "__main__":
    sys.exit(main())
