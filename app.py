# Sunstripe Intel / GridPulse - single-file build. Needs only app.py + requirements.txt.

# ======================================================================
# core/sources.py
# ======================================================================
# Source registry.
# 
# Every source has:
#   - feeds:    direct RSS/Atom feed URLs (tried first)
#   - fallback: a Google News query used if every direct feed fails or returns nothing
#   - home:     default country used only when an article mentions no country at all
#   - focus:    sectors the outlet mostly covers (used as a weak hint for tagging)
# 
# Add or edit sources here; nothing else in the code needs to change.
from urllib.parse import quote_plus

GN_BASE = "https://news.google.com/rss/search?q={q}&hl={hl}&gl={gl}&ceid={gl}:{lang}"


def google_news(query: str, region: str = "US") -> str:
    hl, gl, lang = {"IN": ("en-IN", "IN", "en"), "GB": ("en-GB", "GB", "en")}.get(
        region, ("en-US", "US", "en")
    )
    return GN_BASE.format(q=quote_plus(query), hl=hl, gl=gl, lang=lang)


SOURCES = [
    # ---------------- Trade media: global / US ----------------
    {"name": "pv magazine", "feeds": ["https://www.pv-magazine.com/feed/"],
     "fallback": google_news("site:pv-magazine.com when:7d"), "home": None,
     "focus": ["Solar", "BESS"], "kind": "media"},
    {"name": "pv magazine USA", "feeds": ["https://pv-magazine-usa.com/feed/"],
     "fallback": google_news("site:pv-magazine-usa.com when:7d"), "home": "United States",
     "focus": ["Solar", "BESS"], "kind": "media"},
    {"name": "pv magazine India", "feeds": ["https://www.pv-magazine-india.com/feed/"],
     "fallback": google_news("site:pv-magazine-india.com when:7d", "IN"), "home": "India",
     "focus": ["Solar", "BESS"], "kind": "media"},
    {"name": "Utility Dive", "feeds": ["https://www.utilitydive.com/feeds/news/"],
     "fallback": google_news("site:utilitydive.com when:7d"), "home": "United States",
     "focus": ["Grid"], "kind": "media"},
    {"name": "Energy-Storage.news", "feeds": ["https://www.energy-storage.news/feed/"],
     "fallback": google_news("site:energy-storage.news when:7d"), "home": None,
     "focus": ["BESS"], "kind": "media"},
    {"name": "ESS News", "feeds": ["https://www.ess-news.com/feed/"],
     "fallback": google_news("site:ess-news.com when:7d"), "home": None,
     "focus": ["BESS"], "kind": "media"},
    {"name": "Renewables Now", "feeds": ["https://renewablesnow.com/news/news_feed/?topic=all"],
     "fallback": google_news("site:renewablesnow.com when:7d"), "home": None,
     "focus": [], "kind": "media"},
    {"name": "Canary Media", "feeds": ["https://www.canarymedia.com/rss.rss"],
     "fallback": google_news("site:canarymedia.com when:7d"), "home": "United States",
     "focus": [], "kind": "media"},
    {"name": "Recharge", "feeds": ["https://www.rechargenews.com/rss"],
     "fallback": google_news("site:rechargenews.com when:7d"), "home": None,
     "focus": ["Wind"], "kind": "media"},
    {"name": "Windpower Monthly", "feeds": ["https://www.windpowermonthly.com/rss/news"],
     "fallback": google_news("site:windpowermonthly.com when:7d"), "home": None,
     "focus": ["Wind"], "kind": "media"},
    {"name": "Data Center Dynamics", "feeds": ["https://www.datacenterdynamics.com/en/rss/"],
     "fallback": google_news("site:datacenterdynamics.com when:7d"), "home": None,
     "focus": ["Data Center"], "kind": "media"},
    {"name": "Data Center Knowledge", "feeds": ["https://www.datacenterknowledge.com/rss.xml"],
     "fallback": google_news("site:datacenterknowledge.com when:7d"), "home": None,
     "focus": ["Data Center"], "kind": "media"},

    # ---------------- Trade media: India ----------------
    {"name": "Mercom India", "feeds": ["https://www.mercomindia.com/feed"],
     "fallback": google_news("site:mercomindia.com when:7d", "IN"), "home": "India",
     "focus": [], "kind": "media"},
    {"name": "Saur Energy", "feeds": ["https://www.saurenergy.com/feed"],
     "fallback": google_news("site:saurenergy.com when:7d", "IN"), "home": "India",
     "focus": ["Solar"], "kind": "media"},
    {"name": "EQ Mag Pro", "feeds": ["https://www.eqmagpro.com/feed/"],
     "fallback": google_news("site:eqmagpro.com when:7d", "IN"), "home": "India",
     "focus": ["Solar"], "kind": "media"},

    # ---------------- Tender / RFP intelligence ----------------
    # Official portals (SECI, NTPC) and paid aggregators (TendersOnTime, TendersInfo, IIR)
    # do not publish open feeds, so we track every public mention of their tenders.
    {"name": "SECI tenders", "feeds": [],
     "fallback": google_news('SECI (tender OR RfS OR auction OR bids) when:14d', "IN"),
     "home": "India", "focus": [], "kind": "tender"},
    {"name": "NTPC / NHPC / SJVN tenders", "feeds": [],
     "fallback": google_news('(NTPC OR NHPC OR SJVN OR NGEL) (tender OR bids OR EPC OR BESS) when:14d', "IN"),
     "home": "India", "focus": [], "kind": "tender"},
    {"name": "India state DISCOM tenders", "feeds": [],
     "fallback": google_news('(GUVNL OR MSEDCL OR RUVNL OR NHPC OR "state discom") tender solar OR storage when:14d', "IN"),
     "home": "India", "focus": [], "kind": "tender"},
    {"name": "US utility RFPs", "feeds": [],
     "fallback": google_news('utility "request for proposals" OR "all-source RFP" solar OR storage OR wind when:14d'),
     "home": "United States", "focus": [], "kind": "tender"},
    {"name": "Global storage tenders", "feeds": [],
     "fallback": google_news('battery storage tender OR auction OR RFP when:14d'),
     "home": None, "focus": ["BESS"], "kind": "tender"},
    {"name": "Global wind auctions", "feeds": [],
     "fallback": google_news('offshore OR onshore wind auction OR tender round when:14d'),
     "home": None, "focus": ["Wind"], "kind": "tender"},
    {"name": "Global solar tenders", "feeds": [],
     "fallback": google_news('solar tender OR auction OR RFP MW when:14d'),
     "home": None, "focus": ["Solar"], "kind": "tender"},
    {"name": "Data center power RFPs", "feeds": [],
     "fallback": google_news('data center (RFP OR "large load" OR "power purchase agreement") when:14d'),
     "home": None, "focus": ["Data Center"], "kind": "tender"},

    # ---------------- Market regulation ----------------
    {"name": "FERC / US regulation", "feeds": [],
     "fallback": google_news('FERC (order OR rule) (storage OR interconnection OR "large load" OR transmission) when:14d'),
     "home": "United States", "focus": ["Grid"], "kind": "regulation"},
    {"name": "India regulation (CERC/MNRE)", "feeds": [],
     "fallback": google_news('(CERC OR MNRE OR "Ministry of Power") (order OR guidelines OR notification OR ALMM) when:14d', "IN"),
     "home": "India", "focus": [], "kind": "regulation"},
    {"name": "EU / UK regulation", "feeds": [],
     "fallback": google_news('(Ofgem OR "European Commission" OR ACER) renewable OR storage OR grid rules when:14d', "GB"),
     "home": None, "focus": [], "kind": "regulation"},
]

# Sources the client asked for that are behind logins/paywalls; listed in the UI for transparency.
UNSUPPORTED_DIRECT = {
    "TendersOnTime": "Subscription aggregator - no open feed; tenders tracked via public mentions.",
    "TendersInfo": "Subscription aggregator - no open feed; tenders tracked via public mentions.",
    "Industrial Info Resources (IIR)": "Paid database - connect via their API/licence to add as a source.",
    "SECI portal / NTPC e-tender": "No RSS; tracked via news mentions. Add an official scraper in core/sources.py if licensed.",
}

# ======================================================================
# core/classify.py
# ======================================================================
# Tagging: sector, item type (RFP / regulation / deal / project / news), country, region, capacity.
import re

# ---------------------------------------------------------------- sectors
SECTOR_PATTERNS = {
    "Solar": r"\bsolar\b|photovoltaic|\bpv\b|agrivoltaic|\bmodules?\b|\bwafers?\b|perovskite|\brooftop\b|\bheterojunction\b|\btopcon\b|\bpolysilicon\b",
    "BESS": r"\bbattery\b|\bbatteries\b|\bbess\b|energy storage|\bstorage\b|\bmwh\b|\bgwh\b|\blfp\b|lithium|sodium[- ]ion|flow battery|long[- ]duration",
    "Wind": r"\bwind\b|turbines?\b|offshore wind|onshore wind|\bnacelles?\b|\bblades?\b|\bwindfarm",
    "Data Center": r"data ?cent(er|re)s?\b|datacent(er|re)|hyperscal|large[- ]loads?\b|colocation|\bai campus|\bgpu\b|compute campus|\bai factory",
    "Grid": r"transmission|interconnection|\bgrid\b|substation|\bhvdc\b|\bdiscoms?\b|\butility-scale\b|capacity market",
    "Hydrogen": r"hydrogen|electroly[sz]er",
}
SECTOR_RE = {k: re.compile(v, re.I) for k, v in SECTOR_PATTERNS.items()}
CORE_SECTORS = ["Solar", "BESS", "Wind", "Data Center"]

