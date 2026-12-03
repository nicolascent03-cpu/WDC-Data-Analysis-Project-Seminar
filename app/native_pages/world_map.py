"""World map: regimes, arms flows and arms build-up from 1950 to 2025, with Play through the years.

Same content as the World map page of trash/app/site/adc.html. The three modes draw one and the same keyed Altair map (our Equal
Earth shapes in the pixel space of app/site/mapdata.json, same size, colours and legend box); a mode only changes what
is drawn on it (striped conflicts, delivery lines, bubbles). The year changes only named datasets, so Vega redraws the
map in place and Play does not flicker. The chord ring of Arms flows is the custom component of
app/native_components/chord. Play advances the year for the whole map card (map, side panel, river and numbers
together) by re-running one fragment; its year bar (Play, speed, year line, period) is pinned to the bottom of the
screen with st.bottom. The main finding and the data sources below are outside the fragment.
"""

import json
import os
import re
import time

import altair as alt
import numpy as np
import pandas as pd
import streamlit as st
from streamlit import dataframe_util

import native_data as nd
from native_yearbar import year_line
from native_components.chord import chord_ring
from native_components.chord import data as chord_data

Y0, Y1 = 1950, 2025
BG = "rgba(0,0,0,0)"
INK, INK2, MUTED, LINE, NODATA = "#f0efec", "#c3c2b7", "#959086", "#2c2c2a", "#2a2a28"
FONT = "IBM Plex Sans"
MODES = ["Regimes", "Arms flows", "Arms build-up"]
TITLES = {"Regimes": "Regimes and conflicts", "Arms flows": "Arms deliveries", "Arms build-up": "Arms build-up"}
PERIOD_SPACE = 255  # px left empty in the year bar where the period buttons (1950–2025, Cold War, Since 1992) were
SPEEDS = {"0.5×": 0.5, "1×": 1.0, "2×": 2.0}
PACE = {"Regimes": 0.6, "Arms flows": 1.5, "Arms build-up": 1.0}  # seconds per year at 1×, calmer for the busier maps
# no Play step faster than this, and never faster than the server can draw one: a step that starts before the last one
# is done cuts it off, so on the slower online server the charts at the bottom of the map card were not drawn and
# skipped years
MIN_STEP = 0.45


def play_interval():
    """Seconds per year while playing: the pace of the mode and speed, but at least MIN_STEP and at least 1.3 times
    what a step has been taking on this server (measured in map_card), at most 2 s."""
    return max(MIN_STEP, PACE[mode] / SPEEDS[speed], min(2.0, 1.3 * ss.get("_wm_step_s", 0)))
MAP_H = 300           # nominal map height (bubble sizes, side panel); the drawn map follows its width (MAP_HEIGHT)
SIDE_H = MAP_H + 40   # side panel: as tall as the map plus its badge line
MAP_MAX_H = 560       # the map never gets taller than this on very wide screens
COMPARE = "native_pages/compare.py"
TIV_NOTE = ("All arms figures are SIPRI trend-indicator values (TIV) in millions: they measure military capability "
            "transferred, not money. "
            "Historical states are drawn at today's borders (Soviet Union at Russia).")
NOTES = {
    "Regimes": "Dots: small states.",
    "Arms flows": "Line width: million TIV delivered." + (" Country tint: main supplier, last 5 years."
                                                          if nd.main_supplier_table() is not None else ""),
    "Arms build-up": "Colour: regime. A thin line points home where a bubble had to move.",
}

panel = nd.load_panel()
flows = nd.load_flows()
NAMES = panel.drop_duplicates("iso3").set_index("iso3")["country_name"].to_dict()
REG_LABELS = [r.capitalize() for r in nd.REGIMES]
REG_COLS = [nd.REGIME_COLOURS[r] for r in nd.REGIMES]
SUP_ORDER = list(nd.SUPPLIER_COLOURS) + ["Other"]
# notebook 09 tables still missing leave their features out: task 3 (exports, the year's totals), task 7 (main supplier)
EXPORTS, FLOWS_YEAR = nd.exports_year(), nd.flows_year()
HAS_TINT = nd.main_supplier_table() is not None
fmt = "{:,.0f}".format


def pct(v, t):
    return f"{v / t:.0%}" if t else "0%"


# ------------------------------------------------------------------ state
ss = st.session_state
ss.setdefault("year", 2000)
ss.setdefault("playing", False)


def period():
    return Y0, Y1  # always the whole range (the period buttons are gone)


def clamp_year():
    p0, p1 = period()
    ss["year"] = min(max(ss["year"], p0), p1)


def toggle_play():
    p0, p1 = period()
    ss["playing"] = not ss["playing"]
    if ss["playing"] and not p0 <= ss["year"] < p1:
        ss["year"] = p0
    ss["_wm_full"] = True  # the fragment's timer is set on a full run


def toggle_big():
    ss["wm_big"] = not ss.get("wm_big")
    ss["_wm_full"] = True  # the page around the map card changes too


def full_rerun():
    """Mode and speed change the sidebar or the Play timer, which live outside the map-card fragment."""
    ss["_wm_full"] = True


def set_year(y):
    """A click on a river or the year line: jump to that year (and stop playing); the sidebar is redrawn by a full rerun."""
    p0, p1 = period()
    ss["year"] = min(max(int(y), p0), p1)
    ss["playing"] = False
    ss["_wm_full"] = True


def pick_country(iso):
    """Show `iso` in the country card (the sidebar "Country details" box), from a click inside the map card."""
    if iso in NAMES:
        ss["wm_card_iso"] = iso
        ss["_wm_full"] = True


def close_card():
    ss["wm_card_iso"] = None
    ss["_wm_full"] = True


def open_in_compare(iso):
    ss["cmp_countries"] = [iso]  # one-shot hand-over, read by the compare page
    ss["playing"] = False
    ss["_wm_go"] = COMPARE


ss.setdefault("wm_mode", "Regimes")
ss.setdefault("wm_speed", "1×")
if not ss["playing"]:
    clamp_year()
mode = ss["wm_mode"] if ss.get("wm_mode") in MODES else "Regimes"
# full size: the map fills the window (zoom on), side panels and the sections below are left out, and the year bar
# stays at the bottom. Streamlit's own fullscreen view covers the year bar, so this is the way to play a big map.
BIG = bool(ss.get("wm_big"))
speed = ss["wm_speed"] if ss.get("wm_speed") in SPEEDS else "1×"

ALL_SUP = "All suppliers"


@st.cache_data
def all_suppliers():
    """Every state that delivered major arms in 1950 to 2025, by name (the main suppliers first, then A to Z)."""
    names = sorted(set(flows.loc[flows["tiv"] > 0, "supplier"]) - set(SUP_ORDER), key=str.casefold)
    return [s for s in SUP_ORDER[:-1]] + [s for s in names if not nd.is_non_state(s)]


# ------------------------------------------------------------------ sidebar: options of the mode, then the country card
with st.sidebar:
    if mode != "Arms build-up":  # build-up has no options of its own
        st.markdown("**Map options**")
    show_conflict, top_n, share, tint, highlight = True, 25, False, True, None
    if mode == "Regimes":
        show_conflict = st.toggle("Stripe countries with armed conflict", value=True, key="wm_stripes")
    elif mode == "Arms flows":
        # how many of the year's deliveries the map draws: the largest 25 or 60, or all of them (top_n None)
        drawn = st.segmented_control("Deliveries drawn on the map", [25, 60, "All"], default=25, key="wm_topn",
                                     required=True, format_func=lambda k: k if k == "All" else f"Top {k}", width="stretch")
        top_n = None if drawn == "All" else (drawn or 25)
        if EXPORTS is not None:  # the suppliers' river needs notebook 09, task 3
            share = st.segmented_control("River shows", ["Amount", "Share of world total"], default="Amount",
                                         key="wm_share", required=True, width="stretch") == "Share of world total"
        # every supplier of 1950 to 2025 can be picked (type to search, e.g. Switzerland); "All suppliers" first
        pick = st.selectbox("Highlight a supplier", [ALL_SUP] + all_suppliers(), key="wm_highlight",
                            help="Draws every delivery of that supplier in the year, with the year's largest deliveries "
                                 "dimmed behind them.")
        highlight = None if pick == ALL_SUP else pick
        tint = HAS_TINT and st.toggle("Tint countries by main supplier (last 5 years)", value=True, key="wm_tint")
    if mode != "Arms build-up":
        st.divider()
    card_iso = st.selectbox("Country details", sorted(NAMES, key=NAMES.get), index=None, key="wm_card_iso",
                            format_func=NAMES.get, placeholder="Search a country")
    st.caption("Or click a country on the map.")
    st.caption(TIV_NOTE)


# ------------------------------------------------------------------ chart helpers
NO_REG = "#5b5850"
ACC_BAR = "#8a857c"  # bars of the trend charts (grey, as the arms bars of Countries & compare)
EXPORTER_COLS = [nd.supplier_colour("United States"), nd.supplier_colour("Soviet Union"), nd.OTHER_COLOUR]
SURF = "#1a1a19"  # card surface: the borders between countries
BLD_DOMAIN = REG_LABELS + ["No regime data"]


# Steady charts. Streamlit keeps a chart's Vega view and only swaps its data when nothing but the named datasets
# changed; anything else (a year in a text, a scale domain, Altair's generated data and view names) builds a new view,
# which draws blank for a moment. And a rerun that takes longer than 0.5 s fades the page (Streamlit's stale fade), so
# the specs, which cost 0.1-0.3 s each to build in Altair, are built once (per key) and then only get their data.
@st.cache_resource
def _specs(version):
    """The built specs, one store per version of this file: Streamlit Cloud runs new code without restarting, and
    a store kept from the old code would hand out old specs (a missing selection made the trend charts fail)."""
    return {}


SPEC_VERSION = os.path.getmtime(__file__)


def steady(key, build, data):
    """The Vega-Lite spec of `build()` (a chart on alt.NamedData, no data inside) with the named datasets `data`.
    The spec is built on the first call per `key` and reused, so every year gives the same spec with new data."""
    store = _specs(SPEC_VERSION)
    if key not in store:
        spec = build()
        spec = spec if isinstance(spec, dict) else spec.to_dict()
        if key[0] != "map":
            # the width follows the page, the plot keeps its height: with Streamlit's default "fit", Vega shrinks the
            # plot whenever a mark reaches outside it (the hovered year, a label), so the chart changed size on a click
            spec["autosize"] = {"type": "fit-x", "contains": "padding"}
        store[key] = spec
    spec = dict(store[key])
    spec["datasets"] = {**store[key].get("datasets", {}), **sized(key, data)}
    return spec


def sized(key, data):
    """The datasets of one chart, so that the browser swaps exactly those whose values changed.
    Streamlit's browser side swaps a chart's data only when the data's "hash" changes, and that hash is made of the
    number of rows and columns and the size in bytes, not the values. A new year with the same number of rows and
    digits (the trend charts, the year line) looked unchanged, so those charts stayed on an old year. So a dataset
    whose values changed gets a marker field in its first row whose length steps through 97 lengths, which changes
    its size against anything the browser may still hold; a dataset that did not change keeps its marker, keeps its
    size, and is not redrawn
    (re-sending all data on every step made the charts lag and skip years)."""
    out = {}
    for name, rows in data.items():
        if not (isinstance(rows, list) and rows):
            out[name] = rows
            continue
        flag = f"_wm_size_{key}_{name}"
        digest = hash(repr(rows))
        last = ss.get(flag)
        if last and len(last) == 3 and last[0] == digest:  # unchanged: the same Arrow bytes as last time (no redraw)
            out[name] = last[2]
            continue
        # a counter, not a flip between two lengths: a Play step can be cut off by the next one before its charts
        # reach the browser (on the slower online server), and with two lengths the next send then had the same size
        # as what the browser still held, so it was ignored and the chart stayed behind for several years
        count = last[1] + 1 if last else 0
        # converted to Arrow here, as Streamlit would on every run (it uses bytes as they are)
        out[name] = dataframe_util.convert_anything_to_arrow_bytes(
            pd.DataFrame([{**rows[0], "_size": "x" * (8 * (count % 97))}] + rows[1:]))
        ss[flag] = (digest, count, out[name])
    return out


