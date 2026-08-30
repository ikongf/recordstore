import json
import re
import ssl
import unicodedata
import urllib.parse
import urllib.request
from pathlib import Path

ALBUMS = [
    ("Fela Kuti", "Zombie"),
    ("Nina Simone", "Pastel Blues"),
    ("Kraftwerk", "The Man-Machine"),
    ("Kate Bush", "Hounds of Love"),
    ("A Tribe Called Quest", "The Low End Theory"),
    ("Björk", "Homogenic"),
    ("J Dilla", "Donuts"),
    ("M.I.A.", "Kala"),
    ("Burial", "Untrue"),
    ("Kendrick Lamar", "To Pimp a Butterfly"),
    ("Rosalía", "El Mal Querer"),
    ("Rina Sawayama", "SAWAYAMA"),
]

ROOT_PATH = Path(__file__).resolve().parent.parent
OUT_PATH = ROOT_PATH / "data" / "19b-artwork-spike.json"
CACHE_DIR = ROOT_PATH / "data" / "covers"


def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "RecordStoreSpike/1.0 (personal prototype)"})
    context = ssl._create_unverified_context()
    with urllib.request.urlopen(req, timeout=30, context=context) as resp:
        return json.load(resp)


def slugify(value):
    normalized = unicodedata.normalize("NFKD", value)
    ascii_value = normalized.encode("ascii", "ignore").decode("ascii")
    value = re.sub(r"[^a-z0-9]+", "-", ascii_value.lower()).strip("-")
    return value or "album"


def cache_image_url(url, artist, title, side):
    if not url:
        return None

    parsed = urllib.parse.urlsplit(url)
    suffix = Path(parsed.path).suffix or ".jpg"
    filename = f"{slugify(artist)}-{slugify(title)}-{side}{suffix}"
    destination = CACHE_DIR / filename

    if destination.exists():
        return f"../data/covers/{filename}"

    req = urllib.request.Request(url, headers={"User-Agent": "RecordStoreSpike/1.0 (personal prototype)"})
    context = ssl._create_unverified_context()
    destination.parent.mkdir(parents=True, exist_ok=True)

    try:
        with urllib.request.urlopen(req, timeout=45, context=context) as resp:
            payload = resp.read()
        destination.write_bytes(payload)
        return f"../data/covers/{filename}"
    except Exception:
        return None


def resolve_album(artist, title):
    query = f'artist:"{artist}" AND release:"{title}"'
    mb_url = "https://musicbrainz.org/ws/2/release/?" + urllib.parse.urlencode({
        "query": query,
        "fmt": "json",
        "limit": "20",
    })

    item = {
        "title": title,
        "artist": artist,
        "release_year": None,
        "musicbrainz_release_id": None,
        "front_artwork_url": None,
        "back_artwork_url": None,
        "front_artwork_local": None,
        "back_artwork_local": None,
        "source_metadata": {
            "provider": "MusicBrainz + Cover Art Archive",
            "status": "unresolved",
            "musicbrainz_url": None,
            "cover_art_archive_url": None,
            "release_date": None,
        },
    }

    try:
        data = fetch_json(mb_url)
    except Exception as exc:
        item["source_metadata"]["status"] = "query_error"
        item["source_metadata"]["error"] = str(exc)
        return item

    releases = data.get("releases", [])
    if not releases:
        item["source_metadata"]["status"] = "no_release_match"
        return item

    for release in releases:
        mbid = release.get("id")
        if not mbid:
            continue
        try:
            cover_data = fetch_json(f"https://coverartarchive.org/release/{mbid}/")
        except Exception:
            continue

        front = None
        back = None
        for image in cover_data.get("images", []):
            types = set(image.get("types", []))
            if "Front" in types and front is None:
                front = image.get("image")
            if "Back" in types and back is None:
                back = image.get("image")

        if front:
            release_date = release.get("date") or ""
            item["release_year"] = release_date[:4] if len(release_date) >= 4 else None
            item["musicbrainz_release_id"] = mbid
            item["front_artwork_url"] = front
            item["back_artwork_url"] = back
            item["front_artwork_local"] = cache_image_url(front, artist, title, "front")
            item["back_artwork_local"] = cache_image_url(back, artist, title, "back") if back else None
            item["source_metadata"] = {
                "provider": "MusicBrainz + Cover Art Archive",
                "status": "matched",
                "musicbrainz_url": f"https://musicbrainz.org/release/{mbid}",
                "cover_art_archive_url": f"https://coverartarchive.org/release/{mbid}/",
                "release_date": release_date,
            }
            if back:
                break

    return item


def main():
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    records = [resolve_album(artist, title) for artist, title in ALBUMS]
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with OUT_PATH.open("w", encoding="utf-8") as fh:
        json.dump({"albums": records}, fh, ensure_ascii=False, indent=2)
    summary = {
        "generated": len(records),
        "with_musicbrainz": sum(1 for r in records if r["musicbrainz_release_id"]),
        "with_front": sum(1 for r in records if r["front_artwork_url"]),
        "with_back": sum(1 for r in records if r["back_artwork_url"]),
        "cached_local_front": sum(1 for r in records if r["front_artwork_local"]),
        "cached_local_back": sum(1 for r in records if r["back_artwork_local"]),
    }
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
