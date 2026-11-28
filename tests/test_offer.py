"""Acceptance checks for ticket 01: the one-page offer a Buyer opens from a reply."""

import re
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OFFER = ROOT / "offer" / "index.html"
DEPLOY = ROOT / "offer" / "DEPLOY.md"

IGNORED_TAGS = ("script", "style")


def read_offer():
    """Return the offer page text, failing clearly if the file is missing."""
    if not OFFER.is_file():
        raise AssertionError(f"one-page offer is missing: {OFFER}")
    return OFFER.read_text(encoding="utf-8")


class _VisibleText(HTMLParser):
    """Extract text a Buyer sees, ignoring markup and style/script blocks."""

    def __init__(self):
        super().__init__()
        self.parts = []
        self.ignored_depth = 0

    def handle_starttag(self, tag, attrs):
        if tag in IGNORED_TAGS:
            self.ignored_depth += 1

    def handle_endtag(self, tag):
        if tag in IGNORED_TAGS and self.ignored_depth:
            self.ignored_depth -= 1

    def handle_data(self, data):
        if not self.ignored_depth:
            self.parts.append(data)


class OnePageOfferTest(unittest.TestCase):
    def page_text(self):
        parser = _VisibleText()
        parser.feed(read_offer())
        return " ".join(" ".join(parser.parts).split())

    def assertPageSays(self, phrase):
        self.assertIn(phrase.lower(), self.page_text().lower())

    def test_page_names_the_deliverable(self):
        self.assertPageSays("completed questionnaire response")
        self.assertPageSays("reusable answer library")

    def test_page_states_price_tiers(self):
        self.assertPageSays("$750")
        self.assertPageSays("first five customers")
        self.assertPageSays("$1,500")

    def test_page_states_scope(self):
        self.assertPageSays("one questionnaire")
        self.assertPageSays("150 questions")
        self.assertPageSays("reusable answer library")

    def test_page_does_not_promise_written_policies(self):
        self.assertNotIn("written policies", self.page_text().lower())

    def test_page_says_buyer_approves_and_submits(self):
        self.assertPageSays("you approve")
        self.assertPageSays("you submit")

    def test_page_offers_no_compliance_guarantee(self):
        self.assertPageSays("no compliance, certification, or approval guarantee")

    def test_page_invoices_after_approval(self):
        self.assertRegex(self.page_text(), r"\binvoice\b")
        self.assertPageSays("after you approve")

    def test_page_is_self_contained(self):
        html = read_offer()
        self.assertIn("<title>", html)
        self.assertIsNone(
            re.search(r'(?:src|href)\s*=\s*["\'](?:https?:)?//', html),
            "the page must not depend on external assets",
        )

    def test_deploy_note_states_publication_requirement(self):
        self.assertTrue(DEPLOY.is_file(), f"deployment note is missing: {DEPLOY}")
        text = DEPLOY.read_text(encoding="utf-8").lower()
        self.assertIn("public url", text)
        self.assertIn("linked from", text)
        self.assertIn("hosting provider", text)
        self.assertIn("user decision", text)


if __name__ == "__main__":
    unittest.main()