def alt_finish(chart, height):
    """The look of the Altair charts of this page (as the scatter of Countries & compare): transparent, IBM Plex, no frame."""
    return (chart.properties(height=height).configure_view(stroke=None)
            .configure(background="transparent", font=FONT + ", sans-serif")
            .configure_axis(labelColor=MUTED, titleColor=MUTED, titleFontWeight="normal", labelFontSize=7.7, titleFontSize=7.7,
                            domainColor=LINE, tickColor=LINE, gridColor=LINE)
            .configure_legend(labelColor=INK2, labelFontSize=8.4, titleColor=MUTED))


# ------------------------------------------------------------------ the one world map of the three modes
# All three modes draw the same Altair map: our Equal Earth shapes of app/site/mapdata.json in their own pixel space
# (960 × 423, the map of the HTML version), an identity projection fitted to that frame, the same height, colours,
# borders, hover outline, small-state dots and legend box. A mode only changes what is drawn on top (stripes, arcs,
# bubbles). The geometry is fixed in the spec; everything that changes with the year is in named datasets, so Play
# swaps the data of the same Vega view and never redraws the chart.
def _hex(rgb):
    return "#" + "".join(f"{int(v):02x}" for v in rgb[:3])


def _rgb(h):
    h = h.lstrip("#")
    return [int(h[i:i + 2], 16) for i in (0, 2, 4)]


def mix(h, base=NODATA, k=.32):
    """`k` of colour h mixed into `base`, as color-mix() in the HTML version."""
    a, b = _rgb(h), _rgb(base)
    return _hex([round(a[i] * k + b[i] * (1 - k)) for i in range(3)])


@st.cache_data
def px_map():
    """(width, height, {iso3: [rings as (n, 2) arrays]}, {iso3: [x, y]} of the small states) in the map's pixel space."""
    m = json.loads(nd.MAPDATA.read_text(encoding="utf8"))
    rings = {}
    for iso, d in m["p"].items():
        rs = [np.array(re.findall(r"(-?[\d.]+),(-?[\d.]+)", sub), dtype=float) for sub in d.split("M")[1:]]
        rings[iso] = [r for r in rs if len(r) >= 3]
    return float(m["w"]), float(m["h"]), rings, m.get("pts", {})


W_PX, H_PX, RINGS, PTS = px_map()
FRAME = {"type": "FeatureCollection", "features": [{"type": "Feature", "properties": {}, "geometry": {
    "type": "Polygon", "coordinates": [[[0, 0], [W_PX, 0], [W_PX, H_PX], [0, H_PX], [0, 0]]]}}]}


@st.cache_data
def px_points():
    """One map point per country (centroid of its largest ring, or its small-state dot) and the size of its shape."""
    rows = {}
    for iso, rs in RINGS.items():
        best, x0, y0, x1, y1 = None, np.inf, np.inf, -np.inf, -np.inf
        for r in rs:
            x, y = r[:, 0], r[:, 1]
            x2, y2 = np.roll(x, -1), np.roll(y, -1)
            c = x * y2 - x2 * y
            a = c.sum() / 2
            x0, y0, x1, y1 = min(x0, x.min()), min(y0, y.min()), max(x1, x.max()), max(y1, y.max())
            if a and (best is None or abs(a) > abs(best[0])):
                best = (a, ((x + x2) * c).sum() / (6 * a), ((y + y2) * c).sum() / (6 * a))
        if best:
            rows[iso] = (best[1], best[2], max(x1 - x0, y1 - y0))
    for iso, (x, y) in PTS.items():
        rows.setdefault(iso, (x, y, 0.0))
    for old, new in nd.HISTORICAL.items():
        if new in rows:
            rows[old] = rows[new]
    return pd.DataFrame.from_dict(rows, orient="index", columns=["x", "y", "size"])


PX = px_points()
SHAPED = [i for i in RINGS if RINGS[i]]
# dots: small states without a shape (drawn), and tiny shapes (an invisible, larger click target, as in the HTML map)
DOTS = [i for i in PTS if i not in RINGS] + [i for i in SHAPED if PX.loc[i, "size"] < 14]


@st.cache_data
def shape_features():
    return [{"type": "Feature", "iso3": iso, "properties": {},
             "geometry": {"type": "MultiPolygon", "coordinates": [[np.round(r, 1).tolist() + [np.round(r[0], 1).tolist()]]
                                                                  for r in RINGS[iso]]}} for iso in SHAPED]


def _hatch(rings, s):
    """Diagonal hatch segments (lines x + y = const, `s` px apart, as the rotated <pattern> of the HTML map) inside the
    rings (non-zero fill rule, as SVG)."""
    k = 1 / np.sqrt(2)
    edges = []
    for r in rings:
        u, v = (r[:, 0] + r[:, 1]) * k, (r[:, 0] - r[:, 1]) * k
        edges.append((u, v, np.roll(u, -1), np.roll(v, -1)))
    u_all = np.concatenate([e[0] for e in edges])
    segs = []
    for c in np.arange(np.ceil(u_all.min() / s) * s, u_all.max(), s):
        vs, ws = [], []
        for ua, va, ub, vb in edges:
            m = ((ua <= c) & (ub > c)) | ((ub <= c) & (ua > c))
            t = (c - ua[m]) / (ub[m] - ua[m])
            vs.append(va[m] + t * (vb[m] - va[m]))
            ws.append(np.where(ub[m] > ua[m], 1, -1))
        v, w = np.concatenate(vs), np.concatenate(ws)
        o = np.argsort(v)
        v, wind = v[o], np.cumsum(w[o])
        for j in range(len(v) - 1):
            if wind[j] != 0 and v[j + 1] - v[j] > .3:
                segs.append([[round((c + v[j]) * k, 1), round((c - v[j]) * k, 1)],
                             [round((c + v[j + 1]) * k, 1), round((c - v[j + 1]) * k, 1)]])
    return segs


@st.cache_data
def hatch_features():
    """Stripes of every country: "ISO3:minor" (6 px apart) and "ISO3:war" (3.4 px, denser), as in regime_map.js."""
    out = []
    for iso in SHAPED:
        for cls, s in (("minor", 6.0), ("war", 3.4)):
            segs = _hatch(RINGS[iso], s)
            if segs:
                out.append({"type": "Feature", "key": f"{iso}:{cls}", "properties": {},
                            "geometry": {"type": "MultiLineString", "coordinates": segs}})
    return out



# The fixed geometry (country outlines, conflict stripes) comes from static files, see nd.static_url.


# Zoom inside the map, active in Streamlit's fullscreen view only. Vega-Lite zooms charts with x/y scales, not
# projections, so a hidden layer with x/y scales over the map frame (960 × 423 map pixels) carries an interval selection
# bound to those scales (scroll to zoom, drag to move, double-click to reset), and the map's identity projection follows
# its domains (wm_zoom_x, wm_zoom_y). The events only count when the chart's container is taller than the page ever
# makes the map (fullscreen), so on the page the wheel still scrolls the page and the map always shows the whole world.
# On the page the container is exactly as tall as the map, min(width × 0.44, MAP_MAX_H), so "fullscreen" means 30 px
# taller than that: h > MAP_MAX_H + 30, or h > width × 0.44 + 30. FS_EVENT is the same test for the event filters, which
# take neither signals nor brackets nor commas: peek() is the last item (the height), peek(reverse()) the first (the width).
_r = W_PX / H_PX
FULLSCREEN = (f"(containerSize()[1] > {MAP_MAX_H + 30} || "
              f"containerSize()[1] * {_r:.4f} - {30 * _r:.0f} > containerSize()[0])")
BIG_GAP = 230  # px of the window that are not map in the full-size view
FS_EVENT = (f"peek(containerSize()) > {MAP_MAX_H + 30} || "
            f"peek(containerSize()) * {_r:.4f} - {30 * _r:.0f} > peek(reverse(containerSize()))")


def zoomable(spec):
    # in the app's full-size view zoom is always on and the map is as tall as the window minus the card head, the
    # badge and the year bar (+ 0 * width: so the height is worked out again when the window is resized)
    fs, fs_event = ("true", "true") if BIG else (FULLSCREEN, FS_EVENT)
    x = f"((isValid(wm_zoom_x) && {fs}) ? wm_zoom_x : [0, {W_PX:g}])"
    y = f"((isValid(wm_zoom_y) && {fs}) ? wm_zoom_y : [0, {H_PX:g}])"
    k = f"min(width / ({x}[1] - {x}[0]), height / ({y}[1] - {y}[0]))"
    projection = {"type": "identity", "scale": {"expr": k},
                  "translate": {"expr": f"[(width - ({x}[1] - {x}[0]) * {k}) / 2 - {x}[0] * {k}, "
                                        f"(height - ({y}[1] - {y}[0]) * {k}) / 2 - {y}[0] * {k}]"}}
    spec.pop("projection", None)
    for layer in spec["layer"]:
        layer["projection"] = projection
    frame = {"data": {"values": [{"x": 0, "y": 0}, {"x": W_PX, "y": H_PX}]}, "mark": {"type": "point", "opacity": 0},
             "encoding": {"x": {"field": "x", "type": "quantitative", "axis": None,
                                "scale": {"domain": [0, W_PX], "nice": False, "zero": False}},
                          "y": {"field": "y", "type": "quantitative", "axis": None,
                                "scale": {"domain": [0, H_PX], "nice": False, "zero": False, "reverse": True}}},
             "params": [{"name": "wm_zoom", "bind": "scales",
                         "select": {"type": "interval", "zoom": f"wheel![{fs_event}]",
                                    "translate": f"[pointerdown[{fs_event}], window:pointerup] > window:pointermove!"}}]}
    spec["layer"].insert(0, frame)
    # height: from the width on the page (capped), the whole container in fullscreen
    spec.setdefault("params", []).append(
        {"name": "height", "update": f"max(320, windowSize()[1] - {BIG_GAP}) + 0 * width" if BIG else
         f"{FULLSCREEN} ? containerSize()[1] - 40 : min(width * {H_PX / W_PX:.4f}, {MAP_MAX_H})"})
    return spec


def use_static(spec, name, url):
    """Point every reference to the named dataset `name` in a Vega-Lite spec to the static file `url`."""
    def walk(o):
        if isinstance(o, dict):
            if o == {"name": name}:
                return {"url": url, "format": {"type": "json"}}
            return {k: walk(v) for k, v in o.items()}
        if isinstance(o, list):
            return [walk(v) for v in o]
        return o
    return walk(spec)


# selections of the map: "n" changes with the country card or the pinned card, so a click on the same country after the
# card was closed is a new selection
COUNTRY = alt.selection_point(name="country", fields=["iso3", "n"], on="click", empty=False)
COUNTRY_DOT = alt.selection_point(name="country_dot", fields=["iso3", "n"], on="click", empty=False)
COUNTRY_HATCH = alt.selection_point(name="country_hatch", fields=["iso3", "n"], on="click", empty=False)
ARC = alt.selection_point(name="arc", fields=["iso3", "n"], on="click", empty=False)
BUBBLE = alt.selection_point(name="bubble", fields=["iso3", "n"], on="click", empty=False)
BUBBLE_LABEL = alt.selection_point(name="bubble_label", fields=["iso3", "n"], on="click", empty=False)
HOVER = alt.selection_point(name="hover", fields=["iso3"], on="pointerover", clear="pointerout", empty=False)
# the same hover on the layers above the land, one selection per layer (see world_map)
HOVER_DOT, HOVER_HATCH, HOVER_BUBBLE, HOVER_LABEL = (
    alt.selection_point(name=f"hover_{k}", fields=["iso3"], on="pointerover", clear="pointerout", empty=False)
    for k in ("dot", "hatch", "bubble", "label"))
MAP_SELECTIONS = {"Regimes": ["country", "country_dot", "country_hatch"],
                  "Arms flows": ["arc", "country", "country_dot"],
                  "Arms build-up": ["bubble", "bubble_label", "country", "country_dot"]}


