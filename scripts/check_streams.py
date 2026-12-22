#!/usr/bin/env python3
"""Minimal read-only health check for the station's live MPEG-TS HLS feeds."""
from pathlib import Path
import re
import sys
import time
from urllib.parse import urljoin, urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
HOST = "hls.radyogunes.com"
TIMEOUT = 15

def fetch(url, limit, byte_range=None):
    parts = urlsplit(url)
    if parts.scheme != "https" or parts.hostname != HOST:
        raise ValueError("unexpected stream host")
    headers = {"User-Agent": "RadyoGunes-HLS-Health/1.0", "Cache-Control": "no-cache"}
    if byte_range:
        headers["Range"] = byte_range
    with urlopen(Request(url, headers=headers), timeout=TIMEOUT) as response:
        final = urlsplit(response.geturl())
        if final.scheme != "https" or final.hostname != HOST:
            raise ValueError("unexpected redirect")
        if response.status not in (200, 206):
            raise ValueError(f"HTTP {response.status}")
        return response.read(limit)

def feed_url(filename):
    lines = (ROOT / filename).read_text(encoding="utf-8").splitlines()
    urls = [line.strip() for line in lines if line.strip() and not line.startswith("#")]
    if not lines or lines[0] != "#EXTM3U" or len(urls) != 1:
        raise ValueError(f"invalid one-channel M3U: {filename}")
    return urls[0]

def media_playlist(url):
    data = fetch(url, 262145)
    if len(data) > 262144:
        raise ValueError("manifest too large")
    manifest = data.decode("utf-8-sig")
    lines = manifest.splitlines()
    if not lines or lines[0] != "#EXTM3U":
        raise ValueError("not an HLS playlist")
    if "#EXT-X-ENDLIST" in lines:
        raise ValueError("playlist marked ended")
    seq = re.search(r"(?m)^#EXT-X-MEDIA-SEQUENCE:(\d+)\s*$", manifest)
    segments = [line.strip() for line in lines if line.strip() and not line.startswith("#")]
    if not seq or not segments or "#EXTINF:" not in manifest:
        raise ValueError("missing media sequence or media segments")
    return int(seq.group(1)), urljoin(url, segments[-1])

def verify_segment(url):
    data = fetch(url, 564, "bytes=0-563")
    if len(data) < 377 or any(data[i] != 0x47 for i in (0, 188, 376)):
        raise ValueError("sample is not MPEG-TS")

def main():
    feeds = {name: feed_url(name) for name in ("turkiye.m3u", "radio.m3u")}
    first = {}
    failed = set()
    for name, url in feeds.items():
        try:
            seq, segment = media_playlist(url)
            try:
                verify_segment(segment)
            except (OSError, ValueError):
                seq, segment = media_playlist(url)
                verify_segment(segment)
            first[name] = seq
            print(f"{name}: first media sequence {seq}; MPEG-TS sample OK", flush=True)
        except (OSError, ValueError) as exc:
            print(f"{name}: FAIL - {exc}", file=sys.stderr, flush=True)
            failed.add(name)
    if first:
        time.sleep(16)
    for name, start in first.items():
        try:
            seq, _ = media_playlist(feeds[name])
            if seq <= start:
                time.sleep(8)
                seq, _ = media_playlist(feeds[name])
            if seq <= start:
                raise ValueError(f"live sequence did not advance ({start} -> {seq})")
            print(f"{name}: LIVE OK ({start} -> {seq})", flush=True)
        except (OSError, ValueError) as exc:
            print(f"{name}: FAIL - {exc}", file=sys.stderr, flush=True)
            failed.add(name)
    return int(bool(failed))

if __name__ == "__main__":
    sys.exit(main())
