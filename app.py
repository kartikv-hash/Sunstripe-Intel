"""GridPulse - live Solar / BESS / Wind / Data Center news, RFP and market-regulation intelligence."""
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

from core.classify import CORE_SECTORS
from core.fetch import fetch_all
from core.sources import SOURCES, UNSUPPORTED_DIRECT
from core.store import load_archive, merge, to_frame
from ui.style import CSS, INDIGO, INK, SECTOR_COLORS, TYPE_COLORS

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


# ------------------------------------------------------------------ tabs
t_feed, t_rfp, t_reg, t_deal, t_ana, t_src = st.tabs(
    ["📰  Live Feed", "📑  RFPs & Tenders", "⚖️  Regulation", "💰  Deals & PPAs", "📊  Analytics", "🛰  Sources"])

with t_feed:
    if not df.empty:
        st.markdown('<div class="section-title">Today\'s brief</div>', unsafe_allow_html=True)
        cols = st.columns(4)
        for col, sec in zip(cols, CORE_SECTORS):
            top = df[df["sectors"].apply(lambda v, s=sec: s in v)].head(5)
            links = "".join(f'<a href="{html.escape(r.link)}" target="_blank">{html.escape(r.title)}'
                            f'<br><span>{html.escape(str(r.publisher))} · {ago(r.published)}</span></a>'
                            for r in top.itertuples()) or '<span>No items in window</span>'
            col.markdown(f'<div class="brief"><h4 style="color:{SECTOR_COLORS[sec]}">● {sec}</h4>{links}</div>',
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
                    "MW": st.column_config.NumberColumn("MW", format="%,.0f"),
                    "MWh": st.column_config.NumberColumn("MWh", format="%,.0f"),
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
        layout = dict(font=dict(family="Inter", color=INK), plot_bgcolor="#fff", paper_bgcolor="#fff",
                      margin=dict(l=10, r=10, t=40, b=10), legend=dict(orientation="h", y=-0.15))
        sec_x = explode(df, "sectors", "sector")
        sec_x["day"] = sec_x["published"].dt.tz_convert(None).dt.floor("D")
        daily = sec_x.groupby(["day", "sector"]).size().reset_index(name="items")
        fig = px.bar(daily, x="day", y="items", color="sector", color_discrete_map=SECTOR_COLORS,
                     title="Signal volume by sector")
        fig.update_layout(**layout, bargap=0.15, xaxis_title=None, yaxis_title=None)
        st.plotly_chart(fig, use_container_width=True)

        a, b = st.columns(2)
        ctry = explode(df, "countries", "country")
        ctry = ctry[ctry["country"] != "Global"].groupby("country").size().reset_index(name="items")
        if not ctry.empty:
            fig = px.choropleth(ctry, locations="country", locationmode="country names", color="items",
                                color_continuous_scale=["#EEF2FF", "#A5B4FC", INDIGO, "#1A1F71"],
                                title="Where the activity is")
            fig.update_layout(**layout, geo=dict(showframe=False, showcoastlines=False, projection_type="natural earth"))
            a.plotly_chart(fig, use_container_width=True)
            top = ctry.sort_values("items", ascending=True).tail(15)
            fig = px.bar(top, x="items", y="country", orientation="h", title="Top countries",
                         color_discrete_sequence=[INDIGO])
            fig.update_layout(**layout, xaxis_title=None, yaxis_title=None)
            b.plotly_chart(fig, use_container_width=True)

        c, d = st.columns(2)
        tmix = df.groupby("type").size().reset_index(name="items")
        fig = px.pie(tmix, names="type", values="items", hole=0.6, color="type", color_discrete_map=TYPE_COLORS,
                     title="Content mix")
        fig.update_layout(**layout)
        c.plotly_chart(fig, use_container_width=True)
        if not rfp.empty:
            rx = explode(rfp, "sectors", "sector").merge(rfp[["id", "capacity_mw", "capacity_mwh"]], on="id")
            cap = rx.groupby("sector")[["capacity_mw", "capacity_mwh"]].sum().reset_index()
            cap = cap.melt("sector", var_name="unit", value_name="value")
            cap["unit"] = cap["unit"].map({"capacity_mw": "MW", "capacity_mwh": "MWh"})
            fig = px.bar(cap, x="sector", y="value", color="unit", barmode="group", title="Tendered capacity by sector",
                         color_discrete_sequence=["#F59E0B", INDIGO])
            fig.update_layout(**layout, xaxis_title=None, yaxis_title=None)
            d.plotly_chart(fig, use_container_width=True)

        src = df.groupby("publisher").size().reset_index(name="items").sort_values("items").tail(20)
        fig = px.bar(src, x="items", y="publisher", orientation="h", title="Top publishers in view",
                     color_discrete_sequence=["#06B6D4"])
        fig.update_layout(**layout, xaxis_title=None, yaxis_title=None, height=520)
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