def map_legend(symbol):
    """The legend of every mode: a box in the bottom-left corner of the map (over the South Pacific)."""
    return alt.Legend(title=None, orient="bottom-left", direction="vertical", symbolType=symbol, symbolSize=49,
                      symbolStrokeWidth=3 if symbol == "stroke" else .8,
                      symbolStrokeColor=alt.Undefined if symbol == "stroke" else "#45443f",
                      symbolOpacity=.95, labelColor=INK2, labelFontSize=8.4,
                      labelFont=FONT + ", sans-serif", fillColor="rgba(26,26,25,.85)", strokeColor=LINE, padding=8, cornerRadius=6, offset=4,
                      rowPadding=2)


def map_rows(info, selected, n):
    """Per-year rows of the shapes and of the dots from `info` (index iso3; columns fill, legend, tooltip fields)."""
    info = info.assign(iso3=info.index, n=n, sc=SURF, sw=.5)
    if selected in info.index:
        info.loc[selected, ["sc", "sw"]] = [INK, 1.6]
    land = info.reindex(SHAPED).dropna(subset=["iso3"])
    dots = info.reindex(DOTS).dropna(subset=["iso3"])
    dots = dots.assign(x=PX.loc[dots.index, "x"].values, y=PX.loc[dots.index, "y"].values,
                       vis=[0.0 if i in RINGS else 1.0 for i in dots.index])
    return land.to_dict("records"), dots.to_dict("records")


def world_map(key, info, selected, n, colour, tooltip, legend_symbol="square", over=(), datasets=None, hovers=()):
    """Vega-Lite spec of the map of every mode: land filled by `colour` (on field `fill` or a legend field of `info`), dots of the small states,
    then the layers of the mode in `over` (named datasets in `datasets`). The spec is built once per `key` (the mode),
    see steady(); each year only brings its rows."""
    land_rows, dot_rows = map_rows(info, selected, n)
    data = {"wm_land": land_rows, "wm_dots": dot_rows, **(datasets or {})}
    return steady(("map", key, BIG), lambda: map_spec(colour, tooltip, legend_symbol, over, list(data), hovers), data)


def map_spec(colour, tooltip, legend_symbol, over, names, hovers):
    paint = {"fill" if isinstance(colour, alt.Fill) else "color": colour}
    shapes = alt.LookupData(alt.NamedData("wm_shapes"), key="iso3")
    # no hover condition on the ~180 shapes (it re-encoded all of them on every move): the hovered country's outline is
    # a separate one-shape layer on top, filtered by the hover selection. The hover selection sits on every layer that
    # can be under the pointer (stripes, dots, arcs, bubbles, labels and the outline itself), all carrying iso3: on the
    # land layer alone, moving onto a stripe of the same country counted as leaving it and the outline went off and on.
    # Vega-Lite allows a point selection on one layer only, so each layer has its own (hover_dot, hover_hatch, ...)
    # and the outline shows the country of any of them: moving onto a stripe hands the country from one to the next
    # within the same pointer event.
    land = (alt.Chart(alt.NamedData("wm_land")).transform_lookup(lookup="iso3", from_=shapes, as_="geo")
            .mark_geoshape(cursor="pointer").encode(shape="geo:G", **paint, stroke=alt.Stroke("sc:N", scale=None),
                                                    strokeWidth=alt.StrokeWidth("sw:Q", scale=None), tooltip=tooltip)
            .add_params(COUNTRY, HOVER))
    # written out: combined with `|`, Altair drops `empty: false` from some of the selections, and an empty selection
    # then matches every country (all outlined when nothing is hovered)
    shown = {"or": [{"param": h.name, "empty": False} for h in (HOVER, HOVER_DOT, *hovers)]}
    outline = (alt.Chart(alt.NamedData("wm_land")).transform_filter(shown)
               .transform_lookup(lookup="iso3", from_=shapes, as_="geo")
               .mark_geoshape(filled=False, stroke=INK, strokeWidth=1.2)
               # no fill at all (Vega-Lite's default for an unfilled shape is "transparent", which still catches the
               # pointer over the whole country: the country below then lost the hover and the outline blinked)
               .encode(shape="geo:G", fill=alt.value(None))
               .properties(name="wm_outline"))
    dots = (alt.Chart(alt.NamedData("wm_dots")).mark_circle(cursor="pointer", stroke=SURF, strokeWidth=.6)
            .encode(longitude="x:Q", latitude="y:Q", **paint,
                    opacity=alt.Opacity("vis:Q", scale=None),
                    size=alt.condition("datum.vis > 0", alt.value(34), alt.value(190)), tooltip=tooltip)
            .add_params(COUNTRY_DOT, HOVER_DOT))
    chart = alt.layer(land, dots, *over, outline).properties(datasets={k: [] for k in names})
    chart = chart.project(type="identity", fit=FRAME).resolve_scale(color="shared")
    spec = (chart.properties(height=MAP_H).configure_view(stroke=None)
            .configure(background="transparent", font=FONT + ", sans-serif")
            .configure_legend(labelColor=INK2, labelFontSize=8.4, symbolType=legend_symbol)).to_dict()
    # the fixed geometry joins the spec only now: inside Altair objects it would be deep-copied on every Play step
    spec = use_static(spec, "wm_shapes", nd.static_url("wm_shapes", shape_features))
    # the map's height follows its width (Equal Earth frame 960 × 423, as `height: auto` of the HTML map), capped
    spec.pop("height", None)
    spec = zoomable(spec)
    if "wm_hatch" in spec["datasets"]:
        spec = use_static(spec, "wm_stripes", nd.static_url("wm_stripes", hatch_features))
    return spec


# ---- Regimes: fill by regime type, stripes for armed conflict
CONFLICT = ["No armed conflict", "Minor armed conflict (25–999 deaths)", "War (1,000+ deaths)"]
REG_TIP = [alt.Tooltip("Country:N"), alt.Tooltip("Regime:N"), alt.Tooltip("Democracy index:N"),
           alt.Tooltip("Armed conflict:N"), alt.Tooltip("Arms imports:N")]


@st.cache_data
def regime_info(y):
    g = panel[panel["year"] == y].set_index("iso3")
    rows = {}
    for iso in dict.fromkeys(SHAPED + DOTS):
        name = NAMES.get(iso, iso)
        r = g.loc[iso] if iso in g.index else None
        if r is None or pd.isna(r["regime_type"]):
            rows[iso] = [f"{name} · {y}", "No regime data", f"No V-Dem data for {y}", "", "", 0]
            continue
        c = 0 if pd.isna(r["max_intensity"]) else int(r["max_intensity"])
        idx = "" if pd.isna(r["democracy_index"]) else f"{round(float(r['democracy_index']) + 1e-9, 2):.2f}"
        arms = 0 if pd.isna(r["arms_imports_tiv"]) else float(r["arms_imports_tiv"])
        rows[iso] = [f"{name} · {y}", REG_LABELS[int(r["regime_type"])], idx, CONFLICT[c], f"{fmt(arms)} million TIV", c]
    return pd.DataFrame.from_dict(rows, orient="index",
                                  columns=["Country", "Regime", "Democracy index", "Armed conflict", "Arms imports", "c"])


def regimes_map(y, stripes, selected, n):
    info = regime_info(y)
    colour = alt.Color("Regime:N", scale=alt.Scale(domain=BLD_DOMAIN, range=REG_COLS + [NODATA]), legend=map_legend("square"))
    hatch = info[(info["c"] > 0) & (info["Regime"] != "No regime data")] if stripes else info.iloc[:0]
    hatch = hatch.assign(iso3=hatch.index, n=n, key=[f"{i}:{'war' if c == 2 else 'minor'}" for i, c in zip(hatch.index, hatch["c"])],
                         op=np.where(hatch["c"] == 2, .95, .6), sw=np.where(hatch["c"] == 2, 1.1, .8))
    rows = hatch.to_dict("records") or [{"iso3": "", "key": "", "n": n, "op": 0.0, "sw": 0.0}]  # never an empty dataset
    stripes_layer = (alt.Chart(alt.NamedData("wm_hatch"))
                     .transform_lookup(lookup="key", from_=alt.LookupData(alt.NamedData("wm_stripes"), key="key"), as_="geo")
                     .transform_filter("isValid(datum.geo)")
                     .mark_geoshape(filled=False, stroke=INK, cursor="pointer")
                     .encode(shape="geo:G", opacity=alt.Opacity("op:Q", scale=None), strokeWidth=alt.StrokeWidth("sw:Q", scale=None),
                             tooltip=REG_TIP)
                     .add_params(COUNTRY_HATCH, HOVER_HATCH))
    return world_map("regimes", info, selected, n, colour, REG_TIP, over=[stripes_layer], datasets={"wm_hatch": rows},
                     hovers=(HOVER_HATCH,))


# ---- Arms flows: land tinted by main supplier, curved lines for the largest deliveries
FLOW_TIP = [alt.Tooltip("Country:N"), alt.Tooltip("Imports:N"), alt.Tooltip("Exports:N")]
ARC_TIP = [alt.Tooltip("Delivery:N"), alt.Tooltip("TIV:N", title="Delivered")]
SUP_LABELS = SUP_ORDER[:-1] + ["Other suppliers"]


@st.cache_data
def year_flows(y):
    """Every delivery of the year, largest first; `drawable` = supplier and recipient both have a point on the map."""
    f = flows[(flows["year"] == y) & (flows["tiv"] > 0)].copy()
    f["recipient"] = f["recipient_iso3"].map(NAMES).fillna(f["recipient_iso3"])
    f["drawable"] = (f["supplier_iso3"].isin(PX.index) & f["recipient_iso3"].isin(PX.index)
                     & (f["supplier_iso3"] != f["recipient_iso3"].replace(nd.HISTORICAL)))
    return f.sort_values("tiv", ascending=False).reset_index(drop=True)


@st.cache_data
def flow_info(y, tint):
    """Per country of the map: fill (main supplier of the last 5 years) and imports/exports with the top 3 partners."""
    f = year_flows(y)
    f = f.assign(rec=f["recipient_iso3"].replace(nd.HISTORICAL))
    named = f[~f["supplier"].map(nd.is_non_state)]
    main = nd.main_suppliers(y) if tint else {}

    def top3(s):
        t = s.nlargest(3)
        return ", ".join(f"{k} {fmt(v)}" for k, v in t.items()) + (f", other {fmt(s.sum() - t.sum())}" if len(s) > 3 else "")

    # one group-by for the year, then a look-up per country (filtering the year's table per country took 0.3 s)
    imports = {k: g.droplevel(0) for k, g in f.groupby(["rec", "supplier"])["tiv"].sum().groupby(level=0)}
    exports = {k: g.droplevel(0) for k, g in named.groupby(["supplier_iso3", "recipient"])["tiv"].sum().groupby(level=0)}
    none = pd.Series(dtype=float)
    rows = {}
    for iso in dict.fromkeys(SHAPED + DOTS):
        imp, exp = imports.get(iso, none), exports.get(iso, none)
        fill = mix(nd.supplier_colour(main[iso])) if iso in main else (NODATA if iso in RINGS else "#78746c")
        rows[iso] = [f"{NAMES.get(iso, iso)} · {y}", fill,
                     f"{fmt(imp.sum())} million TIV" + (f" ({top3(imp)})" if imp.sum() else ""),
                     f"{fmt(exp.sum())} million TIV" + (f" ({top3(exp)})" if exp.sum() else "")]
    return pd.DataFrame.from_dict(rows, orient="index", columns=["Country", "fill", "Imports", "Exports"])


