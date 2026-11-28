"""Acceptance checks for ticket 01: the one-page offer a Buyer opens from a reply."""

import re
import unittest
from html.parser import HTMLParser
from pathlib import Path

OFFER = Path(__file__).resolve().parents[1] / "offer" / "index.html"


class _VisibleText(HTMLParser):
    """Extract text a Buyer sees, ignoring markup and style/script blocks."""

    def __init__(self):
        super().__init__()
        self.parts = []
        self.ignored = 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.ignored += 1

    def handle_endtag(self, tag):
        if tag in ("script", "style") and self.ignored:
            self.ignored -= 1

    def handle_data(self, data):
        if not self.ignored:
            self.parts.append(data)


class OnePageOfferTest(unittest.TestCase):
    def page_text(self):
        self.assertTrue(OFFER.is_file(), f"one-page offer is missing: {OFFER}")
        parser = _VisibleText()
        parser.feed(OFFER.read_text(encoding="utf-8"))
        return " ".join(" ".join(parser.parts).split())

    def assertPageSays(self, phrase):
        self.assertIn(phrase.lower(), self.page_text().lower())

    def test_page_names_the_deliverable(self):
        self.assertPageSays("completed questionnaire response")
        self.assertPageSays("reusable answer library")

    def test_page_states_price_for_first_customers(self):
        self.assertPageSays("$750")
        self.assertPageSays("first customers")

    def test_page_says_buyer_approves_and_submits(self):
        self.assertPageSays("you approve")
        self.assertPageSays("you submit")

    def test_page_offers_no_compliance_guarantee(self):
        self.assertPageSays("no compliance, certification, or approval guarantee")

    def test_page_invoices_after_approval(self):
        self.assertPageSays("invoice")
        self.assertPageSays("after you approve")

    def test_page_is_a_self_contained_linkable_file(self):
        self.assertTrue(OFFER.is_file(), f"one-page offer is missing: {OFFER}")
        html = OFFER.read_text(encoding="utf-8")
        self.assertIn("<title>", html)
        self.assertIsNone(
            re.search(r'(?:src|href)\s*=\s*["\'](?:https?:)?//', html),
            "the page must not depend on external assets so it can be linked on its own",
        )


if __name__ == "__main__":
    unittest.main()
