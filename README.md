# ⚡ GridPulse — Energy Market Intelligence

Live news, **RFP / tender tracking** and **market-regulation monitoring** for **Solar, BESS, Wind and Data Centers (large loads)**, built in Streamlit.

## What it does

| | |
|---|---|
| **Live ingestion** | 26 feeds polled concurrently, re-fetched every 10 minutes in the app and every 30 minutes by a GitHub Action that builds a permanent, de-duplicated history (365 days). |
| **Sources** | pv magazine (Global, USA, India), Utility Dive, Energy-Storage.news, ESS News, Renewables Now, Canary Media, Recharge, Windpower Monthly, DCD, Data Center Knowledge, Mercom India, Saur Energy, EQ Mag Pro, plus tender trackers for SECI, NTPC/NHPC/SJVN, state DISCOMs, US utility RFPs and global solar / wind / storage / data-center auctions, plus regulation trackers for FERC, CERC/MNRE, Ofgem/EU. |
| **Auto-tagging** | Sector (Solar, BESS, Wind, Data Center, Grid, Hydrogen), content type (RFP/Tender, Policy & Regulation, Deals & Finance, Projects, News), **60+ countries** (incl. all US states, Indian states, ISOs/RTOs and agencies), region, **project size in MW / MWh**, and **bid deadline** where stated. |
| **Filters** | Time window or custom dates, sector, type, region → country (with live counts), source, free-text search, minimum MW/MWh, and a **watchlist** of companies that get highlighted. |
| **Views** | Live Feed with a per-sector daily brief · RFP & Tender tracker (table or cards, with GW/GWh totals) · Regulation · Deals & PPAs · Analytics (volume by sector, world map, top countries, content mix, tendered capacity) · Source health. |
| **Export** | One-click CSV of any filtered view. |
| **Access control** | Single password or one login per customer via Streamlit secrets. |

## Run locally

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Deploy (Streamlit Community Cloud — free)

1. Create a GitHub repo and push this folder:
   ```bash
   git init && git add . && git commit -m "GridPulse v1"
   git branch -M main
   git remote add origin https://github.com/<you>/gridpulse.git
   git push -u origin main
   ```
2. In the repo: **Settings → Actions → General → Workflow permissions → Read and write**. Then **Actions → Collect market signals → Run workflow** once to seed `data/archive.csv.gz`. It then runs every 30 minutes.
3. Go to **share.streamlit.io → Create app**, pick the repo, branch `main`, main file `streamlit_app.py`, and deploy.
4. (Paid access) **App settings → Secrets**: paste the contents of `.streamlit/secrets.toml.example` with real logins. For a paid product, set the app to private in Streamlit Cloud or host it on your own server (Docker / Render / Azure / AWS) behind your own auth.

## Add or change a source

Edit `core/sources.py` — each entry has direct feed URLs plus a fallback news query used if the feed is down. Nothing else needs to change. Tagging rules (sectors, types, countries) live in `core/classify.py`.

## Project layout

```
streamlit_app.py          UI
ui/style.py               design system (CSS, colours)
core/sources.py           source registry
core/fetch.py             concurrent fetcher + RSS/Atom parser
core/classify.py          sector / type / country / capacity tagging
core/store.py             de-duplication, deadlines, archive
scripts/collect.py        scheduled collector (GitHub Action)
.github/workflows/        collector + tests
tests/                    unit tests
```

## Notes on coverage

SECI, NTPC e-tender, TendersOnTime, TendersInfo and Industrial Info Resources don't publish open feeds (the last three are paid). Their tenders are captured through public announcements and trade-press coverage. If you license a data API from any of them, add it as a source in `core/sources.py` to get full tender documents and deadlines.