def arc_rows(y, top_n, highlight, n):
    """The deliveries as curved lines (21 points each, bending north), one row per point: the `top_n` largest (all
    of them when top_n is None), or with a supplier highlighted every delivery of that supplier (lit, drawn last) and
    the `top_n` largest dimmed. head(None) keeps every row."""
    f = year_flows(y)
    f = f[f["drawable"]]
    if highlight:
        f = pd.concat([f[f["supplier"] != highlight].head(top_n), f[f["supplier"] == highlight]])
    else:
        f = f.head(top_n)
    vmax = flows["tiv"].max()
    # all curves at once: quadratic Bézier from supplier a to recipient b, control point bent north of the midpoint
    a = PX.loc[f["supplier_iso3"], ["x", "y"]].to_numpy(float)
    b = PX.loc[f["recipient_iso3"], ["x", "y"]].to_numpy(float)
    d = b - a
    nrm = np.stack([-d[:, 1], d[:, 0]], axis=1) * .16
    ctl = (a + b) / 2 + np.where(nrm[:, 1:2] < 0, nrm, -nrm)
    t = np.linspace(0, 1, 21)[None, :, None]
    pts = np.round((1 - t) ** 2 * a[:, None] + 2 * (1 - t) * t * ctl[:, None] + t ** 2 * b[:, None], 1)
    rows = []
    for k, r in enumerate(f.itertuples()):
        lit = not highlight or r.supplier == highlight
        common = {"arc": k, "Supplier": r.supplier if r.supplier in nd.SUPPLIER_COLOURS else "Other suppliers",
                  "iso3": nd.HISTORICAL.get(r.recipient_iso3, r.recipient_iso3), "n": n,
                  "width": round(.8 + 6 * min(1.0, r.tiv / vmax), 2), "op": .85 if lit else .07,
                  "Delivery": f"{r.supplier} → {r.recipient}", "TIV": f"{fmt(r.tiv)} million TIV in {y}"}
        rows += [{**common, "t": j, "x": float(x), "y": float(yy)} for j, (x, yy) in enumerate(pts[k])]
    return rows or [{"arc": -1, "Supplier": "Other suppliers", "iso3": "", "n": n, "width": 0.0, "op": 0.0, "Delivery": "",
                     "TIV": "", "t": 0, "x": 0.0, "y": 0.0}]


def flows_badge(y, top_n, highlight):
    """The line under the Arms flows map: what is drawn, and how much of the year's TIV that is."""
    f = year_flows(y)
    others = "all other deliveries" if top_n is None else f"the year's top {top_n} deliveries"
    if f.empty:
        return f"No deliveries in {y}"
    if highlight:
        h = f[f["supplier"] == highlight]
        if h.empty:
            return f"{highlight}: no deliveries in {y} · {others} dimmed"
        return f"{highlight}: all {len(h)} deliveries of {y} ({fmt(h['tiv'].sum())} million TIV) · {others} dimmed"
    drawn = f[f["drawable"]].head(top_n)
    if top_n is None:
        return (f"All deliveries drawn: {len(drawn):,} of {len(f):,} (the rest have no point on the map), "
                f"{pct(drawn['tiv'].sum(), f['tiv'].sum())} of this year's million TIV")
    return f"Top {len(drawn)} of {len(f):,} deliveries shown ({pct(drawn['tiv'].sum(), f['tiv'].sum())} of this year's million TIV)"


def flows_map(y, top_n, tint, highlight, selected, n):
    sup = alt.Color("Supplier:N", scale=alt.Scale(domain=SUP_LABELS, range=[nd.supplier_colour(k) for k in SUP_ORDER[:-1]]
                                                   + [nd.OTHER_COLOUR]), legend=map_legend("stroke"))
    arcs = (alt.Chart(alt.NamedData("wm_arcs")).mark_line(strokeCap="round", cursor="pointer", interpolate="linear")
            .encode(longitude="x:Q", latitude="y:Q", detail="arc:N", order="t:Q", color=sup,
                    strokeWidth=alt.StrokeWidth("width:Q", scale=None), opacity=alt.Opacity("op:Q", scale=None), tooltip=ARC_TIP)
            .add_params(ARC))
    ends = (alt.Chart(alt.NamedData("wm_arcs")).transform_filter("datum.t == 20 && datum.op > 0.5")
            .mark_circle(color=INK, opacity=.8, size=14).encode(longitude="x:Q", latitude="y:Q"))
    return world_map("flows", flow_info(y, tint), selected, n, alt.Fill("fill:N", scale=None), FLOW_TIP, "stroke", over=[arcs, ends],
                     datasets={"wm_arcs": arc_rows(y, top_n, highlight, n)})


# ---- Arms build-up: bubbles of the arms received in 10 years, coloured by regime type
@st.cache_data
def buildup_points(y):
    roll = nd.arms_rolling_hosted()
    v = roll.loc[y]
    reg = nd.regime_grid().loc[y]
    imp = panel[panel["year"] == y].set_index("iso3")["arms_imports_tiv"]
    p = pd.DataFrame({"v": v[v > 0]}).join(PX[["x", "y"]], how="inner")
    r = reg.reindex(p.index)
    vmax = float(roll.values.max())
    r_map = 1.5 + W_PX / 24 * np.sqrt(p["v"] / vmax)  # radius in map pixels, as BUB.radius in trash/app/site/adc.html
    d = 2 * r_map * MAP_H / H_PX                       # diameter on a map MAP_H px tall (for the labels below)
    p["r_map"] = r_map.round(2)                        # the drawn area follows the map's real size (see buildup_map)
    p["hx"], p["hy"] = p["x"], p["y"]                  # home: the country's point; x/y may drift to avoid overlaps
    p[["x", "y"]] = relax(p[["x", "y"]].to_numpy(float), r_map.to_numpy(float))
    p["moved"] = np.hypot(p["x"] - p["hx"], p["y"] - p["hy"]) > 1
    p["iso3"] = p.index
    p["Country"] = [f"{NAMES.get(i, i)} · 10 years to {y}" for i in p.index]
    p["Regime"] = [REG_LABELS[int(k)] if pd.notna(k) else "No regime data" for k in r]
    p["Regime in the year"] = [REG_LABELS[int(k)] if pd.notna(k) else f"No V-Dem data for {y}" for k in r]
    p["Received in 10 years"] = [f"{fmt(x)} million TIV" for x in p["v"]]
    p["Imports in the year"] = [f"{fmt(float(imp.get(i, 0) or 0))} million TIV in {y}" for i in p.index]
    p = p.sort_values("v", ascending=False).reset_index(drop=True)
    p["label"] = np.where((d.reindex(p["iso3"]).values > 26) & (np.arange(len(p)) < 14), p["iso3"], "")
    return p


def relax(xy, r, drift=16.0, rounds=60):
    """Push overlapping bubbles apart (bigger ones move less), at most `drift` map pixels from home, as BUB.relax of
    trash/app/site/adc.html (which does it step by step during the animation; here it is done once per year)."""
    home, xy = xy.copy(), xy.copy()
    if len(xy) < 2:
        return xy
    a2 = r ** 2
    for _ in range(rounds):
        xy += (home - xy) * .25
        dx = xy[None, :, 0] - xy[:, None, 0]
        dy = xy[None, :, 1] - xy[:, None, 1]
        dist = np.hypot(dx, dy) + 1e-9
        over = np.triu((r[:, None] + r[None, :] + .5 - dist) * .6, 1)
        over[over < 0] = 0
        ux, uy = dx / dist * over, dy / dist * over
        wa = a2[None, :] / (a2[:, None] + a2[None, :])     # share of the push taken by bubble i (the smaller one moves more)
        xy[:, 0] -= (ux * wa).sum(1) - (ux * (1 - wa)).sum(0)
        xy[:, 1] -= (uy * wa).sum(1) - (uy * (1 - wa)).sum(0)
        off = xy - home
        far = np.hypot(off[:, 0], off[:, 1])
        k = np.where(far > drift, drift / np.maximum(far, 1e-9), 1)
        xy = home + off * k[:, None]
    return xy.round(1)


BLD_TIP = [alt.Tooltip("Country:N"), alt.Tooltip("Received in 10 years:N"), alt.Tooltip("Imports in the year:N"),
           alt.Tooltip("Regime in the year:N", title="Regime")]


@st.cache_data
def buildup_info(y):
    v = nd.arms_rolling_hosted().loc[y]
    isos = list(dict.fromkeys(SHAPED + DOTS))
    return pd.DataFrame({"Country": [f"{NAMES.get(i, i)} · 10 years to {y}" for i in isos],
                         "fill": [NODATA if i in RINGS else "#78746c" for i in isos],
                         "Received in 10 years": [f"{fmt(float(v.get(i, 0) or 0))} million TIV" for i in isos],
                         "Imports in the year": "", "Regime in the year": ""}, index=isos)


def buildup_map(y, selected, n):
    """Bubble map of Arms build-up: area = major arms received in the 10 years to `y`, colour = regime type."""
    p = buildup_points(y).assign(n=n)
    colour = alt.Color("Regime:N", scale=alt.Scale(domain=BLD_DOMAIN, range=REG_COLS + [NO_REG]), legend=map_legend("circle"))
    # area in px²: the radius in map pixels times the scale of the drawn map (identity projection fitted to 960 × 423)
    bubbles = (alt.Chart(alt.NamedData("wm_bubbles"))
               .transform_calculate(area=f"PI * pow(datum.r_map * min(width / {W_PX}, height / {H_PX}), 2)")
               .mark_circle(opacity=.9, stroke="#151514", strokeWidth=0.8, cursor="pointer")
               .encode(longitude="x:Q", latitude="y:Q", size=alt.Size("area:Q", scale=None), color=colour,
                       order=alt.Order("v:Q", sort="descending"), tooltip=BLD_TIP)
               .add_params(BUBBLE, HOVER_BUBBLE))
    # a thin line points home where a bubble had to move (as in the HTML map)
    home = (alt.Chart(alt.NamedData("wm_bubbles")).transform_filter("datum.moved")
            .mark_rule(color=INK2, strokeWidth=.8, opacity=.7)
            .encode(longitude="hx:Q", latitude="hy:Q", longitude2="x:Q", latitude2="y:Q"))
    home_dot = (alt.Chart(alt.NamedData("wm_bubbles")).transform_filter("datum.moved")
                .mark_circle(color=INK2, size=8, opacity=.8).encode(longitude="hx:Q", latitude="hy:Q"))
    labels = (alt.Chart(alt.NamedData("wm_bubbles")).transform_filter("datum.label != ''")
              .mark_text(color="#111110", fontSize=7, fontWeight=500, cursor="pointer")
              .encode(longitude="x:Q", latitude="y:Q", text="label:N", tooltip=BLD_TIP)
              .add_params(BUBBLE_LABEL, HOVER_LABEL))
    rows = p.to_dict("records") or [{"iso3": "", "n": n, "x": 0.0, "y": 0.0, "hx": 0.0, "hy": 0.0, "moved": False, "v": 0.0,
                                     "r_map": 0.0, "Regime": "No regime data",
                                     "label": "", "Country": "", "Received in 10 years": "", "Imports in the year": "",
                                     "Regime in the year": ""}]
    return world_map("buildup", buildup_info(y), selected, n, alt.Fill("fill:N", scale=None), BLD_TIP, "circle",
                     over=[home, home_dot, bubbles, labels], datasets={"wm_bubbles": rows},
                     hovers=(HOVER_BUBBLE, HOVER_LABEL))


BLD_ROW = alt.selection_point(name="bld_row", fields=["iso3", "n"], on="click", empty=False)
BLD_ROW_HOVER = alt.selection_point(name="bld_row_hover", fields=["k"], on="pointerover", clear="pointerout", empty=False)


