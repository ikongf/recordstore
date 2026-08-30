import json
import re
import ssl
import time
import unicodedata
import urllib.parse
import urllib.request
from pathlib import Path

ALBUMS = [
    ("Talking Heads", "Remain in Light"),
    ("Björk", "Homogenic"),
    ("Portishead", "Dummy"),
    ("Kraftwerk", "The Man-Machine"),
    ("Radiohead", "Kid A"),
    ("Rosalía", "El Mal Querer"),
    ("A Tribe Called Quest", "Midnight Marauders"),
    ("The Roots", "Things Fall Apart"),
    ("Miles Davis", "Bitches Brew"),
    ("Sun Ra", "Space Is the Place"),
    ("Bob Marley & The Wailers", "Exodus"),
    ("Digable Planets", "Reachin' (A New Refutation of Time and Space)"),
    ("Herbie Hancock", "Head Hunters"),
    ("Burning Spear", "Marcus Garvey"),
    ("De La Soul", "3 Feet High and Rising"),
    ("Massive Attack", "Mezzanine"),
    ("LCD Soundsystem", "Sound of Silver"),
    ("Little Simz", "Sometimes I Might Be Introvert"),
    ("A Tribe Called Quest", "The Low End Theory"),
    ("Burial", "Untrue"),
    ("J Dilla", "Donuts"),
    ("Fela Kuti", "Zombie"),
    ("Lee \"Scratch\" Perry & The Upsetters", "Super Ape"),
    ("M.I.A.", "Kala"),
]

ROOT_PATH = Path(__file__).resolve().parent.parent
OUT_PATH = ROOT_PATH / "data" / "19b-artwork-spike.json"
REGISTRY_PATH = ROOT_PATH / "data" / "album-registry.json"
CACHE_DIR = ROOT_PATH / "data" / "covers"


def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "RecordStoreSpike/1.0 (prototype-local)"})
    context = ssl._create_unverified_context()
    with urllib.request.urlopen(req, timeout=30, context=context) as resp:
        return json.load(resp)


def slugify(value):
    normalized = unicodedata.normalize("NFKD", value)
    ascii_value = normalized.encode("ascii", "ignore").decode("ascii")
    value = re.sub(r"[^a-z0-9]+", "-", ascii_value.lower()).strip("-")
    return value or "album"


def get_cached_paths(artist, title):
    a_slug = slugify(artist)
    t_slug = slugify(title)
    f_path = None
    b_path = None
    for ext in [".jpg", ".png", ".jpeg"]:
        if (CACHE_DIR / f"{a_slug}-{t_slug}-front{ext}").exists():
            f_path = f"../data/covers/{a_slug}-{t_slug}-front{ext}"
        if (CACHE_DIR / f"{a_slug}-{t_slug}-back{ext}").exists():
            b_path = f"../data/covers/{a_slug}-{t_slug}-back{ext}"
    return f_path, b_path


def cache_image_url(url, artist, title, side):
    if not url:
        return None

    parsed = urllib.parse.urlsplit(url)
    suffix = Path(parsed.path).suffix or ".jpg"
    filename = f"{slugify(artist)}-{slugify(title)}-{side}{suffix}"
    destination = CACHE_DIR / filename

    if destination.exists() and destination.stat().st_size > 5000:
        return f"../data/covers/{filename}"

    req = urllib.request.Request(url, headers={"User-Agent": "RecordStoreSpike/1.0 (prototype-local)"})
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
    # Rule 3: Always check the local cache first
    cached_front, cached_back = get_cached_paths(artist, title)
    if cached_front and cached_back:
        return {
            "title": title,
            "artist": artist,
            "front_artwork_local": cached_front,
            "back_artwork_local": cached_back,
            "has_front_art": True,
            "has_back_art": True,
            "is_bin_eligible": True,
            "source_metadata": {
                "provider": "Local Cache",
                "status": "cached",
            },
        }

    # Politeness delay to avoid API rate limiting
    time.sleep(2.0)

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
        "front_artwork_local": cached_front,
        "back_artwork_local": cached_back,
        "has_front_art": bool(cached_front),
        "has_back_art": bool(cached_back),
        "is_bin_eligible": bool(cached_front and cached_back),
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
        time.sleep(1.0)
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
            item["has_front_art"] = bool(item["front_artwork_local"])
            item["has_back_art"] = bool(item["back_artwork_local"])
            item["is_bin_eligible"] = bool(item["has_front_art"] and item["has_back_art"])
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

    eligible = [r for r in records if r.get("is_bin_eligible")]
    summary = {
        "total_checked": len(records),
        "cached_locally_front": sum(1 for r in records if r.get("has_front_art")),
        "cached_locally_back": sum(1 for r in records if r.get("has_back_art")),
        "bin_eligible_count": len(eligible),
        "bin_eligible_albums": [f"{r['artist']} - {r['title']}" for r in eligible],
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