# ---------------------------------------------------------------- item types (priority order)
TYPE_PATTERNS = [
    ("RFP / Tender", r"\brfps?\b|\brfqs?\b|\brfs\b|request for (proposals?|selection|qualification|information)|\btenders?\b|\btendered\b|"
                     r"\bbids?\b|\bbidding\b|\bbidders?\b|\bauctions?\b|\beoi\b|expression of interest|\bnit\b|solicitation|"
                     r"\bprocurement\b|invites? (bids|proposals|offers)|all-source|\bpre-bid\b|\bL1\b|lowest tariff|winning bid|reverse auction"),
    ("Policy & Regulation", r"regulat|\bferc\b|\bcerc\b|\bserc\b|\bmnre\b|\bpuc\b|\bpsc\b|\bofgem\b|commission (approves|orders|rules)|"
                            r"\bpolic(y|ies)\b|\brules?\b|ministry|legislat|\bbill\b|\bact\b|tax credit|\bira\b|\bitc\b|\bptc\b|net metering|"
                            r"\balmm\b|guidelines|mandate|consultation|tariff order|\bdocket\b|\bsenate\b|\bcongress\b|executive order|\btariffs?\b|\bduty\b"),
    ("Deals & Finance", r"acqui|merger|\bm&a\b|financ|\bfunding\b|raises|\binvest|\bipo\b|\bppa\b|power purchase agreement|offtake|\bstake\b|\bdebt\b|\bloan\b|\bbond\b|\bsells?\b|\bbuys?\b|\bdeals?\b|\bcontracts?\b|\bsigns?\b|\bjoint venture\b|\bpartnership\b"),
    ("Projects", r"\bcommission(s|ed|ing)\b|construction|groundbreak|breaks ground|energi[sz]ed|\bcod\b|operational|approv|\bpermit|online|switched on|completes?|installs?"),
]
TYPE_RE = [(k, re.compile(v, re.I)) for k, v in TYPE_PATTERNS]

# ---------------------------------------------------------------- geography
# country -> (region, aliases)
COUNTRIES = {
    "United States": ("North America", ["united states", "u.s.", "us ", "usa", "america", "ferc", "ercot", "caiso", "pjm", "miso", "nyiso", "spp", "iso-ne", "doe "]),
    "Canada": ("North America", ["canada", "canadian", "ontario", "alberta", "quebec", "british columbia"]),
    "Mexico": ("Latin America", ["mexico", "mexican"]),
    "Brazil": ("Latin America", ["brazil", "brazilian"]),
    "Chile": ("Latin America", ["chile", "chilean"]),
    "Argentina": ("Latin America", ["argentina"]),
    "Colombia": ("Latin America", ["colombia"]),
    "Peru": ("Latin America", ["peru"]),
    "United Kingdom": ("Europe", ["united kingdom", "u.k.", " uk ", "britain", "british", "england", "scotland", "scottish", "wales", "ofgem", "neso"]),
    "Ireland": ("Europe", ["ireland", "irish"]),
    "Germany": ("Europe", ["germany", "german"]),
    "France": ("Europe", ["france", "french"]),
    "Spain": ("Europe", ["spain", "spanish"]),
    "Portugal": ("Europe", ["portugal", "portuguese"]),
    "Italy": ("Europe", ["italy", "italian"]),
    "Netherlands": ("Europe", ["netherlands", "dutch"]),
    "Belgium": ("Europe", ["belgium", "belgian"]),
    "Poland": ("Europe", ["poland", "polish"]),
    "Denmark": ("Europe", ["denmark", "danish"]),
    "Sweden": ("Europe", ["sweden", "swedish"]),
    "Norway": ("Europe", ["norway", "norwegian"]),
    "Finland": ("Europe", ["finland", "finnish"]),
    "Greece": ("Europe", ["greece", "greek"]),
    "Romania": ("Europe", ["romania"]),
    "Bulgaria": ("Europe", ["bulgaria"]),
    "Hungary": ("Europe", ["hungary"]),
    "Austria": ("Europe", ["austria"]),
    "Switzerland": ("Europe", ["switzerland", "swiss"]),
    "Ukraine": ("Europe", ["ukraine"]),
    "Turkey": ("Europe", ["turkey", "türkiye", "turkiye", "turkish"]),
    "India": ("South Asia", ["india", "indian", "seci", "ntpc", "nhpc", "sjvn", "mnre", "cerc", "discom", "rajasthan", "gujarat",
                             "maharashtra", "karnataka", "tamil nadu", "andhra pradesh", "telangana", "madhya pradesh",
                             "uttar pradesh", "punjab", "odisha", "kerala", "haryana", "bihar", "guvnl", "msedcl", "adani", "tata power", "rupee", "crore"]),
    "Pakistan": ("South Asia", ["pakistan"]),
    "Bangladesh": ("South Asia", ["bangladesh"]),
    "Sri Lanka": ("South Asia", ["sri lanka"]),
    "China": ("East Asia", ["china", "chinese", "beijing", "shanghai", "inner mongolia", "xinjiang"]),
    "Japan": ("East Asia", ["japan", "japanese"]),
    "South Korea": ("East Asia", ["south korea", "korea", "korean"]),
    "Taiwan": ("East Asia", ["taiwan"]),
    "Philippines": ("Southeast Asia", ["philippines", "philippine"]),
    "Vietnam": ("Southeast Asia", ["vietnam"]),
    "Indonesia": ("Southeast Asia", ["indonesia"]),
    "Malaysia": ("Southeast Asia", ["malaysia", "johor"]),
    "Singapore": ("Southeast Asia", ["singapore"]),
    "Thailand": ("Southeast Asia", ["thailand", "thai"]),
    "Australia": ("Oceania", ["australia", "australian", "nsw", "new south wales", "victoria", "queensland", "aemo", "capacity investment scheme"]),
    "New Zealand": ("Oceania", ["new zealand"]),
    "Saudi Arabia": ("Middle East", ["saudi"]),
    "United Arab Emirates": ("Middle East", ["uae", "emirates", "abu dhabi", "dubai", "masdar"]),
    "Oman": ("Middle East", ["oman"]),
    "Qatar": ("Middle East", ["qatar"]),
    "Israel": ("Middle East", ["israel"]),
    "Jordan": ("Middle East", ["jordan"]),
    "Egypt": ("Africa", ["egypt"]),
    "Morocco": ("Africa", ["morocco"]),
    "South Africa": ("Africa", ["south africa", "reippp", "eskom"]),
    "Nigeria": ("Africa", ["nigeria"]),
    "Kenya": ("Africa", ["kenya"]),
    "Uzbekistan": ("Central Asia", ["uzbekistan"]),
    "Kazakhstan": ("Central Asia", ["kazakhstan"]),
}
US_STATES = ["alabama", "alaska", "arizona", "arkansas", "california", "colorado", "connecticut", "delaware", "florida",
             "georgia", "hawaii", "idaho", "illinois", "indiana", "iowa", "kansas", "kentucky", "louisiana", "maine",
             "maryland", "massachusetts", "michigan", "minnesota", "mississippi", "missouri", "montana", "nebraska",
             "nevada", "new hampshire", "new jersey", "new mexico", "new york", "north carolina", "north dakota", "ohio",
             "oklahoma", "oregon", "pennsylvania", "rhode island", "south carolina", "south dakota", "tennessee", "texas",
             "utah", "vermont", "virginia", "washington state", "west virginia", "wisconsin", "wyoming"]
COUNTRIES["United States"][1].extend(US_STATES)

_ALIAS_RE = {
    c: re.compile(r"(?<![a-z])(" + "|".join(re.escape(a.strip()) for a in aliases) + r")(?![a-z])", re.I)
    for c, (_, aliases) in COUNTRIES.items()
}
# "us"/"uk" need case-sensitive handling to avoid matching the pronoun "us"
_US_UPPER = re.compile(r"\bU\.?S\.?\b(?!\$)")
_UK_UPPER = re.compile(r"\bUK\b")
REGION_OF = {c: r for c, (r, _) in COUNTRIES.items()}

# ---------------------------------------------------------------- capacity
CAP_RE = re.compile(r"(\d{1,3}(?:[,\.]\d{3})*(?:\.\d+)?|\d+(?:\.\d+)?)\s?(GWh|MWh|kWh|GW|MW|kW)\b", re.I)
_UNIT_MW = {"gw": 1000, "mw": 1, "kw": 0.001, "gwh": 1000, "mwh": 1, "kwh": 0.001}