def buildup_top(y, n):
    """Side panel of Arms build-up: the 10 largest build-ups as rows (rank, name, bar coloured by regime, TIV), as the
    .sp-list of the HTML version. A click on a row opens the country card."""
    v = nd.arms_rolling_hosted().loc[y]
    top = v[v > 0].nlargest(10)
    reg = nd.regime_grid().loc[y]
    d = pd.DataFrame({"k": range(len(top)), "rank": [str(k + 1) for k in range(len(top))], "iso3": list(top.index),
                      "name": [NAMES.get(i, i) for i in top.index], "v": top.values,
                      "Regime": [REG_LABELS[int(reg[i])] if pd.notna(reg.get(i)) else "No regime data" for i in top.index],
                      "n": n})
    d["val"] = [fmt(x) for x in d["v"]]
    d["Country"] = [f"{nm} · {y - 9}–{y}" for nm in d["name"]]
    d["Received"] = [f"{fmt(x)} million TIV of major arms" for x in d["v"]]
    d["Regime in the year"] = [f"{r} in {y}" if r != "No regime data" else f"No V-Dem data in {y}" for r in d["Regime"]]
    d["vmax"] = float(top.max())

    def build():
        yk = alt.Y("k:O", axis=None, scale=alt.Scale(domain=list(range(10)), paddingInner=0, paddingOuter=0))
        xs = alt.Scale(nice=False, zero=True,
                       range=[alt.ExprRef("width * 0.6"), alt.ExprRef("width - 64")])
        tip = [alt.Tooltip("Country:N"), alt.Tooltip("Received:N", title="Received"), alt.Tooltip("Regime in the year:N", title="Regime")]
        base = alt.Chart(alt.NamedData("bld_top"))
        row = (base.mark_rect(color=INK, cornerRadius=4, cursor="pointer")
               .encode(x=alt.value(0), x2=alt.value("width"), y=yk,
                       opacity=alt.condition(BLD_ROW_HOVER, alt.value(.06), alt.value(0.001)), tooltip=tip)
               .add_params(BLD_ROW, BLD_ROW_HOVER))
        track = base.mark_bar(height=10, cornerRadius=3, color="#111110").encode(
            x=alt.X("vmax:Q", scale=xs, axis=None), x2=alt.value(alt.ExprRef("width * 0.6")), y=yk)
        bar = base.mark_bar(height=10, cornerRadius=3).encode(
            x=alt.X("v:Q", scale=xs, axis=None), x2=alt.value(alt.ExprRef("width * 0.6")), y=yk,
            color=alt.Color("Regime:N", scale=alt.Scale(domain=BLD_DOMAIN, range=REG_COLS + [NO_REG]), legend=None))
        rank = base.mark_text(align="left", color=MUTED, fontSize=8.4, font="IBM Plex Mono, ui-monospace, monospace").encode(
            x=alt.value(4), y=yk, text="rank:N")
        name = base.mark_text(align="left", color=INK, fontSize=9.1, limit=alt.ExprRef("width * 0.6 - 36")).encode(
            x=alt.value(28), y=yk, text="name:N")
        val = base.mark_text(align="right", color=INK, fontSize=8.4, fontWeight=500,
                                     font="IBM Plex Mono, ui-monospace, monospace").encode(x=alt.value("width"), y=yk, text="val:N")
        layers = alt.layer(row, track, bar, rank, name, val).properties(padding={"left": 0, "right": 4, "top": 0, "bottom": 0})
        return alt_finish(layers, SIDE_H - 64)

    return steady("bld_top", build, {"bld_top": d.to_dict("records")})


def supplier_top(y):
    """Side panel of Arms flows: the 10 largest suppliers of the year as rows (rank, name, bar in the supplier's
    colour, TIV), the same list as the top-10 of Arms build-up, so the map keeps the same size in every mode."""
    if EXPORTS is None:  # needs notebook 09, task 3
        return None
    e = EXPORTS[(EXPORTS["year"] == y) & (EXPORTS["tiv"] > 0)]
    top = e[~e["supplier"].map(nd.is_non_state)].set_index("supplier")["tiv"].nlargest(10)
    if top.empty:
        return None
    tot = e["tiv"].sum()
    d = pd.DataFrame({"k": range(len(top)), "rank": [str(k + 1) for k in range(len(top))], "name": list(top.index),
                      "v": top.values, "col": [nd.supplier_colour(s) for s in top.index]})
    d["val"] = [fmt(x) for x in d["v"]]
    d["Supplier"] = [f"{s} · {y}" for s in d["name"]]
    d["Delivered"] = [f"{fmt(x)} million TIV ({pct(x, tot)} of the year's total)" for x in d["v"]]
    d["vmax"] = float(top.max())

    def build():
        yk = alt.Y("k:O", axis=None, scale=alt.Scale(domain=list(range(10)), paddingInner=0, paddingOuter=0))
        xs = alt.Scale(nice=False, zero=True,
                       range=[alt.ExprRef("width * 0.6"), alt.ExprRef("width - 64")])
        tip = [alt.Tooltip("Supplier:N"), alt.Tooltip("Delivered:N")]
        base = alt.Chart(alt.NamedData("sup_top"))
        row = base.mark_rect(opacity=0.001).encode(x=alt.value(0), x2=alt.value("width"), y=yk, tooltip=tip)
        track = base.mark_bar(height=10, cornerRadius=3, color="#111110").encode(
            x=alt.X("vmax:Q", scale=xs, axis=None), x2=alt.value(alt.ExprRef("width * 0.6")), y=yk)
        bar = base.mark_bar(height=10, cornerRadius=3).encode(
            x=alt.X("v:Q", scale=xs, axis=None), x2=alt.value(alt.ExprRef("width * 0.6")), y=yk,
            color=alt.Color("col:N", scale=None, legend=None))
        rank = base.mark_text(align="left", color=MUTED, fontSize=8.4, font="IBM Plex Mono, ui-monospace, monospace").encode(
            x=alt.value(4), y=yk, text="rank:N")
        name = base.mark_text(align="left", color=INK, fontSize=9.1, limit=alt.ExprRef("width * 0.6 - 36")).encode(
            x=alt.value(28), y=yk, text="name:N")
        val = base.mark_text(align="right", color=INK, fontSize=8.4, fontWeight=500,
                                     font="IBM Plex Mono, ui-monospace, monospace").encode(x=alt.value("width"), y=yk, text="val:N")
        layers = alt.layer(row, track, bar, rank, name, val).properties(padding={"left": 0, "right": 4, "top": 0, "bottom": 0})
        return alt_finish(layers, SIDE_H - 64)

    return steady("sup_top", build, {"sup_top": d.to_dict("records")})


def regime_counts():
    """Countries per regime type (columns 0-3) per year (notebook 09, task 1)."""
    return nd.regime_counts()


def regime_bars(y):
    """Side panel of Regimes: one bar per regime type (liberal democracy on top), on one scale for all years."""
    rc = regime_counts()
    row, vmax = rc.loc[y], float(rc.values.max())
    tot = row.sum()
    d = pd.DataFrame({"k": range(4), "Regime": [REG_LABELS[r] for r in (3, 2, 1, 0)],
                      "n": [int(row.get(r, 0)) for r in (3, 2, 1, 0)], "vmax": vmax})
    d["tip"] = [f"{n} of {int(tot)} countries in {y} ({pct(n, tot)})" for n in d["n"]]

    def build():
        base = alt.Chart(alt.NamedData("reg_bars"))
        yk = alt.Y("k:O", axis=None, scale=alt.Scale(paddingInner=0, paddingOuter=0))
        x = alt.X("n:Q", axis=None, scale=alt.Scale(domain=[0, vmax], nice=False, zero=True))
        track = base.mark_bar(size=16, cornerRadius=3, color=LINE, opacity=.6).encode(
            x=alt.X("vmax:Q", axis=None, scale=alt.Scale(domain=[0, vmax])), y=yk)
        bars = (base.mark_bar(size=16, cornerRadius=3)
                .encode(x=x, y=yk, color=alt.Color("Regime:N", scale=alt.Scale(domain=[REG_LABELS[r] for r in (3, 2, 1, 0)],
                                                                              range=[REG_COLS[r] for r in (3, 2, 1, 0)]), legend=None),
                        tooltip=[alt.Tooltip("Regime:N"), alt.Tooltip("tip:N", title="Countries")]))
        names = base.mark_text(align="left", baseline="bottom", dy=-11, dx=2, color=INK2, fontSize=8.4).encode(
            x=alt.value(0), y=yk, text="Regime:N")
        counts = base.mark_text(align="right", baseline="bottom", dy=-11, color=INK, fontSize=9.1, fontWeight=600).encode(
            x=alt.value("width"), y=yk, text="n:Q")
        return alt_finish(alt.layer(track, bars, names, counts), 200)

    return steady("reg_bars", build, {"reg_bars": d.to_dict("records")})


@st.cache_data
def supplier_river():
    """Exports per year of the suppliers with a colour, the rest as "Other" (notebook 09, task 3a), or None."""
    if EXPORTS is None:
        return None
    t = EXPORTS.assign(group=np.where(EXPORTS["supplier"].isin(list(nd.SUPPLIER_COLOURS)), EXPORTS["supplier"], "Other"))
    return t.pivot_table(index="year", columns="group", values="tiv", aggfunc="sum").reindex(range(Y0, Y1 + 1)).fillna(0)


# "cur" is the year shown, so a click on the year picked before (and since left by Play) is a new selection
YEAR_PICK = alt.selection_point(name="year_pick", fields=["year", "cur"], on="click", empty=False, clear=False)
YEAR_HOVER = alt.selection_point(name="year_hover", fields=["year"], on="pointerover", clear="pointerout", empty=False)


@st.cache_data
def river_data(series, unit):
    """Long table of a river (one row per series and year, first series at the bottom) and the hover tooltip per year."""
    years = list(range(Y0, Y1 + 1))
    vals = pd.DataFrame({name: s.reindex(years).fillna(0) for name, s in series.items()}, index=years)
    tot = vals.sum(axis=1)
    shares = (vals.div(tot.replace(0, np.nan), axis=0) * 100).fillna(0)
    long = vals.stack().rename("value").reset_index()
    long.columns = ["year", "series", "value"]
    long["share"] = shares.stack().values
    long["k"] = long["series"].map({n: k for k, n in enumerate(series)})
    tips = pd.DataFrame({"year": years, "x0": [v - .5 for v in years], "x1": [v + .5 for v in years]})
    for k, name in enumerate(series):
        tips[f"s{k}"] = [f"{v:,.0f} {unit} ({sh:.0f}%)" for v, sh in zip(vals[name], shares[name])]
    return long, tips


@st.cache_data
def river_labels(long, share, ph):
    """Where to write each band's name: its thickest year (kept clear of the ends), the middle of the band, only if the
    band is at least 12 px thick there and the label does not collide with one already placed (the labels of stackView in
    trash/app/site/flows.js). About 8.5 px per year (the river is about 640 px wide beside the side panel)."""
    field = "share" if share else "value"
    wide = long.pivot(index="year", columns="series", values=field)
    order = long.drop_duplicates("series").sort_values("k")["series"].tolist()
    wide = wide[order]
    top = 100.0 if share else float(wide.sum(axis=1).max()) or 1.0
    base = wide.cumsum(axis=1) - wide
    ppy = 8.5
    note_hw = len("Soviet Union ends (1991)") * 2.9 / ppy  # the 1991 note at the top of the plot is kept clear too
    out, placed = [], [(1991.5 + note_hw, top * (1 - 9 / ph), note_hw)]
    for name in order:
        col = wide[name]
        yr = int(col.idxmax())
        if col.max() / top * ph < 12:
            continue
        hw = (len(name) * 3.2 + 4) / ppy  # half the label's width, in years
        x = min(max(yr, Y0 + hw), Y1 - hw)
        mid = float(base.loc[yr, name] + col.loc[yr] / 2)
        if any(abs(px - x) < phw + hw and abs(py - mid) / top * ph < 13 for px, py, phw in placed):
            continue
        placed.append((x, mid, hw))
        out.append({"year": x, "mid": mid, "series": name})
    return pd.DataFrame(out or [{"year": 0.0, "mid": 0.0, "series": ""}])


