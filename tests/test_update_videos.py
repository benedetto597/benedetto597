"""Tests for scripts/update_videos.py. No network: the feed comes from tests/fixtures.

Usage: python -m unittest discover -s tests
"""

import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import update_videos as uv  # noqa: E402

FEED = (Path(__file__).parent / "fixtures" / "feed.xml").read_bytes()
EMPTY_FEED = b'<feed xmlns="http://www.w3.org/2005/Atom"><title>Canal de ejemplo</title></feed>'
README = f"# Perfil\n\n{uv.START}\nbloque viejo\n{uv.END}\n\nPie.\n"
ESCAPED_TITLE = "&quot;SELECT *&quot; &amp; &lt;b&gt; no es &#x27;magia&#x27; | [C#10](x) `_ok_`"


def cell(url: str, video_id: str, label: str) -> str:
    return (
        f'<a href="https://www.youtube.com/{url}" title="{label}">'
        f'<img src="https://i.ytimg.com/vi/{video_id}/mqdefault.jpg" width="32%" alt="{label}"></a>'
    )


class UpdateVideosTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.readme = Path(folder.name) / "README.md"

    def run_main(self, feed, readme=README):
        self.readme.write_text(readme, encoding="utf-8", newline="\n")
        with (
            mock.patch.object(uv, "README", self.readme),
            mock.patch.object(uv, "fetch_feed", return_value=feed),
            mock.patch.object(sys, "argv", ["update_videos.py"]),
            mock.patch("builtins.print"),
        ):
            return uv.main()

    def assert_untouched(self, readme=README):
        self.assertEqual(self.readme.read_bytes(), readme.encode("utf-8"))

    def test_normal_feed_rewrites_only_the_block(self):
        self.assertEqual(self.run_main(FEED), 0)
        block = "\n".join(
            [
                cell("shorts/fakeVideo01", "fakeVideo01", "Qué es una API"),
                cell("watch?v=fakeVideo02", "fakeVideo02", ESCAPED_TITLE),
                cell("shorts/fakeVideo03", "fakeVideo03", "BSCode video"),
            ]
        )
        self.assertEqual(self.readme.read_text(encoding="utf-8"), README.replace("bloque viejo", block))

    def test_only_real_hashtags_are_removed_from_titles(self):
        titles = [title for _, title, _ in uv.parse_videos(FEED, 3)]
        self.assertEqual(titles, ["Qué es una API", "\"SELECT *\" & <b> no es 'magia' | [C#10](x) `_ok_`", ""])

    def test_empty_feed_leaves_readme_untouched(self):
        self.assertEqual(self.run_main(EMPTY_FEED), 0)
        self.assert_untouched()

    def test_unavailable_feed_leaves_readme_untouched(self):
        self.assertEqual(self.run_main(None), 0)
        self.assert_untouched()

    def test_broken_feed_fails_and_leaves_readme_untouched(self):
        with self.assertRaises(ET.ParseError):
            self.run_main(b"<html>error")
        self.assert_untouched()

    def test_missing_marker_fails_and_leaves_readme_untouched(self):
        for readme in ("# Perfil\n", f"# Perfil\n\n{uv.START}\n", f"# Perfil\n\n{uv.END}\n"):
            with self.subTest(readme=readme):
                with self.assertRaises(ValueError):
                    self.run_main(FEED, readme)
                self.assert_untouched(readme)


if __name__ == "__main__":
    unittest.main()
