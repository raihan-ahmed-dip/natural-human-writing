import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills/natural-human-writing/scripts/check_text.py"
sys.path.insert(0, str(SCRIPT.parent))
import check_text as c  # noqa: E402


def changes(a, b):
    return {(d["change"], d["kind"], d["text"]) for d in c.compare(a, b)}


class Facts(unittest.TestCase):
    def test_same_facts_in_new_words(self):
        self.assertEqual(changes("It opened in 2011, with 42 plots.", "There are 42 plots. It dates from 2011."), set())

    def test_changed_number(self):
        self.assertEqual(changes("Take 2.5 mg", "Take 25 mg"), {("missing", "number", "2.5"), ("new", "number", "25")})

    def test_lost_percent_and_currency(self):
        self.assertIn(("missing", "number", "$1,200"), changes("Pay $1,200", "Pay 1,200"))
        self.assertIn(("missing", "number", "5%"), changes("up 5%", "up 5"))

    def test_link_punctuation_ignored(self):
        self.assertEqual(changes("See https://example.com/a.", "Go to https://example.com/a for more"), set())

    def test_quote_style_ignored_but_words_kept(self):
        self.assertEqual(changes("He said \u201cwe will go\u201d", 'He said "we will go."'), set())
        self.assertTrue(changes('"we will go"', '"we shall go"'))

    def test_code_block_change(self):
        self.assertTrue(changes("```\nx = 1\n```", "```\nx  = 1\n```"))


    def test_number_words_match_digits(self):
        self.assertEqual(changes("took 7 months", "Seven months"), set())
        self.assertEqual(changes("from five hours to one", "from 5 hours to 1"), set())
        self.assertTrue(changes("took 7 months", "took six months"))

    def test_names(self):
        self.assertEqual(c.names("Ask Maria in Leeds.", "Ask Mario in Leeds."), {"missing": ["Maria"], "new": ["Mario"]})


class Style(unittest.TestCase):
    def test_hidden_and_decorative(self):
        found = c.characters("a\u200bb \u2014 \U0001F680 \u2192")
        self.assertEqual(len(found), 4)

    def test_joiners_and_units_allowed(self):
        self.assertEqual(c.characters("\u0995\u09cd\u200d\u09af 20\u00b0C \u00a9 $5"), {})

    def test_cluster(self):
        self.assertTrue(c.check("This pivotal, robust and seamless tool.")["phrases_clustered"])
        self.assertFalse(c.check("Sleep is crucial.")["phrases_clustered"])

    def test_code_is_not_style_checked(self):
        self.assertEqual(c.check("```\nrobust \u2192\n```")["characters"], {})


class CommandLine(unittest.TestCase):
    def run_it(self, draft, source):
        with tempfile.TemporaryDirectory() as d:
            a, b = Path(d, "a"), Path(d, "b")
            a.write_text(draft, encoding="utf-8")
            b.write_text(source, encoding="utf-8")
            return subprocess.run([sys.executable, str(SCRIPT), str(a), "--source", str(b)], capture_output=True).returncode

    def test_exit_codes(self):
        self.assertEqual(self.run_it("7 cats", "7 dogs"), 0)
        self.assertEqual(self.run_it("8 cats", "7 cats"), 1)
        self.assertEqual(subprocess.run([sys.executable, str(SCRIPT), "/no/such"], capture_output=True).returncode, 2)


if __name__ == "__main__":
    unittest.main()