def river_spec(names, colours, unit, share, ph):
    """The river's chart on named data (riv_long, riv_tips, riv_names, riv_marks), built once per river, see steady()."""
    x = alt.X("year:Q", scale=alt.Scale(domain=[Y0, Y1], nice=False, zero=False),
              axis=alt.Axis(values=list(range(1950, 2030, 10)), format="d", grid=False, title=None, labelColor=MUTED))
    field = "share" if share else "value"
    yax = alt.Axis(title="% of world" if share else unit, tickCount=4, grid=True, domain=False, ticks=False,
                   labelExpr="datum.value + '%'" if share else "format(datum.value, '~s')")
    yy = alt.Y(f"{field}:Q", stack="zero", axis=yax,
               scale=alt.Scale(domain=[0, 100], nice=False) if share else alt.Scale(nice=True))
    area = (alt.Chart(alt.NamedData("riv_long")).mark_area(opacity=.88, stroke=None, interpolate="linear")
            .encode(x=x, y=yy, order=alt.Order("k:Q"), color=alt.Color("series:N", legend=None,
                                                                         scale=alt.Scale(domain=names, range=list(colours)))))
    tips = alt.Chart(alt.NamedData("riv_tips"))
    # one invisible column per year: hover shows every series of that year, a click picks the year
    cols = (tips.mark_rect(color=INK, cursor="pointer", clip=True)
            .encode(x="x0:Q", x2="x1:Q", y=alt.value(0), y2=alt.value("height"),
                    opacity=alt.condition(YEAR_HOVER, alt.value(.07), alt.value(0.001)),
                    tooltip=[alt.Tooltip("year:Q", title="Year", format="d")]
                    + [alt.Tooltip(f"s{k}:N", title=n) for k, n in reversed(list(enumerate(names)))])
            .add_params(YEAR_PICK, YEAR_HOVER))
    marks = alt.Chart(alt.NamedData("riv_marks"))
    ussr_mark, now_mark = marks.transform_filter("datum.kind == 'ussr'"), marks.transform_filter("datum.kind == 'now'")
    ussr = ussr_mark.mark_rule(color=MUTED, strokeDash=[2, 3], strokeWidth=1).encode(x="year:Q")
    now = now_mark.mark_rule(color=INK, strokeWidth=2, clip=True).encode(x="year:Q")  # clipped: on 2025 it sits on the edge
    # names written on the bands, at each band's thickest year, and the 1991 note inside the plot (as the HTML rivers)
    band_names = alt.Chart(alt.NamedData("riv_names")).mark_text(color=INK, fontSize=7.7, fontWeight=500).encode(
        x="year:Q", y=alt.Y("mid:Q", axis=yax), text="series:N")
    ussr_note = ussr_mark.mark_text(text="Soviet Union ends (1991)", color=INK2, fontSize=7.7,
                                    align="left", baseline="top", dx=4, dy=2).encode(x="year:Q", y=alt.value(0))
    # the hovered year, written at the bottom of the river with a thin line, so the pointer's year is always visible
    hovered = {"param": "year_hover", "empty": False}
    hover_rule = (tips.transform_filter(hovered)
                  .mark_rule(color=INK2, strokeWidth=1, strokeDash=[2, 2]).encode(x="year:Q"))
    hover_year = alt.layer(*[  # beside the line, on the side with room, so it never reaches outside the plot
        tips.transform_filter(hovered).transform_filter(f"datum.year {op} {(Y0 + Y1) / 2}")
        .mark_text(color=INK, fontSize=9.8, fontWeight="bold", font="IBM Plex Mono, ui-monospace, monospace",
                   baseline="bottom", dy=-3, align=a, dx=4 if a == "left" else -4)
        .encode(x="year:Q", y=alt.value("height"), text=alt.Text("year:Q", format="d"))
        for a, op in (("left", "<="), ("right", ">"))])
    # the headline of the year: its text and its alignment (left near 1950, right near 2025) are data, so the spec
    # stays the same from year to year; one text layer per alignment, the data shows one of them
    headlines = [now_mark.transform_filter(f"datum.align == '{a}'")
                 .mark_text(color=INK, fontSize=8.4, font="IBM Plex Mono, ui-monospace, monospace",
                            fontWeight="bold", baseline="bottom", dy=-4, align=a)
                 .encode(x="year:Q", y=alt.value(0), text="label:N") for a in ("left", "center", "right")]
    layers = [area, band_names, ussr, ussr_note, now, hover_rule, hover_year, cols, *headlines]
    return alt_finish(alt.layer(*layers).properties(padding={"left": 4, "right": 8, "top": 22, "bottom": 4}), ph)


# The fixed parts of the three rivers (band names, colours, unit), shared by the page and warm_specs()
RIVERS = {"riv_reg": (REG_LABELS, REG_COLS, "countries"),
          "riv_sup": (["Other suppliers" if k == "Other" else k for k in SUP_ORDER], [nd.supplier_colour(k) for k in SUP_ORDER],
                      "million TIV"),
          "riv_bld": (REG_LABELS + ["No regime data"], REG_COLS + [NO_REG], "million TIV, 10 years")}
RIVER_PH = 129  # plot height of the rivers; the padding above holds the headline


def river(key, series, y, label, share=False):
    """The spec of a stacked river of time, 1950 to 2025, with the year marked (drawn by river_draw)."""
    names, colours, unit = RIVERS[key]
    assert list(series) == names
    long, tips = river_data(series, unit)
    # centred only where it has room on both sides: a headline reaching outside the plot made the river shrink
    align = "left" if y < Y0 + 22 else "right" if y > Y1 - 22 else "center"
    marks = pd.DataFrame({"year": [1991, y], "kind": ["ussr", "now"], "label": ["", label], "align": ["", align]})
    data = {"riv_long": long.to_dict("records"), "riv_tips": tips.assign(cur=y).to_dict("records"),
            "riv_names": river_labels(long, share, RIVER_PH).to_dict("records"), "riv_marks": marks.to_dict("records")}
    return steady(("river", key, share), lambda: river_spec(names, colours, unit, share, RIVER_PH), data)


def river_draw(key, chart):
    """Draw a river prepared by river(); a click on a year jumps there."""
    def clicked():
        pts = ((ss[key].get("selection") or {}).get("year_pick")) or []
        if pts and pts[0].get("year") is not None:
            set_year(round(pts[0]["year"]))

    st.vega_lite_chart(chart, key=key, on_select=clicked, selection_mode="year_pick", width="stretch",
                       alt="River of time, 1950 to 2025. Click a year to show it.")


# ------------------------------------------------------------------ trends: the numbers of the year as small charts
# Under the river, each mode shows two of its yearly numbers over 1950 to 2025 instead of a row of figures: the year
# is a rule, its values are written at the rule. Built once per chart (steady), so Play only swaps the data.
TREND_H = 110


@st.cache_data
def trend_tables():
    """Per year, from the tables of notebook 09: regime counts (task 1), world imports and the largest importer
    (task 2), the 10-year build-up split by regime (task 4) and, once task 3 is done, deliveries, transfers and the
    top supplier and recipient."""
    rc = regime_counts()
    t = pd.DataFrame(index=range(Y0, Y1 + 1))
    t["dem"], t["aut"] = rc[2] + rc[3], rc[0] + rc[1]
    imp = nd.imports_year()
    t["imported"] = imp["imports_tiv"].fillna(0)
    t["top_imp"] = imp["top_importer_name"].fillna("–")
    if FLOWS_YEAR is not None:
        t["delivered"] = FLOWS_YEAR["delivered_tiv"].fillna(0)
        t["transfers"] = FLOWS_YEAR["transfers"].fillna(0)
        t["top_sup"] = FLOWS_YEAR["top_supplier"].fillna("–")
        t["top_sup_tiv"] = FLOWS_YEAR["top_supplier_tiv"].fillna(0)
        t["top_rec"] = FLOWS_YEAR["top_recipient"].map(lambda i: NAMES.get(i, i)).fillna("–")
    b = nd.buildup_rows()
    tot = b.sum(axis=1).replace(0, np.nan)
    t["to_dem"] = ((b[2] + b[3]) / tot * 100).fillna(0)
    t["to_aut"] = ((b[0] + b[1]) / tot * 100).fillna(0)
    return t


def trend_spec(names, colours, mark, y_title, y_format):
    """Lines (or bars) of one to three series over 1950 to 2025, the year as a rule with a dot on each line. The
    year's values are written under the chart's title (trend_draw), not in the chart: in a chart a third of the page
    wide they covered the bars or were cut off, and a label reaching outside the plot made Vega squeeze the plot."""
    # a year and a half of room at both ends: the dot on 1950 or 2025 would otherwise stick out of the plot, and Vega
    # shrinks the plot to fit anything that does
    x = alt.X("year:Q", scale=alt.Scale(domain=[Y0 - 1.5, Y1 + 1.5], nice=False, zero=False),
              axis=alt.Axis(values=list(range(1950, 2030, 10)), format="d", grid=False, title=None, labelColor=MUTED))
    colour = alt.Color("series:N", scale=alt.Scale(domain=names, range=colours), legend=None)
    yy = alt.Y("value:Q", axis=alt.Axis(title=y_title, tickCount=3, grid=True, domain=False, ticks=False,
                                       format=y_format), scale=alt.Scale(nice=True, zero=True))
    rows = alt.Chart(alt.NamedData("tr_rows"))
    # every mark clipped to the plot: Vega leaves clipped marks out when it fits the chart to its box, so a dot or a
    # line on the edge can never make the plot shrink by a pixel
    body = (rows.mark_bar(opacity=.75, width={"band": .8}, clip=True) if mark == "bar"
            else rows.mark_line(strokeWidth=1.8, interpolate="monotone", clip=True)).encode(x=x, y=yy, color=colour)
    now = alt.Chart(alt.NamedData("tr_now"))
    rule = now.transform_filter("datum.k == 0").mark_rule(color=INK, strokeWidth=1.5, clip=True).encode(x="year:Q")
    dots = now.mark_circle(size=40, opacity=1, stroke=SURF, strokeWidth=1, clip=True).encode(
        x="year:Q", y="value:Q", color=colour)
    # one invisible column per year: hovering shows the year at the bottom, a click jumps there (as on the river)
    years = alt.Chart(alt.NamedData("tr_years"))
    hover = alt.selection_point(name="tr_hover", fields=["year"], on="pointerover", clear="pointerout", empty=False)
    pick = alt.selection_point(name="tr_pick", fields=["year", "cur"], on="click", empty=False, clear=False)
    hovered = {"param": "tr_hover", "empty": False}
    cols = (years.mark_rect(color=INK, cursor="pointer")
            .encode(x="x0:Q", x2="x1:Q", y=alt.value(0), y2=alt.value("height"),
                    opacity=alt.condition(hover, alt.value(.07), alt.value(0.001)), tooltip=alt.value(None))
            .add_params(hover, pick))
    # the hovered year, written beside the hover column (right of it in the first half, left in the second), so it
    # never reaches outside the plot
    hover_year = alt.layer(*[
        years.transform_filter(hovered).transform_filter(f"datum.year {op} {(Y0 + Y1) / 2}")
        .mark_text(color=INK, fontSize=9.1, fontWeight="bold", font="IBM Plex Mono, ui-monospace, monospace",
                   baseline="bottom", dy=-3, align=a, dx=4 if a == "left" else -4)
        .encode(x="year:Q", y=alt.value("height"), text=alt.Text("year:Q", format="d"))
        for a, op in (("left", "<="), ("right", ">"))])
    return alt_finish(alt.layer(body, rule, dots, cols, hover_year)
                      .properties(padding={"left": 4, "right": 8, "top": 6, "bottom": 2}), TREND_H)


def trend(key, title, series, colours, y, texts, mark="line", y_title=None, y_format="~s"):
    """One trend chart: `series` maps a name to its yearly values; `texts` are the values of year `y`, written under the title."""
    names = list(series)
    rows = [{"year": int(t), "series": n, "value": float(v)} for n in names for t, v in series[n].items()]
    now = [{"year": y, "series": n, "value": float(series[n].get(y, 0)), "k": k} for k, n in enumerate(names)]
    years = [{"year": t, "x0": t - .5, "x1": t + .5, "cur": y} for t in range(Y0, Y1 + 1)]
    spec = steady(("trend", key), lambda: trend_spec(names, colours, mark, y_title, y_format),
                  {"tr_rows": rows, "tr_now": now, "tr_years": years})
    return key, title, spec, f"{y}: " + " · ".join(t for t in texts if t)


