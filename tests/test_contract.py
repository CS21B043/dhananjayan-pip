import unittest

from dhananjayan import __version__, _card, experience, profile, projects, writing
from dhananjayan._archive import load


class ArchiveContractTests(unittest.TestCase):
    def test_profile_has_stable_identity(self):
        self.assertEqual(profile.summary()["id"], "dhananjayan-sudhakar")
        self.assertEqual(profile.summary()["links"]["website"], "https://dhananjayan.com")

    def test_experience_is_newest_first_with_one_current_role(self):
        starts = [item["start"] for item in experience.all()]
        self.assertEqual(starts, sorted(starts, reverse=True))
        self.assertEqual(experience.current()["id"], "zscaler")
        self.assertEqual(sum(item["end"] is None for item in experience.all()), 1)

    def test_featured_projects_have_unique_ids(self):
        identifiers = [project["id"] for project in projects.featured()]
        self.assertEqual(len(identifiers), len(set(identifiers)))
        self.assertIn("mini-mcp", identifiers)

    def test_writing_is_reverse_chronological(self):
        dates = [item["date"] for item in writing.list()]
        self.assertEqual(dates, sorted(dates, reverse=True))

    def test_lookup_is_non_throwing(self):
        self.assertIsNone(projects.get("missing"))
        self.assertIsNone(writing.read("missing"))
        self.assertIsNone(experience.get("missing"))

    def test_card_mentions_name_role_and_site(self):
        text = _card.card(load())
        for needle in ("Dhananjayan Sudhakar", "Senior SDE @ Zscaler", "dhananjayan.com"):
            self.assertIn(needle, text)

    def test_card_fits_a_terminal(self):
        for line in _card.card(load()).splitlines():
            self.assertLessEqual(len(line), 72, line)

    def test_1_0_imports_still_work(self):
        from dhananjayan.blog import AIzero2hero
        import dhananjayan.about, dhananjayan.cv, dhananjayan.resume  # noqa: F401

        self.assertTrue(AIzero2hero.day1().startswith("TLDR:"))

    def test_version(self):
        self.assertEqual(__version__, "1.1.1")


if __name__ == "__main__":
    unittest.main()
