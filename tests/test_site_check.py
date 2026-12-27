import datetime, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import site_check as s


class SiteCheck(unittest.TestCase):
    def test_only_gone_pages_count_as_broken(self):
        self.assertEqual([s.classify(c) for c in (200, 404, 410, 403, 429, 503)],
                         ["ok", "broken", "broken", "look", "look", "look"])

    def test_collect_skips_own_and_share_links(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "en" / "index.html"
            p.parent.mkdir()
            p.write_text('<a href="https://a.gov.sa/x?a=1&amp;b=2#t">a</a><a href="https://iqamly.com/">b</a>'
                         '<a class="w" href="https://wa.me/?text=1">c</a>')
            self.assertEqual(s.collect(Path(d)), {"https://a.gov.sa/x?a=1&b=2": ["/en/"]})

    def test_old_guides(self):
        g = lambda slug, day: {"slug": slug, "title": slug, "last_checked": day}
        rows = s.old_guides([("en", g("old", "2026-01-01")), ("bn", g("old", "2026-01-01")),
                             ("en", g("edge", "2026-01-31")), ("en", g("none", ""))], datetime.date(2026, 4, 1))
        self.assertEqual([(r[0], r[1], r[3]) for r in rows], [(9999, "none", ["en"]), (90, "old", ["bn", "en"])])


if __name__ == "__main__":
    unittest.main()