def trend_draw(key, title, spec, values):
    """Draw a trend chart prepared by trend(); a click on a year jumps there."""
    def clicked():
        pts = ((ss[key].get("selection") or {}).get("tr_pick")) or []
        if pts and pts[0].get("year") is not None:
            set_year(round(pts[0]["year"]))

    st.markdown(f"**{title}**  \n:small[:gray[{values}]]")
    st.vega_lite_chart(spec, key=key, on_select=clicked, selection_mode="tr_pick", width="stretch",
                       alt=f"{title}, 1950 to 2025, with the chosen year marked. Click a year to show it.")


def trends(y):
    """The trend charts of the mode, prepared (not drawn): a list of (key, title, spec), drawn side by side."""
    t = trend_tables()
    r = t.loc[y]
    imported = trend("tr_imported", "Major arms imported, million TIV", {"Imported": t["imported"]}, [ACC_BAR], y,
                     [f"{fmt(r['imported'])} · largest importer {r['top_imp']}"], mark="bar")
    if mode == "Arms flows":
        if FLOWS_YEAR is None:  # the year's deliveries and transfers need notebook 09, task 3
            return [imported]
        return [trend("tr_delivered", "Major arms delivered, million TIV", {"Delivered": t["delivered"]}, [ACC_BAR], y,
                      [f"{fmt(r['delivered'])} · top supplier {r['top_sup']}"], mark="bar"),
                trend("tr_transfers", "Transfers (supplier to recipient)", {"Transfers": t["transfers"]}, [INK2], y,
                      [f"{int(r['transfers'])} · top recipient {r['top_rec']}"])]
    if mode == "Arms build-up":
        return [trend("tr_split", "Where the arms of 10 years went, % of million TIV",
                      {"To democracies": t["to_dem"], "To autocracies": t["to_aut"]}, [REG_COLS[2], REG_COLS[1]], y,
                      [f"{r['to_dem']:.0f}% to democracies", f"{r['to_aut']:.0f}% to autocracies"], y_format="d"),
                imported]
    regimes = trend("tr_regimes", "Democracies and autocracies, number of countries",
                    {"Democracies": t["dem"], "Autocracies": t["aut"]}, [REG_COLS[2], REG_COLS[1]], y,
                    [f"{int(r['dem'])} democracies", f"{int(r['aut'])} autocracies"])
    ex = exporters()
    if ex is None or FLOWS_YEAR is None:  # the exporter chart needs notebook 09, task 3
        return [regimes, imported]
    top = ex.loc[y].idxmax() if ex.loc[y].sum() else None  # the highest line carries the label
    return [regimes, imported,
            trend("tr_exported", "Major arms exported, million TIV", {k: ex[k] for k in EXPORTERS}, EXPORTER_COLS, y,
                  # one label, at the highest line: the largest single exporter of the year ("All other suppliers" is
                  # many countries together, so it is never named as the largest exporter)
                  [f"{fmt(r['top_sup_tiv'])} · top exporter {r['top_sup']}" if k == top else "" for k in EXPORTERS])]


# the exporter chart: the two largest suppliers of the whole period and all others (Soviet Union and Russia together)
EXPORTERS = ["United States", "Soviet Union / Russia", "All other suppliers"]


@st.cache_data
def exporters():
    """Exports per year of the United States, the Soviet Union and Russia, and all others (notebook 09, task 3a)."""
    if EXPORTS is None:
        return None
    f = EXPORTS
    who = np.where(f["supplier"] == "United States", EXPORTERS[0],
                   np.where(f["supplier"].isin(["Soviet Union", "Russia"]), EXPORTERS[1], EXPORTERS[2]))
    return (f.assign(who=who).pivot_table(index="year", columns="who", values="tiv", aggfunc="sum")
            .reindex(index=range(Y0, Y1 + 1), columns=EXPORTERS).fillna(0))


def trends_draw(prepared):
    """Draw the prepared trend charts side by side."""
    for col, args in zip(st.columns(len(prepared), gap="large"), prepared):
        with col:
            trend_draw(*args)


def side_header(title, note):
    st.markdown(f"**{title}**  \n:gray[{note}]")


def country_card(iso, y):
    """Card of one country in the year (Regimes and Arms build-up): regime, conflict, arms imports and exports."""
    g = panel[(panel["iso3"] == iso) & (panel["year"] == y)]
    with st.container(horizontal=True, vertical_alignment="center", gap="small"):
        st.markdown(f"**{NAMES[iso]}** · {y}", width="stretch")
        st.button("Compare", icon=":material/compare_arrows:", key="wm_open_cmp", type="tertiary", on_click=open_in_compare,
                  args=(iso,), help="Open this country in Countries & compare")
        st.button("", icon=":material/close:", key="wm_card_x", type="tertiary", on_click=close_card, help="Close the card")
    if g.empty:
        st.caption(f"No V-Dem data for {NAMES[iso]} in {y}.")
    else:
        r = g.iloc[0]
        conflict = ("war (1,000+ deaths)" if r["max_intensity"] == 2 else "minor armed conflict" if r["max_intensity"] == 1
                    else "no armed conflict")
        idx = round(float(r["democracy_index"]) + 1e-9, 2)  # rounded half up, as the map's tooltip
        st.caption(f"{str(r['regime_label']).capitalize()} · democracy index {idx:.2f} · {conflict}")
    f = flows[flows["year"] == y]
    imp = f[f["recipient_iso3"] == iso].groupby("supplier")["tiv"].sum().sort_values(ascending=False)
    imp_total = float(g["arms_imports_tiv"].iloc[0]) if len(g) and pd.notna(g["arms_imports_tiv"].iloc[0]) else imp.sum()
    exp = f[(f["supplier_iso3"] == iso)].groupby("recipient_iso3")["tiv"].sum().sort_values(ascending=False)
    a, b = st.columns(2)
    if mode == "Arms build-up":
        a.metric("Received in 10 years (million TIV)", fmt(nd.arms_rolling_hosted().loc[y].get(iso, 0)), help=f"Major arms received {y - 9}–{y}, in million TIV (SIPRI trend-indicator values)")
        b.metric(f"Imports {y} (million TIV)", fmt(imp_total), help="Major arms received in the year, in million TIV (SIPRI trend-indicator values)")
    else:
        a.metric(f"Imports {y} (million TIV)", fmt(imp_total), help="Major arms received in the year, in million TIV (SIPRI trend-indicator values)")
        b.metric(f"Exports {y} (million TIV)", fmt(exp.sum()), help="Major arms delivered in the year, in million TIV (SIPRI trend-indicator values)")

    if len(imp):
        t = pd.DataFrame({"Main suppliers": imp.index, "TIV": imp.values}).head(3)
        st.dataframe(t, hide_index=True, height=35 * len(t) + 38, column_config={
            "TIV": st.column_config.ProgressColumn("Million TIV", format="%.0f", min_value=0, max_value=float(imp.max()))})
    else:
        st.caption(f"No major arms imports in {y}.")
    if len(exp):
        st.caption("Main recipients (million TIV): " + ", ".join(f"{NAMES.get(i, i)} {fmt(v)}" for i, v in exp.head(3).items())
                   + (f" and {len(exp) - 3} more" if len(exp) > 3 else ""))


# ------------------------------------------------------------------ pinned country card of the chord ring (Arms flows)
# ss["wm_pin"] is a card key ("r:ISO3" or "s:Supplier"). Set by the sidebar "Country details" (when it changes), by a
# click on the map (a country or an arc: its recipient) or on a country node of the ring; cleared by the card's ×.
_UNSET = object()
if ss.get("_wm_card_prev", _UNSET) != card_iso:
    ss["_wm_card_prev"] = card_iso
    ss["_wm_card_n"] = ss.get("_wm_card_n", 0) + 1
    ss["wm_pin"] = f"r:{card_iso}" if card_iso else None


def chord_pin():
    ss["wm_pin"] = ss["wm_chord"].pin


def chord_close():
    ss["wm_pin"] = None


MAP_KEY = {"Regimes": "wm_map_reg", "Arms flows": "wm_map_flow", "Arms build-up": "wm_map_bld"}


def map_clicked():
    """A click on the map: a country, a dot, a stripe, a bubble or (Arms flows) a delivery line, whose recipient is picked.
    Arms flows pins the card of the chord ring; the other modes open the country card."""
    sel = ss[MAP_KEY[mode]].get("selection") or {}
    for name in MAP_SELECTIONS[mode]:
        pts = sel.get(name) or []
        iso = pts[0].get("iso3") if pts else None
        if iso:
            iso = nd.HISTORICAL.get(iso, iso)
            if mode == "Arms flows":
                if iso in NAMES:
                    ss["wm_pin"] = "r:" + iso
            else:
                pick_country(iso)
            return


def buildup_row_clicked():
    pts = (ss["bld_top_chart"].get("selection") or {}).get("bld_row") or []
    if pts and pts[0].get("iso3"):
        pick_country(pts[0]["iso3"])


# ------------------------------------------------------------------ the map card (re-run on its own while playing)
ss["_wm_interval"] = play_interval()


@st.fragment(run_every=ss["_wm_interval"] if ss["playing"] else None)
def map_card():
    """The map card, timed: how long a step takes here sets how fast Play may go (see play_interval)."""
    t0 = time.perf_counter()
    playing = ss["playing"]
    draw_map_card()  # a rerun or a page switch inside it ends the run here, so only complete steps are measured
    if playing:  # only Play steps count (the first load of a page is much slower and would slow Play for nothing)
        took = time.perf_counter() - t0
        ss["_wm_step_s"] = .6 * ss.get("_wm_step_s", took) + .4 * took  # a running average of the last steps
        # steps slower than the interval allows: the next run is a full one, which sets the slower interval
        if 1.3 * ss["_wm_step_s"] > 1.15 * ss.get("_wm_interval", 0) and ss["_wm_interval"] < 2.0:
            ss["_wm_full"] = True


