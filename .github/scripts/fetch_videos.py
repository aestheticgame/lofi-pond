"""Refresh videos.json with the channel's latest uploads from its public YouTube feed."""
import json
import sys
import urllib.request
import xml.etree.ElementTree as ET

CHANNEL_ID = "UCsh-8ZRSB5vfTsIrpoOhClA"
FEED = f"https://www.youtube.com/feeds/videos.xml?channel_id={CHANNEL_ID}"
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}
KEEP = 8

req = urllib.request.Request(FEED, headers={"User-Agent": "Mozilla/5.0"})
root = ET.fromstring(urllib.request.urlopen(req, timeout=30).read())

videos = []
for entry in root.findall("a:entry", NS):
    vid = entry.findtext("yt:videoId", default="", namespaces=NS).strip()
    title = entry.findtext("a:title", default="", namespaces=NS).strip()
    date = entry.findtext("a:published", default="", namespaces=NS)[:10]
    if len(vid) == 11 and title:
        videos.append({"id": vid, "title": title, "date": date})

if not videos:
    sys.exit("Feed returned no videos; keeping the current list.")

with open("videos.json", "w", encoding="utf-8") as f:
    json.dump(videos[:KEEP], f, ensure_ascii=False, indent=1)
print(f"Saved {len(videos[:KEEP])} videos.")
