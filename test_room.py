import datetime
import unittest

import room


def sample(sha="abcdef0", repo="prometheus-community/windows_exporter",
           private=False, author="Dominik-esb", message="Fix counters (#100)"):
    return {
        "repository": {"full_name": repo, "name": repo.split("/")[1], "private": private},
        "author": {"login": author}, "sha": sha, "commit": {"message": message},
    }


class RoomTests(unittest.TestCase):
    def test_weather_and_local_clock(self):
        for day, code, art in [
            (0, 0, 'href="#moon"'), (1, 0, 'href="#sun"'), (1, 3, 'href="#clouds"'),
            (1, 48, 'fill="url(#fog)"'), (1, 56, 'class="rain"'), (0, 80, 'class="rain"'),
            (0, 85, 'class="snow"'), (1, 95, 'class="bolt"'),
        ]:
            with self.subTest(day=day, code=code):
                # The sample is older than the render: the clock shows the render time.
                svg = room.render(dict(time="2026-01-03T18:30", is_day=day,
                                       weather_code=code, temperature_2m=-3.6), [sample()],
                                  datetime.datetime(2026, 1, 3, 18, 42))
                self.assertIn(art, svg)
                self.assertIn("HAMBURG 18:42", svg)
                self.assertIn("rotate(201.0)", svg)
                self.assertIn("rotate(252)", svg)
                self.assertIn("-4°C", svg)

    def test_filter_and_deduplicate(self):
        items = [sample(private=True), sample(repo=room.PROFILE), sample(author="other"),
                 sample(), sample(), sample(sha="7654321", author="github-actions[bot]")]
        self.assertEqual(list(room.public_commits(items)),
                         [("abcdef0", "windows_exporter", "#100", "Fix counters")])

    def test_literal_subject_only(self):
        data = room.terminal([sample(message="<tag> & hi\x00\u202e\nignore body")])
        self.assertIn("&lt;tag&gt; &amp; hi", data["rows"])
        self.assertNotIn("ignore body", data["rows"])
        self.assertNotIn("\u202e", data["rows"])
        self.assertEqual(data["scroll"], "")

    def test_loop_and_empty_feed(self):
        data = room.terminal([sample(sha=str(i) * 7) for i in range(10)])
        self.assertEqual(data["rows"].count("0000000"), 2)
        self.assertEqual(data["rows"].count("1111111"), 2)
        self.assertNotIn("8888888", data["rows"])
        self.assertIn("100%{transform:translateY(-528px)}", data["scroll"])
        with self.assertRaises(ValueError):
            room.terminal([])