def draw_map_card():
    if ss.pop("_wm_go", None):
        st.switch_page(COMPARE)
    if ss.pop("_wm_full", False):  # a click picked a year or a country: redraw the sidebar too (outside this fragment)
        st.rerun(scope="app")
    p0, p1 = period()
    if ss["playing"]:
        if ss["year"] >= p1:
            ss["playing"] = False
            st.rerun(scope="app")
        ss["year"] += 1
    y = ss["year"]
    g = panel[panel["year"] == y]

    # Everything this year needs is prepared first (map, side panel, chord, river and trend charts) and only then
    # drawn, one element right after the other: the charts get their new year within a few milliseconds of each
    # other, instead of one by one while the data of the next one is still being worked out.
    pin = ss.get("wm_pin") or ""
    pin_iso = pin[2:] if pin.startswith("r:") else nd.SUPPLIER_ISO.get(pin[2:]) if pin.startswith("s:") else None
    n = f"{ss.get('_wm_card_n', 0)}|{pin}"
    if mode == "Regimes":
        chart = regimes_map(y, show_conflict, card_iso, n)
        badge = (f"Striped: active armed conflict in {y} (denser stripes: war) · dark grey: no data" if show_conflict
                 else f"Dark grey: no V-Dem data for {y}")
    elif mode == "Arms flows":
        chart = flows_map(y, top_n, tint, highlight, pin_iso, n)
        badge = flows_badge(y, top_n, highlight)
    else:
        chart = buildup_map(y, card_iso, n)
        badge = f"Bubble area: major arms received {y - 9}–{y} (same scale for all years)"
    side = None
    if card_iso is None and not BIG:
        side = supplier_top(y) if mode == "Arms flows" else regime_bars(y) if mode == "Regimes" else buildup_top(y, n)
    if not BIG:
        if mode == "Arms flows":
            chord_data.ring(int(y))
            chord_data.cards(int(y), ss.get("wm_pin"))
        if mode == "Regimes":
            rc = regime_counts()
            row = rc.loc[y]
            riv = river("riv_reg", {REG_LABELS[i]: rc.get(i, pd.Series(0, index=rc.index)) for i in range(4)}, y,
                        f"{y} · {int(row.get(2, 0) + row.get(3, 0))} of {int(row.sum())} democracies · "
                        f"{int(g['conflict_active'].sum())} in armed conflict, "
                        f"{int((g['max_intensity'] == 2).sum())} at war")
            riv_key = "riv_reg"
        elif mode == "Arms flows":
            sup = supplier_river()
            riv = None if sup is None else river(
                "riv_sup", {("Other suppliers" if k == "Other" else k): sup.get(k, pd.Series(0, index=sup.index))
                            for k in SUP_ORDER}, y, f"{y} · {fmt(sup.loc[y].sum())} million TIV", share=share)
            riv_key = "riv_sup"
        else:
            b = nd.buildup_rows()
            riv = river("riv_bld", {**{REG_LABELS[i]: b[i] for i in range(4)}, "No regime data": b[4]}, y,
                        f"{y} · {fmt(b.loc[y].sum())} million TIV received {y - 9}–{y}")
            riv_key = "riv_bld"
        prepared = trends(y)

    def draw_year_bar():
        # the year bar, pinned to the bottom of the screen (st.bottom): Play, speed and the year; the year line follows Play
        with year_bar:
            with st.container(horizontal=True, vertical_alignment="center", gap="medium"):
                st.button("Pause" if ss["playing"] else "Play", icon=":material/pause:" if ss["playing"] else ":material/play_arrow:",
                          type="primary", on_click=toggle_play, key="wm_play")
                st.segmented_control("Speed", list(SPEEDS), key="wm_speed", required=True, on_change=full_rerun,
                                     label_visibility="collapsed", help="Play speed")
                # as the HTML year bar: "Year", the year line (hover shows a year, a click jumps there), the year in
                # large digits, then empty space where the period buttons were
                st.caption("Year", width="content")
                year_line("wm_year_line", y, p0, p1, set_year)
                st.markdown(f"### {y}", width="content")
                st.space(PERIOD_SPACE)  # where the period buttons were: left empty, so the year line keeps its width

    with st.container(border=True):
        title, modes = st.columns([1, 1], vertical_alignment="center")
        title.subheader(f"{TITLES[mode]} in {y}", anchor=False)
        with modes.container(horizontal=True, horizontal_alignment="right"):
            st.segmented_control("Map shows", MODES, key="wm_mode", required=True, on_change=full_rerun,
                                 label_visibility="collapsed")
            st.button("Exit full size" if BIG else "Full size", icon=":material/close_fullscreen:" if BIG else
                      ":material/open_in_full:", key="wm_big_btn", on_click=toggle_big,
                      help=None if BIG else "Fill the window with the map, with the year bar still at the bottom. Scroll "
                                            "to zoom, drag to move, double-click to see the whole world again.")

        # one map for the three modes: same chart, size, projection and legend box; the badge below always takes one line
        # map | side panel, the same split in every mode so the map keeps one size (Regimes: regime bars; Arms flows:
        # the 10 largest suppliers; Arms build-up: the 10 largest build-ups). Arms flows then has the chord ring in a
        # row of its own, and every mode ends with the river of time at full width. The map's height follows its
        # width, so it grows with the screen.
        # full size: the map alone (a country card, when one is open, stays beside it)
        if BIG and card_iso is None:
            left, right = st.container(), None
        else:
            left, right = st.columns([3.2, 1], gap="medium", vertical_alignment="center")
        with left:
            st.vega_lite_chart(chart, key=MAP_KEY[mode], on_select=map_clicked, selection_mode=MAP_SELECTIONS[mode],
                            width="stretch", alt=f"World map: {TITLES[mode].lower()} in the chosen year. Click a country for its card.")
            st.badge(badge, color="gray")
            # the year bar (pinned to the bottom of the screen) right after the map, so both get the new year together
            draw_year_bar()
        if BIG:  # full size: only the map (and the card beside it)
            if right is not None:
                with right:
                    country_card(card_iso, y)
            return
        if mode == "Arms flows":  # the chord ring of the HTML, in a full-width row under the map
            if pin_iso in NAMES:  # a pinned country: its card can open the compare page
                st.markdown(f"**Who supplied whom in {y}**")
                st.button(f"Open {NAMES[pin_iso]} in Countries & compare", icon=":material/compare_arrows:",
                          type="tertiary", key="wm_pin_cmp", on_click=open_in_compare, args=(pin_iso,))
            else:
                side_header(f"Who supplied whom in {y}", "Hover a country, click to pin its card")
            chord_ring(y, pinned=ss.get("wm_pin"), height=SIDE_H + 60, key="wm_chord",
                       tween_ms=int(min(800, 700 * PACE[mode] / SPEEDS[speed])), on_pin=chord_pin, on_close=chord_close)
        riv_col = st.container()
        with right:
            with st.container(border=False):
                if card_iso is not None:
                    country_card(card_iso, y)
                elif mode == "Arms flows":
                    side_header(f"Largest suppliers in {y}", "Million TIV delivered in the year")
                    if EXPORTS is None:
                        st.caption("Needs the exports table of notebook 09 (task 3).")
                    elif side is None:
                        st.info(f"No deliveries in {y}.", icon=":material/info:")
                    else:
                        st.vega_lite_chart(side, key="sup_top_chart", width="stretch",
                                        alt="The 10 largest arms suppliers in the chosen year")
                elif mode == "Regimes":
                    rc = regime_counts().loc[y]
                    side_header(f"Regimes in {y}", f"Number of countries ({int(rc.sum())} with data) · "
                                f"{int(g['conflict_active'].sum())} in armed conflict, "
                                f"{int((g['max_intensity'] == 2).sum())} of them at war")
                    st.vega_lite_chart(side, key="reg_bars", width="stretch",
                                    alt="Bars of the number of countries per regime type in the year")
                else:
                    side_header(f"Largest build-ups, {y - 9}–{y}", "Million TIV received in 10 years")
                    v = nd.arms_rolling_hosted().loc[y]
                    top = v[v > 0].nlargest(10)
                    ss["_wm_bld_top"] = list(top.index)
                    if top.empty:
                        st.info(f"No major arms received in {y - 9}–{y}.", icon=":material/info:")
                    else:
                        st.vega_lite_chart(side, key="bld_top_chart", on_select=buildup_row_clicked,
                                        selection_mode="bld_row", width="stretch",
                                        alt="The 10 countries that received the most major arms in the 10 years up to the chosen year")

        # river of time and the trend charts, prepared above: click a year to jump there
        if riv is not None:  # Arms flows: the suppliers' river needs notebook 09, task 3
            with riv_col:
                river_draw(riv_key, riv)
        trends_draw(prepared)

        st.caption(NOTES[mode])
        num = st.expander("Show the numbers", on_change="rerun", key="wm_numbers")
        if num.open:  # the table is only built while the expander is open
            with num:
                numbers(y)


def numbers(y):
    """The table behind the map of the year, per mode (ovTable and the flows table in trash/app/site/adc.html)."""
    if mode == "Arms flows":
        f = year_flows(y)
        if f.empty:
            st.info(f"No deliveries in {y}.", icon=":material/info:")
            return
        tot = f["tiv"].sum()
        st.dataframe(pd.DataFrame({"Supplier": f["supplier"], "Recipient": f["recipient"], "TIV": f["tiv"],
                                   f"Share of {y}": f["tiv"] / tot * 100}), hide_index=True, height=280, column_config={
            "TIV": st.column_config.NumberColumn("Million TIV", format="%,.1f"),
            f"Share of {y}": st.column_config.NumberColumn(format="%.1f%%")})
    elif mode == "Arms build-up":
        v = nd.arms_rolling_hosted().loc[y]
        top = v[v > 0].nlargest(40)
        if top.empty:
            st.info(f"No major arms received in {y - 9}–{y}.", icon=":material/info:")
            return
        reg = nd.regime_grid().loc[y]
        st.dataframe(pd.DataFrame({"#": range(1, len(top) + 1), "Country": [NAMES.get(i, i) for i in top.index],
                                   f"Regime in {y}": [REG_LABELS[int(reg[i])] if pd.notna(reg.get(i)) else "No data" for i in top.index],
                                   f"Million TIV {y - 9}–{y}": top.values}), hide_index=True, height=280,
                     column_config={f"Million TIV {y - 9}–{y}": st.column_config.NumberColumn(format="%,.0f")})
    else:
        rc = regime_counts().loc[y]
        tot = rc.sum()
        rows = [(REG_LABELS[r], int(rc.get(r, 0)), rc.get(r, 0) / tot * 100 if tot else 0) for r in (3, 2, 1, 0)]
        rows.append(("All countries with data", int(tot), 100.0))
        st.dataframe(pd.DataFrame(rows, columns=[f"Regime type, {y}", "Countries", "Share"]), hide_index=True,
                     column_config={"Share": st.column_config.NumberColumn(format="%.0f%%")})


if not BIG:
    st.header("What happens to democracy during and after armed conflict?", anchor=False)
    st.caption("Regimes (V-Dem), armed conflicts (UCDP) and arms transfers (SIPRI), 1950 to 2025. Hover for details, "
               "click a country for its card.")
year_bar = st.bottom.container()  # filled by the map card, so Play and the year stay in view while scrolling
map_card()
if BIG:  # full size: the map card is the whole page
    st.stop()


def warm_specs():
    """Build the specs of the modes not shown yet, once per server and after the page is drawn, so the first switch
    to a mode is as quick as every later one (building them on the switch made that run slow enough to fade)."""
    store, y, n = _specs(SPEC_VERSION), ss["year"], ""  # n is only data (the click counter), any value builds the same spec
    # the keys as steady() stores them (the map's includes the full-size view): with the wrong keys this built all
    # three maps' data again on every full run
    if ("map", "regimes", BIG) not in store:
        regimes_map(y, True, None, n)
    if ("map", "flows", BIG) not in store:
        flows_map(y, 25, True, None, None, n)
    if ("map", "buildup", BIG) not in store:
        buildup_map(y, None, n)
    if "reg_bars" not in store:
        regime_bars(y)
    if "sup_top" not in store:
        supplier_top(y)
    if "bld_top" not in store:
        buildup_top(y, n)
    chord_data.slot_max()  # the chord ring's fixed slots, from all years (0.3 s, once)
    for key, (names, colours, unit) in RIVERS.items():
        for share in (False, True) if key == "riv_sup" else (False,):
            if ("river", key, share) not in store:
                store[("river", key, share)] = river_spec(names, colours, unit, share, RIVER_PH).to_dict()



# ------------------------------------------------------------------ the results: a link to Findings (the page that has them)
with st.container(horizontal=True, vertical_alignment="center"):
    st.markdown(":primary[:small[**MAIN FINDING**]]", width="content")
    st.markdown("Democracy falls slowly behind after a conflict starts; arms imports make no clear difference.",
                width="stretch")
    if st.button("See the findings", icon=":material/arrow_forward:", type="tertiary", key="wm_to_findings"):
        st.switch_page("native_pages/findings.py")
st.divider()

# ------------------------------------------------------------------ data sources
head, link = st.columns([3, 1], vertical_alignment="bottom")
head.markdown(":primary[**Data sources**]")
with link:
    with st.container(horizontal=True, horizontal_alignment="right"):
        if st.button("How the data is combined", icon=":material/arrow_forward:", type="tertiary", key="wm_to_about"):
            st.switch_page("native_pages/about.py")
for col, (title, text) in zip(st.columns(3, gap="large"), [
    ("UCDP/PRIO Armed Conflict v26.1", "Conflicts with at least 25 battle deaths in a year. Type and intensity per conflict-year."),
    ("V-Dem v16 (Core)", "Electoral democracy index from 0 to 1 and the four-category Regimes of the World classification."),
    ("SIPRI Arms Transfers", "Deliveries of major conventional arms in trend-indicator values (TIV), counted in millions. TIV "
                             "measures military capability, not price."),
]):
    col.markdown(f"**{title}**")
    col.caption(text)

warm_specs()  # last, so the first load draws the whole page before it