def detect_sectors(text: str, focus=None):
    tags = [s for s, rx in SECTOR_RE.items() if rx.search(text)]
    if not tags and focus:
        tags = list(focus)
    return tags or ["General"]


def detect_type(text: str, source_kind: str = "media"):
    for name, rx in TYPE_RE:
        if rx.search(text):
            return name
    if source_kind == "tender":
        return "RFP / Tender"
    if source_kind == "regulation":
        return "Policy & Regulation"
    return "News"


def detect_countries(text: str, home=None):
    found = []
    for c, rx in _ALIAS_RE.items():
        if c in ("United States", "United Kingdom"):
            continue
        if rx.search(text):
            found.append(c)
    us_aliases = [a for a in COUNTRIES["United States"][1] if a.strip() not in ("us", "u.s.")]
    if _US_UPPER.search(text) or re.search(r"(?<![a-z])(" + "|".join(map(re.escape, (a.strip() for a in us_aliases))) + r")(?![a-z])", text, re.I):
        found.append("United States")
    uk_aliases = [a.strip() for a in COUNTRIES["United Kingdom"][1] if a.strip() not in ("uk", "u.k.")]
    if _UK_UPPER.search(text) or re.search(r"(?<![a-z])(" + "|".join(map(re.escape, uk_aliases)) + r")(?![a-z])", text, re.I):
        found.append("United Kingdom")
    # "Georgia" the country vs the US state: treat as US
    if not found and home:
        found = [home]
    return found or ["Global"]


def extract_capacity(text: str):
    """Return (largest power capacity in MW, largest energy capacity in MWh, label)."""
    mw, mwh, labels = 0.0, 0.0, []
    for num, unit in CAP_RE.findall(text):
        n = num.replace(",", "")
        if n.count(".") > 1:
            n = n.replace(".", "")
        try:
            val = float(n) * _UNIT_MW[unit.lower()]
        except ValueError:
            continue
        labels.append(f"{num} {unit}")
        if unit.lower().endswith("h"):
            mwh = max(mwh, val)
        else:
            mw = max(mw, val)
    return mw, mwh, " / ".join(dict.fromkeys(labels))[:60]


def enrich(item: dict, source: dict) -> dict:
    text = f"{item.get('title', '')}  {item.get('summary', '')}"
    title = item.get("title", "")
    sectors = detect_sectors(text, source.get("focus"))
    # Type is decided on the title first (more precise), then on the full text.
    itype = detect_type(title, "media")
    if itype == "News":
        itype = detect_type(text, source.get("kind", "media"))
    countries = detect_countries(text, source.get("home"))
    mw, mwh, cap = extract_capacity(text)
    item.update(
        sectors=sectors,
        type=itype,
        countries=countries,
        regions=sorted({REGION_OF.get(c, "Global") for c in countries}),
        capacity_mw=mw,
        capacity_mwh=mwh,
        capacity=cap,
    )
    return item

# ======================================================================
# core/fetch.py
# ======================================================================
# Concurrent feed fetching with a dependency-free RSS/Atom parser.
import hashlib
import html
import re
import time
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

import requests


UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36 EnergyIntelBot/1.0")
TIMEOUT = 15
_TAG_RE = re.compile(r"<[^>]+>")
_WS_RE = re.compile(r"\s+")


def _clean(text: str, limit: int = 400) -> str:
    if not text:
        return ""
    text = html.unescape(_TAG_RE.sub(" ", text))
    text = _WS_RE.sub(" ", text).strip()
    return text[:limit] + ("…" if len(text) > limit else "")


def _parse_date(value: str):
    if not value:
        return None
    value = value.strip()
    try:
        dt = parsedate_to_datetime(value)
    except (TypeError, ValueError):
        try:
            dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
        except ValueError:
            return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def _local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1].lower()


def _child_text(el, *names):
    for child in el:
        if _local(child.tag) in names:
            if child.text and child.text.strip():
                return child.text
            href = child.attrib.get("href")
            if href:
                return href
    return ""


def parse_feed(content: bytes):
    """Parse RSS 2.0, RSS 1.0/RDF or Atom. Returns list of dicts."""
    root = ET.fromstring(content)
    entries = [el for el in root.iter() if _local(el.tag) in ("item", "entry")]
    out = []
    for e in entries:
        title = _clean(_child_text(e, "title"), 300)
        link = ""
        for child in e:
            if _local(child.tag) == "link":
                rel = child.attrib.get("rel", "alternate")
                link = child.attrib.get("href") or (child.text or "")
                if rel == "alternate" and link:
                    break
        link = link.strip()
        summary = _child_text(e, "description", "summary", "content", "encoded")
        published = _parse_date(_child_text(e, "pubdate", "published", "updated", "date", "issued"))
        publisher = ""
        for child in e:
            if _local(child.tag) == "source" and child.text:
                publisher = child.text.strip()
        if title and link:
            out.append({"title": title, "link": link, "summary": _clean(summary),
                        "published": published, "publisher": publisher})
    return out


def _get(url: str) -> bytes:
    r = requests.get(url, headers={"User-Agent": UA, "Accept": "application/rss+xml, application/xml, text/xml, */*"},
                     timeout=TIMEOUT)
    r.raise_for_status()
    return r.content


def fetch_source(src: dict):
    """Returns (items, status dict)."""
    t0 = time.time()
    errors, items, used = [], [], None
    for url in src.get("feeds", []):
        try:
            items = parse_feed(_get(url))
            if items:
                used = "direct feed"
                break
        except Exception as ex:  # noqa: BLE001 - we report every failure in the health panel
            errors.append(f"{type(ex).__name__}: {str(ex)[:120]}")
    if not items and src.get("fallback"):
        try:
            items = parse_feed(_get(src["fallback"]))
            used = "news index"
        except Exception as ex:  # noqa: BLE001
            errors.append(f"fallback {type(ex).__name__}: {str(ex)[:120]}")

    now = datetime.now(timezone.utc)
    rows = []
    for it in items:
        title = it["title"]
        # Google News appends " - Publisher" to titles
        if used == "news index" and " - " in title:
            head, tail = title.rsplit(" - ", 1)
            if len(tail) < 60:
                title, it["publisher"] = head, it["publisher"] or tail
        it["title"] = title
        it["source"] = src["name"]
        it["publisher"] = it["publisher"] or src["name"]
        it["published"] = it["published"] or now
        it["id"] = hashlib.sha1((title.lower().strip()[:120]).encode()).hexdigest()[:16]
        rows.append(enrich(it, src))

    status = {"source": src["name"], "kind": src.get("kind", "media"), "ok": bool(rows), "items": len(rows),
              "via": used or "-", "seconds": round(time.time() - t0, 1),
              "error": "; ".join(errors) if not rows else ""}
    return rows, status


def fetch_all(sources=None, workers: int = 12):
    sources = sources or SOURCES
    all_rows, statuses = [], []
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(fetch_source, s): s for s in sources}
        for f in as_completed(futures):
            try:
                rows, st = f.result()
            except Exception as ex:  # noqa: BLE001
                s = futures[f]
                rows, st = [], {"source": s["name"], "kind": s.get("kind"), "ok": False, "items": 0,
                                "via": "-", "seconds": 0, "error": str(ex)[:150]}
            all_rows.extend(rows)
            statuses.append(st)
    return all_rows, statuses

# ======================================================================
# core/store.py
# ======================================================================
# DataFrame building, de-duplication and the on-disk archive used for history.
import re
from pathlib import Path

import pandas as pd

ARCHIVE = Path(__file__).resolve().parent / "data" / "archive.csv.gz"
LIST_COLS = ["sectors", "countries", "regions"]
KIND_RANK = {"media": 0, "regulation": 1, "tender": 2}
RETENTION_DAYS = 365

_DEADLINE_RE = re.compile(
    r"(?:last date|deadline|due (?:date|by|on)?|bid submission|submissions? (?:due|by)|closes?(?: on)?|by)\s*(?:is|:|on)?\s*"
    r"((?:\d{1,2}(?:st|nd|rd|th)?\s+[A-Z][a-z]+,?\s+\d{4})|(?:[A-Z][a-z]+\s+\d{1,2},?\s+\d{4}))",
    re.I,
)


def extract_deadline(text: str):
    m = _DEADLINE_RE.search(text or "")
    if not m:
        return pd.NaT
    return pd.to_datetime(m.group(1).replace("st ", " ").replace("nd ", " ").replace("rd ", " ").replace("th ", " "),
                          errors="coerce", utc=True)


def to_frame(rows, kinds: dict) -> pd.DataFrame:
    if not rows:
        return pd.DataFrame(columns=["id", "title", "link", "summary", "published", "publisher", "source", "type",
                                     "capacity", "capacity_mw", "capacity_mwh", "kind", *LIST_COLS])
    df = pd.DataFrame(rows)
    df["kind"] = df["source"].map(kinds).fillna("media")
    df["published"] = pd.to_datetime(df["published"], utc=True, errors="coerce")
    return df


