"""ADC: Arms, Democracy and Conflict, built with Streamlit.

Run from the repo root:  streamlit run app/native_app.py

Pages live in app/native_pages/. Data comes from data/clean/ through app/native_data.py and
app/native_results.py (regression results of notebook 08, or placeholders until they exist).
Two small custom components in app/native_components/ draw what Streamlit cannot: the chord ring with
its country card, and the regimes map with striped conflict countries.
The earlier HTML version of the website is kept in trash/app/ (adc_app.py and site/).
"""

import importlib
import os
import sys
import time
from pathlib import Path

import altair as alt
import streamlit as st

import native_data as nd

# Streamlit forgets a widget's value when its page is not shown, so the World map and Countries & compare came back
# with their default settings after a visit to another page. Saving the value again on every run keeps it.
for _key in ("wm_mode", "wm_speed", "wm_topn", "wm_highlight", "wm_card_iso", "wm_stripes", "countries", "cc_speed",
             "cc_same_scale", "cc_full_scale", "cc_follow", "cc_all_conf", "cc_sup_country", "cc_all_sup"):
    if _key in st.session_state:
        st.session_state[_key] = st.session_state[_key]

# Altair stops at 5,000 rows per chart by default; comparing many countries (all 182: 76 years each) goes past that
alt.data_transformers.disable_max_rows()

# Streamlit Cloud runs a new commit without restarting the server: the pages are read again, but helper modules
# imported before stay as they were, so a page could call a function its helper did not have yet (AttributeError
# after a push). Each run, a helper whose file is newer than when it was loaded is loaded again.
for _name in ("native_data", "native_results", "native_yearbar", "native_components.chord.data"):
    _mod = sys.modules.get(_name)
    if _mod is None or not getattr(_mod, "__file__", None):
        continue
    if os.path.getmtime(_mod.__file__) > getattr(_mod, "_adc_loaded_at", 0):
        # a module seen for the first time may have been loaded by an older commit, so it is loaded again too
        _mod = importlib.reload(_mod)
        _mod._adc_loaded_at = time.time()

ASSETS = Path(__file__).parent / "native_assets"
COMPARE = "native_pages/compare.py"

st.set_page_config(page_title="ADC: Arms, Democracy and Conflict", page_icon=":material/public:", layout="wide")
# the mark of the HTML top bar ("ADC" on the accent, then the name); the small one shows when the sidebar is closed
st.logo(str(ASSETS / "logo.svg"), size="large", icon_image=str(ASSETS / "logo_icon.svg"))


@st.cache_data
def country_names():
    p = nd.load_panel().drop_duplicates("iso3")
    return dict(sorted(zip(p["iso3"], p["country_name"]), key=lambda kv: kv[1]))


def country_searched():
    """The HTML top bar's "Search a country": open that country's timeline in Countries & compare."""
    iso = st.session_state.pop("g_search", None)
    if iso:
        st.session_state["cmp_countries"] = [iso]  # one-shot hand-over, read by the compare page
        st.session_state["playing"] = False
        st.session_state["_g_go"] = True


pages = st.navigation([
    st.Page("native_pages/start.py", title="Start", icon=":material/home:", default=True),
    st.Page("native_pages/world_map.py", title="World map", icon=":material/public:"),
    st.Page("native_pages/compare.py", title="Countries & compare", icon=":material/compare_arrows:"),
    st.Page("native_pages/findings.py", title="Findings", icon=":material/insights:"),
    st.Page("native_pages/about.py", title="About the data", icon=":material/info:"),
], position="sidebar", expanded=True)

# a page change through the menu stops Play (as the pages' own buttons already do): otherwise the next page arrived
# already playing, one year further on
if st.session_state.get("_page") != pages.url_path:
    if "_page" in st.session_state:
        st.session_state["playing"] = False
    st.session_state["_page"] = pages.url_path

if st.session_state.pop("_g_go", False):
    st.switch_page(COMPARE)
# the search box of the HTML top bar, under the page menu (Countries & compare and the World map have their own)
if pages.url_path not in ("compare", "world_map"):
    names = country_names()
    with st.sidebar:
        st.selectbox("Search a country", list(names), format_func=names.get, index=None, key="g_search",
                     on_change=country_searched, placeholder="Search a country", label_visibility="collapsed",
                     help="Opens the country's timeline in Countries & compare")
pages.run()

# The data sources under every page's own sidebar controls (the page menu sits at the top of the sidebar).
with st.sidebar:
    st.divider()
    st.caption("**Data:** V-Dem v16 (regimes and democracy index), UCDP/PRIO 26.1 (armed conflict), "
               "SIPRI Arms Transfers (TIV), 1950–2025.")
