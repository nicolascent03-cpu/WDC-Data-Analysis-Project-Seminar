"""The year line of the year bars (World map, Countries & compare).

Drawn like Streamlit's slider (accent colour up to the year, grey after it, a round thumb on the year), with what the
slider cannot do: hovering shows the year under the pointer, and a click jumps to that year. Only the years of the
chosen period can be picked; the rest of 1950 to 2025 stays visible in a darker grey.

The chart is a Vega-Lite spec built once and reused: from year to year only its two small datasets change, so
Streamlit keeps the chart and swaps the data (no redraw while playing).
"""

import altair as alt
import streamlit as st

Y0, Y1 = 1950, 2025
ACCENT, INK, INK2, MUTED, LINE = "#e48461", "#f0efec", "#c3c2b7", "#959086", "#2c2c2a"
PERIOD_GREY = "#55534d"
FONT = "IBM Plex Sans, sans-serif"
MONO = "IBM Plex Mono, ui-monospace, monospace"
H = 46          # chart height in px: hovered year on top, the line in the middle, decade labels below
LINE_Y = 24     # the line
PICK = "yl_pick"


@st.cache_resource
def _spec():
    xs = alt.Scale(domain=[Y0 - 0.5, Y1 + 0.5], nice=False, zero=False)
    state = alt.Chart(alt.NamedData("yl_state"))
    years = alt.Chart(alt.NamedData("yl_years"))
    on_line = alt.value(LINE_Y)

    def rule(x, x2, colour, width=4):
        return state.mark_rule(color=colour, strokeWidth=width, strokeCap="round").encode(
            x=alt.X(f"{x}:Q", scale=xs, axis=None), x2=f"{x2}:Q", y=on_line)

    whole = rule("lo", "hi", LINE)              # 1950 to 2025
    period = rule("p0", "p1", PERIOD_GREY)      # the years that can be picked
    done = rule("p0", "y", ACCENT)              # up to the year shown, as the filled part of a slider
    thumb = state.mark_circle(color=ACCENT, size=150, opacity=1, stroke="#111110", strokeWidth=1.5).encode(
        x=alt.X("y:Q", scale=xs), y=on_line)
    decades = years.transform_filter("datum.year % 10 == 0").mark_text(
        color=MUTED, fontSize=8.4, font=MONO, baseline="bottom").encode(
        x=alt.X("year:Q", scale=xs), y=alt.value(H), text=alt.Text("year:Q", format="d"))

    hover = alt.selection_point(name="yl_hover", fields=["year"], on="pointerover", clear="pointerout", empty=False)
    # "cur" is the year shown, so a click on the year picked before (and since left by Play) counts as a new pick
    pick = alt.selection_point(name=PICK, fields=["year", "cur"], on="click", empty=False, clear=False)
    hovered = {"param": "yl_hover", "empty": False}
    hover_rule = years.transform_filter(hovered).mark_rule(color=INK2, strokeWidth=1.5).encode(
        x=alt.X("year:Q", scale=xs), y=alt.value(LINE_Y - 9), y2=alt.value(LINE_Y + 9))
    hover_year = years.transform_filter(hovered).mark_text(
        color=INK, fontSize=10.5, fontWeight="bold", font=MONO, baseline="top").encode(
        x=alt.X("year:Q", scale=xs), y=alt.value(0), text=alt.Text("year:Q", format="d"))
    # one invisible column per year of the period: the pointer finds the nearest year anywhere in the bar's height
    cols = (years.transform_filter("datum.inp").mark_rect(opacity=0.001, cursor="pointer")
            .encode(x=alt.X("x0:Q", scale=xs), x2="x1:Q", y=alt.value(0), y2=alt.value(H),
                    tooltip=alt.value(None))  # the year is written above the line; no tooltip box
            .add_params(hover, pick))
    chart = (alt.layer(whole, period, done, decades, hover_rule, cols, thumb, hover_year)
             .properties(height=H, padding={"left": 8, "right": 8, "top": 0, "bottom": 0})
             .configure_view(stroke=None).configure(background="transparent", font=FONT).configure_mark(tooltip=False))
    return chart.to_dict()


def year_line(key, y, p0, p1, on_pick):
    """Draw the year line for year `y` in the period p0 to p1. A click calls `on_pick(year)`."""
    spec = dict(_spec())
    # a marker field whose length steps through 97 lengths: Streamlit's browser side swaps the data only when its
    # size changes (its data "hash" is made of shape and byte size, not values), so without it the line stayed on the
    # old year; a counter rather than two lengths, because a Play step cut off by the next one never reached the browser
    flag = f"_yl_count_{key}"
    count = st.session_state[flag] = st.session_state.get(flag, -1) + 1
    pad = "x" * (8 * (count % 97))
    spec["datasets"] = {
        "yl_state": [{"lo": Y0, "hi": Y1, "p0": p0, "p1": p1, "y": y, "_size": pad}],
        "yl_years": [{"year": t, "x0": t - 0.5, "x1": t + 0.5, "inp": p0 <= t <= p1, "cur": y,
                      "_size": pad if t == Y0 else ""} for t in range(Y0, Y1 + 1)],
    }

    def picked():
        pts = ((st.session_state[key].get("selection") or {}).get(PICK)) or []
        if pts and pts[0].get("year") is not None:
            on_pick(min(max(int(round(pts[0]["year"])), p0), p1))

    st.vega_lite_chart(spec, key=key, on_select=picked, selection_mode=PICK, width="stretch",
                       alt=f"Year line, {Y0} to {Y1}. Hover to see a year, click to jump to it.")