def _serialise(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    for c in LIST_COLS:
        out[c] = out[c].apply(lambda v: "|".join(v) if isinstance(v, (list, tuple)) else (v or ""))
    return out


def _deserialise(df: pd.DataFrame) -> pd.DataFrame:
    for c in LIST_COLS:
        df[c] = df[c].fillna("").astype(str).apply(lambda s: [x for x in s.split("|") if x])
    df["published"] = pd.to_datetime(df["published"], utc=True, errors="coerce", format="mixed")
    return df


def load_archive() -> pd.DataFrame:
    if not ARCHIVE.exists():
        return pd.DataFrame()
    try:
        return _deserialise(pd.read_csv(ARCHIVE))
    except Exception:  # noqa: BLE001 - corrupted archive should never take the app down
        return pd.DataFrame()


def merge(*frames: pd.DataFrame) -> pd.DataFrame:
    frames = [f for f in frames if f is not None and not f.empty]
    if not frames:
        return to_frame([], {})
    df = pd.concat(frames, ignore_index=True)
    df["_rank"] = df["kind"].map(KIND_RANK).fillna(3)
    df = (df.sort_values(["_rank", "published"], ascending=[True, False])
            .drop_duplicates("id", keep="first")
            .drop_duplicates("link", keep="first")
            .drop(columns="_rank"))
    cutoff = pd.Timestamp.now(tz="UTC") - pd.Timedelta(days=RETENTION_DAYS)
    df = df[df["published"] >= cutoff]
    df["deadline"] = df["summary"].fillna("").map(extract_deadline)
    return df.sort_values("published", ascending=False).reset_index(drop=True)


def save_archive(df: pd.DataFrame) -> None:
    ARCHIVE.parent.mkdir(parents=True, exist_ok=True)
    _serialise(df.drop(columns=["deadline"], errors="ignore")).to_csv(ARCHIVE, index=False, compression="gzip")

# ======================================================================
# ui/style.py
# ======================================================================
# Visual system: Stripe-inspired layout with a solar 'sun stripe' gradient accent.

INK = "#0A2540"
MUTED = "#425466"
INDIGO = "#635BFF"
SECTOR_COLORS = {
    "Solar": "#F59E0B",
    "BESS": "#635BFF",
    "Wind": "#06B6D4",
    "Data Center": "#EC4899",
    "Grid": "#10B981",
    "Hydrogen": "#8B5CF6",
    "General": "#94A3B8",
}
TYPE_COLORS = {
    "RFP / Tender": "#DC2626",
    "Policy & Regulation": "#7C3AED",
    "Deals & Finance": "#059669",
    "Projects": "#0284C7",
    "News": "#64748B",
}

# Change these two lines to swap typefaces (any Google Font works).
FONT = "Plus Jakarta Sans"
FONT_URL = "https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap"
FONT_STACK = f"'{FONT}', 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"

# Simple line icons used in headline graphics
SECTOR_ICONS = {
    "Solar": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v2.5M12 19.5V22M2 12h2.5M19.5 12H22M4.9 4.9l1.8 1.8M17.3 17.3l1.8 1.8M4.9 19.1l1.8-1.8M17.3 6.7l1.8-1.8"/></svg>',
    "BESS": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="2.5" y="7" width="17" height="10" rx="2"/><path d="M21.5 10.5v3M11.5 9l-2.5 3.5h3.5L10 16"/></svg>',
    "Wind": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="9" r="1.4"/><path d="M12 7.6V2.5M13.2 9.7l4.4 2.6M10.8 9.7l-4.4 2.6M12 10.5 11 22h2l-1-11.5"/></svg>',
    "Data Center": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><rect x="3.5" y="3" width="17" height="5" rx="1.5"/><rect x="3.5" y="9.5" width="17" height="5" rx="1.5"/><rect x="3.5" y="16" width="17" height="5" rx="1.5"/><path d="M7 5.5h.01M7 12h.01M7 18.5h.01M11 5.5h6M11 12h6M11 18.5h6"/></svg>',
    "Grid": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M13 2 4.5 13.5H12L11 22l8.5-11.5H12L13 2z"/></svg>',
    "Hydrogen": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z"/></svg>',
    "General": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M4 5h16M4 10h16M4 15h10M4 20h7"/></svg>',
}

CSS = f"""
<style>
@import url('{FONT_URL}');
html, body, .stApp, .stApp p, .stApp span, .stApp div, .stApp label, .stApp li, .stApp a, .stApp td, .stApp th,
.stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp h5, .stApp h6, .stApp input, .stApp textarea, .stApp button,
.stApp select, [data-baseweb] *, .stMarkdown, .stCaption, [data-testid="stSidebar"] * {{
  font-family: {FONT_STACK} !important;
}}
/* keep Streamlit's icon font intact */
[data-testid="stIconMaterial"], .material-symbols-rounded, .material-icons, span[class*="material-symbols"] {{
  font-family: 'Material Symbols Rounded' !important;
}}
.stApp {{ -webkit-font-smoothing: antialiased; color: {INK}; }}
.stApp p, .stApp li, .stApp label {{ color: {MUTED}; }}
.stApp {{ background: #F6F9FC; }}
#MainMenu, footer, header [data-testid="stToolbar"] {{ visibility: hidden; }}
.block-container {{ padding-top: 1.2rem; max-width: 1400px; }}

/* sun stripe hero */
.hero {{
  position: relative; overflow: hidden; border-radius: 18px; padding: 28px 32px 26px 32px; margin-bottom: 18px;
  background: linear-gradient(120deg, #0A2540 0%, #1A1F71 45%, #3A2C8F 100%); color: #fff;
  box-shadow: 0 30px 60px -12px rgba(50,50,93,.25), 0 18px 36px -18px rgba(0,0,0,.3);
}}
.hero:before {{
  content: ""; position: absolute; inset: -40% -10% auto auto; width: 70%; height: 220%; transform: rotate(-12deg);
  background: linear-gradient(100deg, rgba(255,186,8,.0) 0%, rgba(255,186,8,.55) 30%, rgba(255,99,72,.55) 55%,
              rgba(99,91,255,.55) 78%, rgba(0,212,255,.0) 100%);
  filter: blur(28px); opacity: .9;
}}
.hero > * {{ position: relative; }}
.hero h1 {{ font-size: 30px; font-weight: 800; letter-spacing: -.02em; margin: 0 0 4px 0; color: #fff; }}
.hero p {{ color: #C9D6EA; margin: 0; font-size: 15px; }}
.live {{ display:inline-flex; align-items:center; gap:8px; background: rgba(255,255,255,.12); border:1px solid rgba(255,255,255,.18);
  padding: 4px 12px; border-radius: 999px; font-size: 12px; font-weight:600; letter-spacing:.04em; margin-bottom: 12px; }}
.dot {{ width:8px; height:8px; border-radius:50%; background:#22C55E; box-shadow:0 0 0 0 rgba(34,197,94,.7); animation:pulse 1.8s infinite; }}
@keyframes pulse {{ 0%{{box-shadow:0 0 0 0 rgba(34,197,94,.7)}} 70%{{box-shadow:0 0 0 10px rgba(34,197,94,0)}} 100%{{box-shadow:0 0 0 0 rgba(34,197,94,0)}} }}

/* KPI tiles */
.kpi {{ background:#fff; border-radius:14px; padding:16px 18px; border:1px solid #E3E8EE;
  box-shadow: 0 2px 5px -1px rgba(50,50,93,.08), 0 1px 3px -1px rgba(0,0,0,.05); height: 100%; }}
.kpi .label {{ color:{MUTED}; font-size:12px; font-weight:600; text-transform:uppercase; letter-spacing:.06em; }}
.kpi .value {{ color:{INK}; font-size:28px; font-weight:800; letter-spacing:-.02em; margin-top:2px; }}
.kpi .sub {{ color:#8792A2; font-size:12px; margin-top:2px; }}
.kpi .bar {{ height:3px; border-radius:3px; margin-top:10px; }}

/* cards */
.card {{ background:#fff; border:1px solid #E3E8EE; border-radius:14px; padding:16px 18px; margin-bottom:12px;
  transition: all .15s ease; box-shadow: 0 1px 3px rgba(50,50,93,.06); }}
.card:hover {{ transform: translateY(-1px); box-shadow: 0 13px 27px -5px rgba(50,50,93,.18), 0 8px 16px -8px rgba(0,0,0,.2); border-color:#C7D2FE; }}
.card a.t {{ color:{INK}; font-weight:700; font-size:16px; text-decoration:none; line-height:1.35; }}
.card a.t:hover {{ color:{INDIGO}; }}
.card .meta {{ color:#8792A2; font-size:12.5px; margin: 4px 0 8px 0; }}
.card .sum {{ color:{MUTED}; font-size:13.5px; line-height:1.5; margin-bottom:10px; }}
.pill {{ display:inline-block; font-size:11px; font-weight:600; padding:3px 9px; border-radius:999px; margin:0 6px 4px 0; }}
.pill.o {{ background:#F1F5F9; color:#334155; }}
.pill.cap {{ background:#FFF7ED; color:#C2410C; border:1px solid #FED7AA; }}
.pill.watch {{ background:#FEF9C3; color:#854D0E; border:1px solid #FDE68A; }}
.new {{ background:{INDIGO}; color:#fff; font-size:10px; font-weight:700; padding:2px 7px; border-radius:6px; margin-left:6px; vertical-align:middle; }}

/* brief columns */
.brief {{ background:#fff; border:1px solid #E3E8EE; border-radius:14px; padding:14px 16px; height:100%; }}
.brief h4 {{ margin:0 0 8px 0; font-size:13px; text-transform:uppercase; letter-spacing:.06em; }}
.brief a {{ display:block; color:{INK}; font-size:13.5px; font-weight:600; text-decoration:none; padding:7px 0; border-top:1px solid #F1F5F9; line-height:1.35; }}
.brief a:hover {{ color:{INDIGO}; }}
.brief span {{ color:#8792A2; font-size:11.5px; font-weight:500; }}

.section-title {{ color:{INK}; font-weight:800; font-size:20px; letter-spacing:-.01em; margin: 6px 0 10px 0; }}
.stTabs [data-baseweb="tab-list"] {{ gap: 4px; background:#fff; padding:6px; border-radius:12px; border:1px solid #E3E8EE; }}
.stTabs [data-baseweb="tab"] {{ height:38px; border-radius:8px; padding:0 16px; font-weight:600; color:{MUTED}; }}
.stTabs [aria-selected="true"] {{ background:{INDIGO} !important; color:#fff !important; }}
.stTabs [data-baseweb="tab-highlight"], .stTabs [data-baseweb="tab-border"] {{ display:none; }}
section[data-testid="stSidebar"] {{ background:#fff; border-right:1px solid #E3E8EE; }}
section[data-testid="stSidebar"] .sb-brand {{ font-weight:800; color:{INK}; font-size:18px; letter-spacing:-.01em; }}
section[data-testid="stSidebar"] .sb-brand b {{ background: linear-gradient(90deg,#F59E0B,#EF4444,#635BFF); -webkit-background-clip:text; color:transparent; }}
.stButton>button, .stDownloadButton>button {{ border-radius:8px; font-weight:600; border:1px solid #E3E8EE; }}
.stDownloadButton>button {{ background:{INDIGO}; color:#fff; border:none; }}
.login {{ max-width:420px; margin: 8vh auto 0 auto; background:#fff; padding:32px; border-radius:16px; border:1px solid #E3E8EE;
  box-shadow: 0 30px 60px -12px rgba(50,50,93,.25); }}

/* live headline ticker */
.ticker {{ display:flex; align-items:center; background:#0A2540; border-radius:12px; overflow:hidden; margin: -6px 0 18px 0; height:42px; }}
.ticker .tag {{ flex:0 0 auto; background: linear-gradient(90deg,#F59E0B,#EF4444); color:#fff; font-weight:800; font-size:12px;
  letter-spacing:.08em; padding: 0 16px; height:100%; display:flex; align-items:center; gap:8px; }}
.ticker .viewport {{ overflow:hidden; flex:1; position:relative; }}
.ticker .track {{ display:inline-flex; gap:42px; white-space:nowrap; padding-left:42px; animation: tick 160s linear infinite; }}
.ticker:hover .track {{ animation-play-state: paused; }}
.ticker a {{ color:#E2E8F0 !important; text-decoration:none; font-size:13.5px; font-weight:600; display:inline-flex; align-items:center; gap:8px; }}
.ticker a:hover {{ color:#fff !important; }}
.ticker a i {{ width:8px; height:8px; border-radius:50%; display:inline-block; }}
@keyframes tick {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-50%); }} }}

/* headline graphics */
.headline {{ position:relative; border-radius:16px; overflow:hidden; background:#fff; border:1px solid #E3E8EE; height:100%;
  box-shadow: 0 13px 27px -5px rgba(50,50,93,.12), 0 8px 16px -8px rgba(0,0,0,.12); }}
.headline .art {{ position:relative; height:132px; overflow:hidden; display:flex; align-items:flex-end; padding:16px 18px; }}
.headline .art svg.big {{ position:absolute; right:-18px; top:-18px; width:150px; height:150px; color:rgba(255,255,255,.28); }}
.headline .art .num {{ color:#fff; font-size:34px; font-weight:800; letter-spacing:-.03em; line-height:1; }}
.headline .art .num small {{ font-size:13px; font-weight:600; opacity:.85; margin-left:6px; letter-spacing:0; }}
.headline .art .lab {{ position:absolute; top:14px; left:18px; color:#fff; font-size:11px; font-weight:800; letter-spacing:.1em;
  background: rgba(255,255,255,.18); padding:4px 10px; border-radius:999px; backdrop-filter: blur(4px); }}
.headline .body {{ padding:14px 18px 16px 18px; }}
.headline .body a {{ color:{INK} !important; font-weight:800; font-size:17px; line-height:1.3; text-decoration:none; letter-spacing:-.01em; }}
.headline .body a:hover {{ color:{INDIGO} !important; }}
.headline .body .m {{ color:#8792A2; font-size:12.5px; margin-top:8px; }}
.secicon {{ display:inline-flex; width:28px; height:28px; border-radius:8px; align-items:center; justify-content:center; margin-right:8px; vertical-align:middle; }}
.secicon svg {{ width:17px; height:17px; }}

/* chart containers */
[data-testid="stPlotlyChart"] {{ background:#fff; border:1px solid #E3E8EE; border-radius:14px; padding:6px 6px 0 6px;
  box-shadow: 0 1px 3px rgba(50,50,93,.06); }}
</style>
"""

# ======================================================================
# streamlit_app.py
# ======================================================================
# GridPulse - live Solar / BESS / Wind / Data Center news, RFP and market-regulation intelligence.
import html
import sys
import time
from pathlib import Path

# Make sure the repo root (where core/ and ui/ live) is importable on any host.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from datetime import datetime, timedelta, timezone

import pandas as pd
import plotly.express as px
import streamlit as st


APP_NAME = "GridPulse"
REFRESH_SEC = 600          # live re-fetch every 10 minutes
PAGE_SIZE = 30

st.set_page_config(page_title=f"{APP_NAME} | Energy Market Intelligence", page_icon="⚡", layout="wide",
                   initial_sidebar_state="expanded")
st.markdown(CSS, unsafe_allow_html=True)


# ------------------------------------------------------------------ access control
def _secret(key, default=None):
    try:
        return st.secrets.get(key, default)
    except Exception:  # noqa: BLE001 - no secrets file configured
        return default


def gate() -> bool:
    users = _secret("users")            # [users] table in secrets: name = "password"
    single = _secret("APP_PASSWORD")
    if not users and not single:
        return True                      # open mode (local dev / public demo)
    if st.session_state.get("authed"):
        return True
    st.markdown(f"""<div class="login"><div class="live"><span class="dot"></span>LIVE MARKET INTELLIGENCE</div>
        <h2 style="color:{INK};margin:0 0 4px 0;font-weight:800">{APP_NAME}</h2>
        <p style="color:#425466;margin:0 0 6px 0">Sign in to your subscription.</p></div>""", unsafe_allow_html=True)
    _, mid, _ = st.columns([1, 1.2, 1])
    with mid:
        with st.form("login"):
            user = st.text_input("Email / username") if users else None
            pw = st.text_input("Password", type="password")
            if st.form_submit_button("Sign in", use_container_width=True):
                ok = (users and user in users and str(users[user]) == pw) or (single and pw == single)
                if ok:
                    st.session_state.authed = True
                    st.session_state.user = user or "subscriber"
                    st.rerun()
                st.error("Invalid credentials")
    return False


if not gate():
    st.stop()


# ------------------------------------------------------------------ data
@st.cache_data(ttl=REFRESH_SEC, show_spinner=False)
def load_data():
    rows, statuses = fetch_all()
    kinds = {s["name"]: s.get("kind", "media") for s in SOURCES}
    df = merge(to_frame(rows, kinds), load_archive())
    return df, statuses, time.time()


with st.spinner("Pulling the latest market signals from all sources…"):
    df_all, statuses, loaded_at = load_data()

now = pd.Timestamp.now(tz="UTC")


def has_any(values, selected):
    return bool(set(values) & set(selected))


# ------------------------------------------------------------------ sidebar filters
with st.sidebar:
    st.markdown(f'<div class="sb-brand">⚡ Grid<b>Pulse</b></div>'
                f'<div style="color:#8792A2;font-size:12px;margin-bottom:14px">Energy market intelligence</div>',
                unsafe_allow_html=True)

    window = st.selectbox("Time window", ["Last 24 hours", "Last 3 days", "Last 7 days", "Last 30 days",
                                          "Last 90 days", "All history", "Custom range"], index=2)
    if window == "Custom range":
        d = st.date_input("Date range", value=(datetime.now().date() - timedelta(days=14), datetime.now().date()))
        start = pd.Timestamp(d[0], tz="UTC") if isinstance(d, tuple) and d else now - pd.Timedelta(days=14)
        end = (pd.Timestamp(d[1], tz="UTC") + pd.Timedelta(days=1)) if isinstance(d, tuple) and len(d) == 2 else now
    else:
        days = {"Last 24 hours": 1, "Last 3 days": 3, "Last 7 days": 7, "Last 30 days": 30,
                "Last 90 days": 90, "All history": 3650}[window]
        start, end = now - pd.Timedelta(days=days), now + pd.Timedelta(days=1)

    sector_opts = CORE_SECTORS + ["Grid", "Hydrogen", "General"]
    sectors = st.multiselect("Sector", sector_opts, default=sector_opts)
    type_opts = list(TYPE_COLORS)
    types = st.multiselect("Content type", type_opts, default=type_opts)

    all_regions = sorted({r for v in df_all.get("regions", []) for r in v}) if not df_all.empty else []
    regions = st.multiselect("Region", all_regions, placeholder="All regions")
    country_pool = df_all if not regions else df_all[df_all["regions"].apply(lambda v: has_any(v, regions))]
    country_counts = pd.Series([c for v in country_pool.get("countries", []) for c in v]).value_counts() \
        if not country_pool.empty else pd.Series(dtype=int)
    countries = st.multiselect("Country", list(country_counts.index), placeholder="All countries",
                               format_func=lambda c: f"{c}  ({country_counts.get(c, 0)})")

    q = st.text_input("Search", placeholder="e.g. SECI, FERC 1920, Tesla Megapack, hyperscale")
    watch_raw = st.text_input("Watchlist (comma separated)", placeholder="NextEra, Adani, Fluence, AWS",
                              help="Matching items are highlighted and counted in the KPI bar.")
    watch = [w.strip().lower() for w in watch_raw.split(",") if w.strip()]
    min_mw = st.number_input("Min. project size (MW or MWh)", min_value=0, value=0, step=50)

    src_opts = sorted(df_all["source"].unique()) if not df_all.empty else []
    sources = st.multiselect("Sources", src_opts, placeholder="All sources")

    st.divider()
    if st.button("↻  Refresh now", use_container_width=True):
        load_data.clear()
        st.rerun()
    if st.session_state.get("authed"):
        st.caption(f"Signed in as {st.session_state.get('user')}")


# ------------------------------------------------------------------ apply filters
df = df_all.copy()
if not df.empty:
    df = df[(df["published"] >= start) & (df["published"] < end)]
    if sectors:
        df = df[df["sectors"].apply(lambda v: has_any(v, sectors))]
    if types:
        df = df[df["type"].isin(types)]
    if regions:
        df = df[df["regions"].apply(lambda v: has_any(v, regions))]
    if countries:
        df = df[df["countries"].apply(lambda v: has_any(v, countries))]
    if sources:
        df = df[df["source"].isin(sources)]
    if q:
        blob = (df["title"].fillna("") + " " + df["summary"].fillna("") + " " + df["publisher"].fillna("")).str.lower()
        for term in q.lower().split():
            df = df[blob.loc[df.index].str.contains(term, regex=False)]
    if min_mw:
        df = df[(df["capacity_mw"].fillna(0) >= min_mw) | (df["capacity_mwh"].fillna(0) >= min_mw)]
    df["watch"] = (df["title"].fillna("") + " " + df["summary"].fillna("")).str.lower().apply(
        lambda t: [w for w in watch if w in t])


# ------------------------------------------------------------------ hero + live ticker
@st.fragment(run_every=60)
def hero():
    age = time.time() - loaded_at
    if age > REFRESH_SEC + 5:
        st.rerun(scope="app")      # cache expired -> pull fresh data
    ok = sum(s["ok"] for s in statuses)
    mins = int(age // 60)
    st.markdown(f"""<div class="hero"><div class="live"><span class="dot"></span>LIVE · updated {mins} min ago ·
        {ok}/{len(statuses)} sources online</div>
        <h1>Solar · BESS · Wind · Data Center intelligence</h1>
        <p>News, RFPs, tenders and market regulation from {len(SOURCES)} feeds across the US, India, Europe and beyond —
        tagged by sector, country and project size, refreshed every {REFRESH_SEC // 60} minutes.</p></div>""",
                unsafe_allow_html=True)


hero()


def ticker(frame):
    if frame.empty:
        return
    items = "".join(
        f'<a href="{html.escape(r.link)}" target="_blank"><i style="background:{SECTOR_COLORS.get(r.sectors[0], INDIGO)}"></i>'
        f'{html.escape(r.title)}<span style="color:#8792A2;font-weight:500">&nbsp;· {html.escape(str(r.publisher))}</span></a>'
        for r in frame.head(25).itertuples())
    st.markdown(f'<div class="ticker"><div class="tag"><span class="dot"></span>LATEST</div>'
                f'<div class="viewport"><div class="track">{items}{items}</div></div></div>', unsafe_allow_html=True)


ticker(df_all)

if df_all.empty:
    st.warning("No data yet — every source is unreachable from this server. Check the **Sources** health table "
               "below; on Streamlit Cloud this normally resolves on the next refresh.")


def kpi(col, label, value, sub, color):
    col.markdown(f'<div class="kpi"><div class="label">{label}</div><div class="value">{value}</div>'
                 f'<div class="sub">{sub}</div><div class="bar" style="background:{color}"></div></div>',
                 unsafe_allow_html=True)


def n_last(frame, hours):
    return int((frame["published"] >= now - pd.Timedelta(hours=hours)).sum()) if not frame.empty else 0


k = st.columns(6)
rfp = df[df["type"] == "RFP / Tender"] if not df.empty else df
reg = df[df["type"] == "Policy & Regulation"] if not df.empty else df
kpi(k[0], "Signals in view", f"{len(df):,}", f"{n_last(df, 24)} in last 24h", INDIGO)
kpi(k[1], "RFPs & tenders", f"{len(rfp):,}", f"{n_last(rfp, 72)} in last 72h", TYPE_COLORS["RFP / Tender"])
kpi(k[2], "Regulatory moves", f"{len(reg):,}", f"{n_last(reg, 72)} in last 72h", TYPE_COLORS["Policy & Regulation"])
tender_gw = rfp["capacity_mw"].fillna(0).sum() / 1000 if not rfp.empty else 0
tender_gwh = rfp["capacity_mwh"].fillna(0).sum() / 1000 if not rfp.empty else 0
kpi(k[3], "Tendered capacity", f"{tender_gw:,.1f} GW", f"+ {tender_gwh:,.1f} GWh storage", SECTOR_COLORS["Solar"])
n_c = len({c for v in df.get("countries", []) for c in v if c != "Global"}) if not df.empty else 0
kpi(k[4], "Countries", f"{n_c}", "with activity in window", SECTOR_COLORS["Wind"])
n_watch = int(df["watch"].apply(bool).sum()) if not df.empty else 0
kpi(k[5], "Watchlist hits", f"{n_watch}", ", ".join(watch[:3]) or "add names in sidebar", SECTOR_COLORS["Data Center"])
st.write("")


# ------------------------------------------------------------------ renderers
def ago(ts):
    if pd.isna(ts):
        return ""
    s = (now - ts).total_seconds()
    if s < 3600:
        return f"{max(int(s // 60), 1)} min ago"
    if s < 86400:
        return f"{int(s // 3600)} h ago"
    return ts.strftime("%d %b %Y")


def pill(text, color, solid=False):
    if solid:
        return f'<span class="pill" style="background:{color};color:#fff">{html.escape(text)}</span>'
    return f'<span class="pill" style="background:{color}1A;color:{color};border:1px solid {color}40">{html.escape(text)}</span>'


def card(r):
    is_new = (now - r["published"]) < pd.Timedelta(hours=6) if pd.notna(r["published"]) else False
    pills = pill(r["type"], TYPE_COLORS.get(r["type"], "#64748B"), solid=True)
    pills += "".join(pill(s, SECTOR_COLORS.get(s, "#94A3B8")) for s in r["sectors"])
    pills += "".join(f'<span class="pill o">📍 {html.escape(c)}</span>' for c in r["countries"][:4])
    if r.get("capacity"):
        pills += f'<span class="pill cap">⚡ {html.escape(r["capacity"])}</span>'
    if pd.notna(r.get("deadline")):
        pills += f'<span class="pill cap">⏳ Due {r["deadline"]:%d %b %Y}</span>'
    for w in r.get("watch", []) or []:
        pills += f'<span class="pill watch">★ {html.escape(w)}</span>'
    summary = html.escape(r["summary"] or "") if isinstance(r["summary"], str) else ""
    return (f'<div class="card"><a class="t" href="{html.escape(r["link"])}" target="_blank">{html.escape(r["title"])}</a>'
            f'{"<span class=new>NEW</span>" if is_new else ""}'
            f'<div class="meta">{html.escape(str(r["publisher"]))} · {ago(r["published"])} · via {html.escape(r["source"])}</div>'
            f'{f"<div class=sum>{summary}</div>" if summary else ""}<div>{pills}</div></div>')


def feed(frame, key):
    if frame.empty:
        st.info("Nothing matches these filters yet. Widen the time window or clear a filter.")
        return
    pages = max(1, -(-len(frame) // PAGE_SIZE))
    c1, c2 = st.columns([4, 1])
    c1.caption(f"{len(frame):,} items · newest first")
    page = c2.number_input("Page", 1, pages, 1, key=f"pg_{key}", label_visibility="collapsed") if pages > 1 else 1
    chunk = frame.iloc[(page - 1) * PAGE_SIZE: page * PAGE_SIZE]
    st.markdown("".join(card(r) for _, r in chunk.iterrows()), unsafe_allow_html=True)
    if pages > 1:
        st.caption(f"Page {page} of {pages}")


def export(frame, name):
    if frame.empty:
        return
    out = frame.copy()
    for c in ("sectors", "countries", "regions", "watch"):
        if c in out:
            out[c] = out[c].apply(lambda v: ", ".join(v) if isinstance(v, list) else v)
    cols = [c for c in ["published", "title", "type", "sectors", "countries", "regions", "capacity", "deadline",
                        "publisher", "source", "link", "summary"] if c in out]
    st.download_button(f"⬇ Export {len(out):,} rows (CSV)", out[cols].to_csv(index=False).encode(),
                       file_name=f"gridpulse_{name}_{datetime.now():%Y%m%d_%H%M}.csv", mime="text/csv")


def explode(frame, col, name):
    return frame[["id", "published", col]].explode(col).rename(columns={col: name})


_PF = FONT_STACK.replace("'", "")
PLOT_LAYOUT = dict(
    font=dict(family=_PF, color=INK, size=12.5), plot_bgcolor="#fff", paper_bgcolor="#fff",
    margin=dict(l=14, r=14, t=54, b=14), hoverlabel=dict(font=dict(family=_PF)),
    legend=dict(orientation="h", y=-0.16, x=0, title=None),
)


def styled(fig, height=340, **kw):
    fig.update_layout(**PLOT_LAYOUT)
    fig.update_layout(title=dict(font=dict(size=15, color=INK, family=_PF), x=0.02, xanchor="left"))
    fig.update_xaxes(showgrid=False, linecolor="#E3E8EE", title=None)
    fig.update_yaxes(gridcolor="#F1F5F9", zeroline=False, title=None)
    fig.update_layout(height=height, **kw)
    return fig


def time_bins(frame):
    span = (frame["published"].max() - frame["published"].min()).total_seconds() / 86400
    return "D" if span >= 4 else ("6h" if span >= 1 else "h")


def fmt_cap(v, unit):
    if v >= 1000:
        return f"{v / 1000:,.1f}".removesuffix(".0"), f"G{unit}"
    return f"{v:,.0f}", f"M{unit}"


def pick_headlines(frame, n=3):
    recent = frame[frame["published"] >= now - pd.Timedelta(days=3)]
    if len(recent) < n:
        recent = frame
    age_days = (now - recent["published"]).dt.total_seconds() / 86400
    size = (recent["capacity_mw"].fillna(0) + recent["capacity_mwh"].fillna(0)).clip(upper=5000) / 1000
    score = (recent["type"].eq("RFP / Tender") * 3 + recent["type"].isin(["Policy & Regulation", "Deals & Finance"]) * 1.5
             + size - age_days)
    order = list(score.sort_values(ascending=False).index)
    picked, seen = [], set()
    for idx in order:                      # one headline per sector first
        sec = recent.at[idx, "sectors"][0]
        if sec not in seen:
            picked.append(idx)
            seen.add(sec)
        if len(picked) == n:
            break
    for idx in order:
        if len(picked) >= n:
            break
        if idx not in picked:
            picked.append(idx)
    return recent.loc[picked]


def headline_card(r):
    sec = r["sectors"][0]
    color = SECTOR_COLORS.get(sec, INDIGO)
    if r["capacity_mw"] > 0:
        num, unit = fmt_cap(r["capacity_mw"], "W")
    elif r["capacity_mwh"] > 0:
        num, unit = fmt_cap(r["capacity_mwh"], "Wh")
    else:
        num, unit = html.escape(sec), html.escape(", ".join(r["countries"][:2]))
    return (f'<div class="headline"><div class="art" style="background:linear-gradient(135deg,{color} 0%,'
            f'{color}CC 45%,#0A2540 125%)">'
            f'<span class="lab">{html.escape(r["type"].upper())}</span>'
            f'<span class="big" style="position:absolute;right:-14px;top:-14px;width:150px;height:150px;color:rgba(255,255,255,.25)">'
            f'{SECTOR_ICONS.get(sec, SECTOR_ICONS["General"]).replace("<svg ", "<svg width=150 height=150 ")}</span>'
            f'<div class="num">{num}<small>{unit}</small></div></div>'
            f'<div class="body"><a href="{html.escape(r["link"])}" target="_blank">{html.escape(r["title"])}</a>'
            f'<div class="m">{html.escape(str(r["publisher"]))} · {ago(r["published"])} · 📍 '
            f'{html.escape(", ".join(r["countries"][:3]))}</div></div></div>')


def sector_icon(sec):
    c = SECTOR_COLORS.get(sec, INDIGO)
    return (f'<span class="secicon" style="background:{c}1A;color:{c}">'
            f'{SECTOR_ICONS.get(sec, SECTOR_ICONS["General"])}</span>')


# ------------------------------------------------------------------ tabs
t_feed, t_rfp, t_reg, t_deal, t_ana, t_src = st.tabs(
    ["📰  Live Feed", "📑  RFPs & Tenders", "⚖️  Regulation", "💰  Deals & PPAs", "📊  Analytics", "🛰  Sources"])

with t_feed:
    if not df.empty:
        st.markdown('<div class="section-title">Top headlines</div>', unsafe_allow_html=True)
        heads = pick_headlines(df)
        for col, (_, r) in zip(st.columns(3), heads.iterrows()):
            col.markdown(headline_card(r), unsafe_allow_html=True)
        st.write("")

        g1, g2, g3 = st.columns([1.7, 1, 1.1])
        sx = explode(df, "sectors", "sector")
        sx["t"] = sx["published"].dt.tz_convert(None).dt.floor(time_bins(df))
        vol = sx.groupby(["t", "sector"]).size().reset_index(name="items")
        fig = px.area(vol, x="t", y="items", color="sector", color_discrete_map=SECTOR_COLORS,
                      line_shape="spline", title="Market pulse · signals over time")
        g1.plotly_chart(styled(fig), use_container_width=True)
        mix = sx.groupby("sector").size().reset_index(name="items")
        fig = px.pie(mix, names="sector", values="items", hole=0.68, color="sector",
                     color_discrete_map=SECTOR_COLORS, title="Sector share")
        fig.update_traces(textinfo="percent", textfont_size=11, marker=dict(line=dict(color="#fff", width=2)))
        fig.add_annotation(text=f"<b>{len(df):,}</b><br><span style='font-size:11px'>signals</span>",
                           showarrow=False, font=dict(size=20, color=INK, family=_PF))
        g2.plotly_chart(styled(fig, showlegend=False), use_container_width=True)
        cx = explode(df, "countries", "country")
        cx = cx[cx["country"] != "Global"].groupby("country").size().nlargest(8).sort_values().reset_index(name="items")
        fig = px.bar(cx, x="items", y="country", orientation="h", title="Hottest markets", text="items",
                     color="items", color_continuous_scale=["#C7D2FE", INDIGO, "#1A1F71"])
        fig.update_traces(textposition="outside", cliponaxis=False, marker_line_width=0)
        g3.plotly_chart(styled(fig, coloraxis_showscale=False), use_container_width=True)

        st.markdown('<div class="section-title">Today\'s brief</div>', unsafe_allow_html=True)
        cols = st.columns(4)
        for col, sec in zip(cols, CORE_SECTORS):
            top = df[df["sectors"].apply(lambda v, s=sec: s in v)].head(5)
            links = "".join(f'<a href="{html.escape(r.link)}" target="_blank">{html.escape(r.title)}'
                            f'<br><span>{html.escape(str(r.publisher))} · {ago(r.published)}</span></a>'
                            for r in top.itertuples()) or '<span>No items in window</span>'
            col.markdown(f'<div class="brief"><h4 style="color:{SECTOR_COLORS[sec]}">{sector_icon(sec)}{sec}</h4>{links}</div>',
                         unsafe_allow_html=True)
        st.write("")
    st.markdown('<div class="section-title">All signals</div>', unsafe_allow_html=True)
    export(df, "feed")
    feed(df, "feed")

with t_rfp:
    st.markdown('<div class="section-title">RFP, tender & auction tracker</div>', unsafe_allow_html=True)
    st.caption("Tenders, RfS, RFPs, EOIs, auction rounds and bid results for Solar, BESS, Wind and Data Center power — "
               "from SECI, NTPC, state DISCOMs, US utilities and global auction programs.")
    if rfp.empty:
        st.info("No tenders match these filters.")
    else:
        m = st.columns(4)
        for col, sec in zip(m, CORE_SECTORS):
            sub = rfp[rfp["sectors"].apply(lambda v, s=sec: s in v)]
            kpi(col, f"{sec} tenders", len(sub), f"{sub['capacity_mw'].sum() / 1000:,.1f} GW · "
                f"{sub['capacity_mwh'].sum() / 1000:,.1f} GWh", SECTOR_COLORS[sec])
        st.write("")
        p1, p2 = st.columns([1.8, 1])
        pipe = rfp[(rfp["capacity_mw"] > 0) | (rfp["capacity_mwh"] > 0)].copy()
        if not pipe.empty:
            pipe["size_mw"] = pipe[["capacity_mw", "capacity_mwh"]].max(axis=1)
            pipe["sector"] = pipe["sectors"].str[0]
            pipe["where"] = pipe["countries"].apply(", ".join)
            fig = px.scatter(pipe, x="published", y="size_mw", size="size_mw", color="sector", size_max=46,
                             color_discrete_map=SECTOR_COLORS, log_y=True, title="Tender pipeline · size vs. date",
                             hover_name="title", hover_data={"where": True, "capacity": True, "size_mw": False,
                                                             "published": "|%d %b %Y", "sector": False})
            fig.update_traces(marker=dict(opacity=.8, line=dict(width=1, color="#fff")))
            p1.plotly_chart(styled(fig, 380, yaxis_title="MW / MWh (log)"), use_container_width=True)
            byc = explode(pipe, "countries", "country").merge(pipe[["id", "size_mw"]], on="id")
            byc = byc.groupby("country")["size_mw"].sum().div(1000).nlargest(10).sort_values().reset_index()
            fig = px.bar(byc, x="size_mw", y="country", orientation="h", title="Tendered GW by country",
                         text=byc["size_mw"].map(lambda v: f"{v:,.1f}"), color_discrete_sequence=["#F59E0B"])
            fig.update_traces(textposition="outside", cliponaxis=False)
            p2.plotly_chart(styled(fig, 380), use_container_width=True)
        view = st.radio("View", ["Table", "Cards"], horizontal=True, label_visibility="collapsed")
        if view == "Table":
            tbl = rfp.assign(
                Sector=rfp["sectors"].apply(", ".join), Country=rfp["countries"].apply(", ".join),
                MW=rfp["capacity_mw"].where(rfp["capacity_mw"] > 0), MWh=rfp["capacity_mwh"].where(rfp["capacity_mwh"] > 0),
            )[["published", "title", "Sector", "Country", "MW", "MWh", "deadline", "publisher", "link"]]
            st.dataframe(
                tbl, hide_index=True, use_container_width=True, height=620,
                column_config={
                    "published": st.column_config.DatetimeColumn("Published", format="DD MMM YYYY HH:mm"),
                    "title": st.column_config.TextColumn("Tender / RFP", width="large"),
                    "MW": st.column_config.NumberColumn("MW", format="%.0f"),
                    "MWh": st.column_config.NumberColumn("MWh", format="%.0f"),
                    "deadline": st.column_config.DatetimeColumn("Bid due", format="DD MMM YYYY"),
                    "publisher": "Source",
                    "link": st.column_config.LinkColumn("Open", display_text="↗"),
                })
        else:
            feed(rfp, "rfp")
        export(rfp, "rfps")

with t_reg:
    st.markdown('<div class="section-title">Market regulation & policy</div>', unsafe_allow_html=True)
    st.caption("FERC, CERC, MNRE, state PUCs, Ofgem, EU and national policy: interconnection, large-load tariffs, "
               "ALMM, tax credits, duties, auction design and market rules.")
    export(reg, "regulation")
    feed(reg, "reg")

with t_deal:
    deals = df[df["type"].isin(["Deals & Finance", "Projects"])] if not df.empty else df
    st.markdown('<div class="section-title">Deals, PPAs, financing & project milestones</div>', unsafe_allow_html=True)
    export(deals, "deals")
    feed(deals, "deals")

with t_ana:
    if df.empty:
        st.info("No data in the current filter window.")
    else:
        layout = {}
        sec_x = explode(df, "sectors", "sector")
        sec_x["day"] = sec_x["published"].dt.tz_convert(None).dt.floor("D")
        daily = sec_x.groupby(["day", "sector"]).size().reset_index(name="items")
        fig = px.bar(daily, x="day", y="items", color="sector", color_discrete_map=SECTOR_COLORS,
                     title="Signal volume by sector")
        styled(fig, bargap=0.15, xaxis_title=None, yaxis_title=None)
        st.plotly_chart(fig, use_container_width=True)

        a, b = st.columns(2)
        ctry = explode(df, "countries", "country")
        ctry = ctry[ctry["country"] != "Global"].groupby("country").size().reset_index(name="items")
        if not ctry.empty:
            fig = px.choropleth(ctry, locations="country", locationmode="country names", color="items",
                                color_continuous_scale=["#EEF2FF", "#A5B4FC", INDIGO, "#1A1F71"],
                                title="Where the activity is")
            styled(fig, geo=dict(showframe=False, showcoastlines=False, projection_type="natural earth"))
            a.plotly_chart(fig, use_container_width=True)
            top = ctry.sort_values("items", ascending=True).tail(15)
            fig = px.bar(top, x="items", y="country", orientation="h", title="Top countries",
                         color_discrete_sequence=[INDIGO])
            styled(fig, xaxis_title=None, yaxis_title=None)
            b.plotly_chart(fig, use_container_width=True)

        c, d = st.columns(2)
        tmix = df.groupby("type").size().reset_index(name="items")
        fig = px.pie(tmix, names="type", values="items", hole=0.6, color="type", color_discrete_map=TYPE_COLORS,
                     title="Content mix")
        styled(fig)
        c.plotly_chart(fig, use_container_width=True)
        if not rfp.empty:
            rx = explode(rfp, "sectors", "sector").merge(rfp[["id", "capacity_mw", "capacity_mwh"]], on="id")
            cap = rx.groupby("sector")[["capacity_mw", "capacity_mwh"]].sum().reset_index()
            cap = cap.melt("sector", var_name="unit", value_name="value")
            cap["unit"] = cap["unit"].map({"capacity_mw": "MW", "capacity_mwh": "MWh"})
            fig = px.bar(cap, x="sector", y="value", color="unit", barmode="group", title="Tendered capacity by sector",
                         color_discrete_sequence=["#F59E0B", INDIGO])
            styled(fig, xaxis_title=None, yaxis_title=None)
            d.plotly_chart(fig, use_container_width=True)

        e, f_ = st.columns(2)
        tm = explode(df, "countries", "country").merge(explode(df, "sectors", "sector")[["id", "sector"]], on="id")
        tm["region"] = tm["country"].map(lambda c: REGION_OF.get(c, "Global"))
        tm = tm.groupby(["region", "country", "sector"]).size().reset_index(name="items")
        fig = px.treemap(tm, path=[px.Constant("World"), "region", "country", "sector"], values="items",
                         color="sector", color_discrete_map={**SECTOR_COLORS, "(?)": "#E0E7FF"},
                         title="Activity map · region → country → sector")
        fig.update_traces(root_color="#F6F9FC", marker=dict(cornerradius=4))
        e.plotly_chart(styled(fig, 460, margin=dict(l=6, r=6, t=54, b=6)), use_container_width=True)
        hm = tm.pivot_table(index="sector", columns="region", values="items", aggfunc="sum", fill_value=0)
        fig = px.imshow(hm, text_auto=True, aspect="auto", title="Heat map · sector × region",
                        color_continuous_scale=["#F8FAFC", "#C7D2FE", INDIGO, "#1A1F71"])
        f_.plotly_chart(styled(fig, 460, coloraxis_showscale=False), use_container_width=True)

        src = df.groupby("publisher").size().reset_index(name="items").sort_values("items").tail(20)
        fig = px.bar(src, x="items", y="publisher", orientation="h", title="Top publishers in view",
                     color_discrete_sequence=["#06B6D4"])
        styled(fig, xaxis_title=None, yaxis_title=None, height=520)
        st.plotly_chart(fig, use_container_width=True)

with t_src:
    st.markdown('<div class="section-title">Source health</div>', unsafe_allow_html=True)
    health = pd.DataFrame(statuses).sort_values(["ok", "source"], ascending=[True, True])
    health["status"] = health["ok"].map({True: "🟢 Online", False: "🔴 Unreachable"})
    st.dataframe(health[["status", "source", "kind", "items", "via", "seconds", "error"]], hide_index=True,
                 use_container_width=True,
                 column_config={"via": "Fetched via", "seconds": st.column_config.NumberColumn("Latency (s)")})
    st.caption(f"Archive holds {len(df_all):,} de-duplicated items. "
               f"Last fetch {datetime.fromtimestamp(loaded_at, tz=timezone.utc):%d %b %Y %H:%M} UTC.")
    st.markdown("**Portals without an open feed** (covered through public announcements):")
    for k_, v_ in UNSUPPORTED_DIRECT.items():
        st.markdown(f"- **{k_}** — {v_}")
