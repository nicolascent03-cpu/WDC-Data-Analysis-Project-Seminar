# Trash

Files that are no longer used, kept here so the history is still easy to find. Nothing in the app or the notebooks
reads from this folder. The folders inside repeat where each file used to be.

**Why they were moved (3 Dec 2026):** the website now reads only our own tables in `data/clean/` (notebooks 00 to
09). These files belong to the earlier HTML version of the website, whose numbers came from `data.json` rather than
from our pipeline.

| File | What it was |
|---|---|
| `app/adc_app.py` | Streamlit wrapper that showed the HTML website |
| `app/site_page.py` | Put together the HTML page with its data, map and regression results |
| `app/site/adc.html` | The HTML website (the template the native app was rebuilt from) |
| `app/site/data.json` | The HTML website's country data |
| `app/site/flows.js` | Arms-flows drawing (river and chord ring) for the HTML website |
| `data/clean/adc_data.json` | Website data exported by `tools/export_adc_data.py` |
| `tools/build_adc_site.py` | Refreshed `data.json` and `mapdata.json` from an HTML export |
| `tools/check_adc_app.py` | Smoke test for the HTML website |
| `tools/export_adc_data.py` | First try at building `data.json` from our own results |
| `docs/adc_app.md` | How the HTML website worked |

Still in use and therefore **not** here: `app/site/mapdata.json` (the country border shapes of the map) and the
cached map files in `app/static/`.
