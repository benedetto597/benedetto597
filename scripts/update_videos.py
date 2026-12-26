"""Refresh the BSCode block in README.md with the latest uploads from the channel's public feed.

Standard library only, so the GitHub Action needs no install step.
Usage: python scripts/update_videos.py [--count N]
"""

from __future__ import annotations

import argparse
import html
import re
import sys
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

CHANNEL_ID = "UCHEi2zZuvTBXJj51q3mmY6A"  # youtube.com/@bscodedev
FEED_URL = f"https://www.youtube.com/feeds/videos.xml?channel_id={CHANNEL_ID}"
README = Path(__file__).resolve().parents[1] / "README.md"
START, END = "<!-- BSCODE:START -->", "<!-- BSCODE:END -->"
NS = {"atom": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}
VIDEO_ID = re.compile(r"^[A-Za-z0-9_-]{11}$")
HASHTAG = re.compile(r"\s*(?<!\w)(?:#\w+)+")  # "#" glued to a word, as in "C#10", is not a hashtag


def fetch_feed(url: str = FEED_URL, attempts: int = 4, backoff: float = 10.0) -> bytes | None:
    """Fetch the feed, retrying transient errors. YouTube's feed often answers 5xx to CI runners."""
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (profile-readme-updater)"})
    for attempt in range(1, attempts + 1):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                return response.read()
        except urllib.error.HTTPError as error:
            if error.code < 500 and error.code != 429:
                raise
            reason = f"HTTP {error.code}"
        except (urllib.error.URLError, TimeoutError) as error:
            reason = str(error)
        print(f"Attempt {attempt}/{attempts} failed: {reason}")
        if attempt < attempts:
            time.sleep(backoff * attempt)
    return None


def parse_videos(feed: bytes, count: int) -> list[tuple[str, str, str]]:
    """Return (video_id, title, url) for the newest `count` entries with a valid id."""
    if b"<!DOCTYPE" in feed or b"<!ENTITY" in feed:
        raise ValueError("feed contains a DTD; refusing to parse it")
    root = ET.fromstring(feed)
    videos: list[tuple[str, str, str]] = []
    for entry in root.findall("atom:entry", NS):
        video_id = (entry.findtext("yt:videoId", default="", namespaces=NS) or "").strip()
        if not VIDEO_ID.match(video_id):
            continue
        title = HASHTAG.sub("", entry.findtext("atom:title", default="", namespaces=NS) or "").strip()
        link = entry.find("atom:link", NS)
        href = link.get("href", "") if link is not None else ""
        url = f"https://www.youtube.com/shorts/{video_id}" if "/shorts/" in href else f"https://www.youtube.com/watch?v={video_id}"
        videos.append((video_id, title, url))
        if len(videos) == count:
            break
    return videos


def render(videos: list[tuple[str, str, str]]) -> str:
    cells = []
    for video_id, title, url in videos:
        label = html.escape(title or "BSCode video", quote=True)
        cells.append(
            f'<a href="{url}" title="{label}">'
            f'<img src="https://i.ytimg.com/vi/{video_id}/mqdefault.jpg" width="32%" alt="{label}"></a>'
        )
    return "\n".join(cells)


def update_readme(text: str, block: str) -> str:
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    if not pattern.search(text):
        raise ValueError(f"markers {START} / {END} not found in README")
    return pattern.sub(lambda _: f"{START}\n{block}\n{END}", text, count=1)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--count", type=int, default=3)
    args = parser.parse_args()

    feed = fetch_feed()
    if feed is None:
        # Keep the current list; the next scheduled run will try again.
        print("::warning::YouTube feed unavailable; README left unchanged.")
        return 0
    videos = parse_videos(feed, args.count)
    if not videos:
        print("Feed returned no videos; README left unchanged.")
        return 0

    original = README.read_text(encoding="utf-8")
    updated = update_readme(original, render(videos))
    if updated == original:
        print("README already up to date.")
        return 0
    README.write_text(updated, encoding="utf-8", newline="\n")
    print(f"README updated with {len(videos)} videos.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
