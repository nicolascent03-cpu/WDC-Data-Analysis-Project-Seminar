# Changelog: Nicolas

What I changed in the project, on which date, and why. Newest first.

Sources: the git history of `nicolascent03-cpu` and my requests in the chat with Claude (Claude Code) while building
the Streamlit app.

- **"Why" in quotation marks:** my request from the chat, word for word.
- **"Why" without quotation marks:** taken from the commit message and the files the commit changed.
- **Not included:** Yair's commits (YairK3), except where my work builds on them.

---

## 2026-12-04 · Before the presentation: second full test (15 agents) and fixes

**What changed:** fifteen test runs checked the website again (every page, mode, year, country, group, button, Play during changes, a real browser, random clicking). None found a crash through normal use. Fixed from what they found:
- **No raw tooltips:** layers without their own tooltip (e.g. the shaded rows behind the conflict bars) showed "x0 / row / x1". Streamlit's default tooltip is now off in every chart; the real tooltips stay.
- **Play:** removing all countries while Play ran crashed Compare (fixed earlier as "fix"); changing page through the menu now stops Play instead of arriving on a page that is already playing; the World map keeps the year in range while playing.
- **"no data" instead of 0.00** in the Compare hover boxes for years without data.
- **Start:** title all white; the note that the website only shows the project moved below the hero; "Three ways to explore" removed.
- **No "copy link" anchors** on the step titles, the Findings answer numbers and the big year of the year bars.
- **Text and labels:** About FAQ (deliveries "25, 60 or all", where the number tables are, years 6 to 9 of the event study, historical states), search text no longer formatted, Findings "0.000" instead of "+0.000" and a missing word, group names without a doubled count, "1 followed country", "1 delivery", names instead of codes for Brunei and other small recipients, Soviet Union and Russia cards each only for their own years.
- **World map:** the imports bars no longer overlap.

**Why:** "before you commit, check everything with 15 agents, the presentation is today and we cant have anything break"

## 2026-12-03 · Start page: the website is a view of the project

**What changed:** a framed note at the very top of Start says that the website only shows our project: the research (cleaning, merging, regressions) is in notebooks 01 to 09, and the website reads their tables in `data/clean/` without calculating results of its own, with a link to "How the numbers are built". About now says notebooks 01 to 09 (was 01 to 08).

**Why:** "i want you to add this prominently but well and nice looking at the start of the page"

## 2026-12-03 · Full test of the website (5 test agents) and the fixes

**What changed:** five test runs went through every page, mode, year, country, group and button (several thousand runs, no crash found apart from the 182-country error fixed before). Fixed from what they found:
- **Settings kept between pages:** World map mode, speed, deliveries drawn, highlight and card, and the Compare options no longer go back to their defaults after a visit to another page.
- **Play from the last year** starts at 1950 again (it used to skip to 1951), on both pages.
- **Labels:** the 10-year window never starts before 1950 ("1950–1955", not "1941–1950"); "1950" instead of "1950–1950"; "its only delivery" instead of "all 1 deliveries"; the flows note without a wrong "(the rest have no point on the map)"; "No conflict" instead of "None"; the note for big selections says "largest arms importers" when none are followed; "1 term / 1 question" in the glossary search.
- **East Germany, South Vietnam, South Yemen:** their card in Arms build-up shows their own 10-year total (was 0).
- **Places without V-Dem data** (Greenland, Western Sahara, …) show their name in the map tooltips instead of a code.
- **Findings:** the reference year (t = −1) is shown as the reference again; clearer sentence for question 1.
- **Glossary:** "Event study" now says it compares with countries without conflict (clean controls), as on Findings.
- **Chord cards:** the import total is the sum of the suppliers listed (it came from panel.csv, which differs slightly from sipri_flows.csv in 232 country-years).

**Why:** "now send 5 agents and check that everything works no error nowhere"

## 2026-12-03 · Tasks 3, 5, 6 and 7 dropped: their features removed

**What changed:** we will not do tasks 3, 5, 6 and 7 of notebook 09, so the features that needed them are gone from the website (no longer waiting for a table):
- **World map, Arms flows:** the suppliers' river, the delivered and transfers charts, the main-supplier tint (also in the chord ring's cards) and the "Largest suppliers" list. The side panel now lists the year's 10 largest deliveries, straight from `sipri_flows.csv`. The imports chart (task 2) stays.
- **World map, Regimes:** the exporter chart.
- **Findings, question 3:** the "Who supplied the arms, 1950 to 2025" chart.
- **Countries & compare:** conflict names and sides. One row per country with its conflict years (task 8); the snapshot shows how many conflicts were active (`n_conflicts` of the panel).
- **Slide 13:** the effect for years 6–9 now reads −0.018 to −0.024, as on the website (`ADC_presentation_learned38.pptx`).

**Why:** "We wont do task 3 5 6 7"

## 2026-12-03 · The website only shows our own tables (notebook 09)

**What changed:** the app no longer computes yearly numbers itself. It reads the tables of notebook 09, and a feature whose table does not exist yet is left out until it does.
- **From our tables now:** regime counts (task 1), world imports and the largest importer (task 2), the arms build-up by regime (task 4), the runs of conflict years (task 8), and every country's 10-year arms total (`arms_10` in `reg_panel.csv`, notebook 08).
- **Left out until the table exists:**
  - the suppliers' river, the exporter chart, the delivered and transfers charts and the largest suppliers list (task 3);
  - the "Who supplied the arms, 1950 to 2025" chart on Findings (task 5);
  - conflict names on Countries & compare (task 6);
  - the main-supplier tint of the Arms flows map and in the chord cards (task 7).
- **Removed:** the chart "Countries that received major arms in 10 years" (no table of ours), and the average −0.022 on Findings, question 1. The card now shows the yearly estimates of `reg_eventstudy.csv` for years 6 to 9 as they are (−0.018 to −0.024).
- **Build-up:** with task 4, East Germany after 1990 and South Vietnam after 1975 no longer count in the 10-year totals (they have no rows in the panel then), so a few years in 1976–1999 are lower than before.
- **Fix after the push:** Streamlit Cloud kept the old `native_data.py` in memory, so the World map crashed (AttributeError). The app now loads a helper module again whenever its file changed.
- **Still done in the app:** only small steps on the selected year or countries (filter, sort, add up one year's rows for a tooltip, card or chart).

**Why:** "build everything that the website only relies on our data, remove everything else besides really small stuff"

## 2026-12-03 · The website reads only our data (no more data.json)

**What changed:** the app no longer reads `app/site/data.json` for any number.
- **Arms deliveries** (World map, Countries & compare) come from `data/clean/sipri_flows.csv` (notebook 08, Part C).
- **Conflict names and periods** (Countries & compare) come from `data/clean/ucdp_conflicts.csv` (notebook 09, task 6). Until that file exists, the card shows our conflict years from the panel as "Armed conflict", without names.
- `app/site/mapdata.json` stays, but only for the country border shapes of the map.

**Why:** "we arent allowed to have those jsons do the work"

## 2026-12-03 · Guide for the website tables (notebook 09)

**What changed:** a new guided notebook, `notebooks/09_website_tables.ipynb`. It has 8 tasks, each with hints, an empty code cell and a checkpoint, to program the tables the website computed on its own:
- regime counts, world imports with the largest importer, exports and the year's totals;
- the arms build-up by regime, supplier democracy by the recipient's regime;
- every conflict per country and year (names, sides, types);
- each country's main supplier of the last 5 years, runs of conflict years.

**Why:** the website should only show our research. An audit found that the website read its arms flows and conflict details from `app/site/data.json`, a file built for the old HTML site that does not match our pipeline (it counted Czechoslovakia for Czechia), and computed some tables itself. "create a new guidebook that covers all besides 9" (9 was a pooled estimate for years 6 to 9 in notebook 08).

## 2026-11-30 · Year line, full-size map, menu order, review fixes

**Review fixes (from a review of the slides, app and repo):**
- **Findings:**
  - The title in section 3 that looked cut off is complete.
  - The C3 interval is −0.062 to +0.053 everywhere (read from the results file).
  - One sentence explains why the regressions use 11,553 of the panel's 12,645 country-years.
  - A line with the year-7 values was added and then removed again, once the slides switched to the website's numbers.
- **Repo:**
  - `requirements.txt` lists altair, pydeck and numpy.
  - The clean-clone test passes: all notebooks and the app.

**Year bar and World map:**
- **Year line instead of the year slider** (World map and Countries & compare), drawn like the slider: hovering shows the year under the pointer, a click jumps to it, and decades are labelled below.
- **Period buttons removed** (1950–2025, Cold War, Since 1992). Their space stays empty, so the year line keeps its width.
- **Full size button on the World map:** the map fills the window, zoom is on, and the year bar stays at the bottom. Streamlit's own fullscreen view covers the year bar and cannot be changed without CSS.
- **Menu order:** Start, World map, Countries & compare, Findings, About the data. The Start page buttons follow the same order.

**Countries & compare without fading during Play:**
- **The cause:** on every Play step almost every chart on the page was drawn anew (about 35 of 39 per year with the Former Soviet Union group).
  - The year was a parameter inside each chart's spec, so every year was a new spec.
  - Converting the ten timeline charts from Altair to Vega-Lite took about 1.3 s per step, long enough for Streamlit to fade the page.
- **Fixes:**
  - The year is now a one-row dataset, and each chart's spec is converted once and reused; a step only swaps that row.
  - The Sankey of "Arms flows of these countries" has a fixed spec too, with its bands, nodes and a "No deliveries" message as data.
- **The scatter** ("Democracy vs. arms imports") has fixed specs too, one for a single country and one for a comparison:
  - The axes fit the visible points through two invisible corner points in the data, no longer through the spec.
  - The path is always 8 layers, one per decade of age.
  - The year watermark and the "none" strip are data.
- **Result:**
  - A full page run with 15 countries takes about 0.2 s instead of 1.6 s, and no element stays faded.
  - In 7 years of Play one chart was drawn anew, against about 35 per year before.
- **Less work per step on both pages:** Streamlit converted every chart's data to Arrow on every run, even data that never changes, which took 0.13 s per step locally and several times that online. A chart's fixed data is now converted once, and unchanged data reuses its bytes from the last step. A step on Countries & compare with 15 countries now takes about 0.15 s instead of 0.42 s (page run, locally).

**Why:** "this chart is still old and doesnt update clean and fades in and out" (the Arms flows card on Countries & compare).

**Trend charts on the online app:**
- **The skipping was real only online.** At 2×, the democracies chart moved 15 times in 25 years, imports 11 and exports 7. Locally it was always 25.
  - On the online server a Play step takes about 0.3 s, as long as a step at 2×. The next step cuts the last one off, so the charts at the bottom of the map card were often not sent.
  - When they were sent again, the size marker had flipped back to the size the browser still held, so the browser ignored the new data.
- **Fixes:**
  - The size marker now steps through 97 lengths instead of two.
  - No Play step is faster than 0.45 s, so the online server can finish each one.
  - Every mark of the trend charts is clipped to the plot, and the river's year line too.
  - The river's headline is only centred where it has room.
  - Locally every chart now shows every year at 2× and never changes size.

- **Play adapts to the server.**
  - The app measures how long a Play step takes, and the time per year is never shorter than 1.3 times that (at most 2 s).
  - If the steps turn out slower while playing, the interval is recalculated once.
  - Locally nothing changes. On the slower online server Play runs a little slower instead of cutting steps off.
- **warm_specs fixed:** it used the old cache keys, so every full rerun rebuilt the data of all three maps for nothing.

**Why:** "still doing it, is there no fix??".

**Trend charts without lag or squeezing:**
- **No more skipped years:** each step used to re-send and redraw every dataset of every chart, even the 1950–2025 lines that never change. Now only data whose values changed is swapped. At 2× speed every chart shows every year.
- **No more stretching:**
  - The year's values were written inside the charts. In a chart a third of the page wide they covered the bars, were cut off, or reached outside the plot, and Vega then squeezed the plot to fit them.
  - They are now written under each chart's title (e.g. "2025: 13,980 · top exporter United States"); the chart keeps the year marker and the dots.
  - The hovered year stays inside the plot.
  - The dots on 1950 and 2025 got some room at the ends.
  - Each chart now keeps one size through Play in all three modes.

**Why:** "the two on the right have mayor lags, skip a few years bc they load too slow, then the chart sometimes is stretched and pressed. fix that all".

**"All" deliveries, and a fix for the online app:**
- **Deliveries drawn on the map:** Top 25, Top 60 or **All**. "All" draws every delivery of the year that has both countries on the map, up to 459 in 2015; the badge says how many.
- **Error on Streamlit Cloud fixed** (the trend charts failed with a StreamlitAPIException):
  - Streamlit Cloud runs new code without restarting, and the store of built chart specs survived the update. It still held the trend charts from before they were clickable, without their click selection.
  - The store now starts fresh whenever world_map.py changes.

**Why:** "there is no show all option???" and the error screenshot from the online app.

**Charts in step, clickable years, exporters, any supplier:**
- **The river no longer changes size on a click.**
  - Its invisible year columns were exactly as tall as the whole chart. Streamlit's "fit" sizing then shrank the plot so they fitted, and on every redraw they stuck out again, so the plot got smaller with every click.
  - The columns and the hovered year now take the plot's own height, and the plot keeps its size.
- **Every year chart follows Play.**
  - Streamlit's browser side swaps a chart's data only when the data's "hash" changes, and that hash is the shape and byte size of the data, not its values. A new year with the same number of digits looked unchanged, so the trend charts and the year line stayed on an old year while the map moved on.
  - Each data swap now carries a small marker of alternating length, so every new year is applied.
- **All charts change year together:** the World map's charts are prepared first and then drawn one right after the other, with the year bar right after the map. All charts now change within about 30–100 ms of each other on each step.
- **Trend charts are clickable:** hovering shows the year, and a click jumps there, as on the river.
- **Exporter chart in Regimes:** major arms exported by the United States, by the Soviet Union and Russia together, and by all other suppliers, labelled with the year's largest single exporter.
- **Highlight any supplier:**
  - The box starts with "All suppliers" and lists every supplier of 1950 to 2025 (type to search, e.g. Switzerland).
  - Picking one draws all of its deliveries in the year, lit, with the year's largest deliveries dimmed behind them; the badge says how many and how much.

**Why:** "so this chart changes sizing when clicking on it to jump to a year, fix that also make all chartts like the regime and the importer chart clickable so it jumps to a year one chlicks on, also add an exporter chart. and all charts ticks dont happen consistently at the same time" and "why does highlight supplier doesnt give option to show any country? make it so theres the show all first of all, and if i type switzerland eg it changes to the all map and then turns on only switzerland".

**Clearer pages, more charts:**
- **World map:**
  - The row of yearly numbers under the river became two small charts over 1950 to 2025 per mode, with the year marked and its values written at the mark:
    - Regimes: democracies vs. autocracies, and major arms imported with the largest importer.
    - Arms flows: arms delivered with the top supplier, and transfers with the top recipient.
    - Arms build-up: where the arms of 10 years went, and how many countries received them.
  - The conflict counts moved into the header of the regime bars.
  - The main-finding card at the bottom became a one-line link to Findings.
- **Findings:**
  - The long caption became one line of short facts, with the explanation in its ⓘ.
  - Each question has one "Details" fold-out with tabs (Model, Numbers, Each term separately, What notebook 08 concludes) instead of up to three fold-outs.
  - The event study and the question 2 chart are shorter.
  - In question 3 the supplier chart has the height of the regression and a y-axis title.
- **About the data:**
  - The "Main finding" box is gone; a link to Findings replaces it.
  - Pipeline and Caveats sit side by side.
  - The glossary shows the terms as cards in two columns.
  - The FAQ uses the full width in two columns, starting with "What results mean".
- **Tested in the browser:** every page and mode. No chart is redrawn during Play, and nothing fades.

**Why:** "what more fixes can be done to archieve goal of: clearer more space more charts when sometimes theres like only numbers changing over the years [...] and generally the findings and glossary and faq page can be cleaner and more legible as well" and "Yes, start it".

**Consistency check before the presentation** (slides, website, data, notebooks and git compared):
- **About the data:**
  - The pipeline said "31 SIPRI names matched by hand". Notebook 01 found 31 unmatched names, matched 25 by hand and left 6 out; it now says so.
  - A new caveat: Palestine, Czechoslovakia, Biafra, Katanga, Tonga and Western Sahara are left out of SIPRI, because matching them to today's countries is beyond our expertise. So Czechia shows no arms imports before 1993.
- **Glossary:** removed "Placeholder numbers" (all results are final) and "Cold War / since 1992" (the period buttons are gone).
- **FAQ:** "year slider" became "year line".
- **Two slide fixes went to the slides session:** "million TIV" on slide 13, and "7 merges in under two hours" on slide 10.

**Why:** "the timeline play bar should also be always at the bottom in full sized map view", "make compare below world map and findings under compare for a better structure", "there still no year show hover when hovering over the play bar red year line to help make the user jump to a specific year" and "remove the period pre defined buttons but dont stretch the play bar further just leave that space blank".

## 2026-11-29 · Zoom inside the World map, in fullscreen

**What changed:**
- **Zoom in all three map modes** (Regimes, Arms flows, Arms build-up): open the map in fullscreen (the button at the top right of the map), then scroll to zoom, drag to move, double-click to see the whole world again.
  - On the page itself the wheel still scrolls the page and the map always shows the whole world.
  - Built in Vega-Lite itself, so no new HTML or JavaScript.
- **Removed the "Zoom" button and its window** (the deck.gl map in a dialog). Two reasons: zooming did not work there, and the window stayed open when you pressed Back in the browser.
- **Back button:** with the map in Streamlit's fullscreen, Back now goes to the previous page and the fullscreen closes with it. Tested from the Start and Countries & compare pages.

**Why:** "im not able to zoom in on any of the three maps inside the map, only on the page itself. i want that active once you go fullscreen mod" and "zoom doesnt work on any map and back goes back in the background but doesnt close the full screen map".

**Later the same day: no more fade when the map loads**
- **The fade had two causes.** Both are fixed with no new HTML or CSS:
  - **Charts drawn anew:** the map, the side bars and the river were built as a new chart on every year step. Their spec changed with the year, through a year in the screen-reader label, a year in a text, a scale maximum, or Altair's generated data names. A new chart is blank for a moment and then drawn. Now every spec stays the same from year to year and only its data changes, so Streamlit keeps the chart and swaps the data.
  - **Streamlit's stale fade:** during a rerun Streamlit fades everything not yet redrawn, starting after 0.5 s. Some runs took up to 1.3 s (a year not seen before, or the first switch to a mode).
- **Faster runs:**
  - Each chart's spec is built once and reused (`steady()`).
  - The map's data per country and the arcs are computed in one step instead of one per country.
  - The other modes' specs are prepared after the first page load.
  - A rerun now takes about 0.1–0.3 s.
- **Tested in the browser:** Play in all three modes, every mode switch, the Amount/Share switch, clicks on a country, the river and the build-up list, the hover outline and zoom. No chart is drawn anew during Play, and nothing stays faded long enough to show.

**Why:** "theres like a fade in after every load of the map, i still consider this annoying flickering and it has to go away!!!!"

## 2026-11-28 · App on Yair's finished notebook 08, ready to deploy

**What changed:**
- **Pulled Yair's finished notebook 08** (Parts 0, A and C done), with the real result files: `reg_results.csv` (A1 and C3), `reg_suppliers.csv` and `sipri_flows.csv`. All results in the app are now real, and no placeholder warning shows.
- **Findings:**
  - shows the notebook's Part C interpretation under "Who supplied the arms (C)";
  - notes that Parts B and D (optional) were not done.
- **FAQ:** the question about placeholder numbers is now "Are the results on the Findings page final?".
- **Removed `tools/export_reg_a1.py`.** The notebook now writes `reg_results.csv` itself and says not to run the script any more. Running it would have overwritten the real file with A1 only.
- **`requirements.txt`:** `streamlit>=1.66` instead of `>=1.50`. The app uses features of recent Streamlit, such as the year bar pinned to the bottom, and Streamlit Cloud installs from this file.

**Why:** "how to run it on streamlit cloud", "is the newest version the one in github?" and "Yes, do all three" (pull Yair's results, check the app with them, then push).

**Later the same day:**
- **Final wording:**
  - The app no longer calls itself a prototype or the results preliminary.
  - The README findings lead with the event-study result, with no high vs low importer split.
  - The README points to the final app files.
  - Why: "what is there still to do to finish the website so the presentaion and document can be written" and "fix all".
- **Default size:** the whole app now looks at 100% the way it looked at 67% browser zoom.
  - The base font is 11 px instead of 16, with headings, numbers and corner radii scaled the same way.
  - All text inside the charts and the chord ring is scaled to 70%.
  - The year bars wrap again on narrow screens instead of squeezing the slider.
  - Why: "when i run it now its so small and i resize to 67% for a nice view, change that to default sizing"
- **Less text everywhere:**
  - Each card keeps its title and one short takeaway.
  - How to read a chart and the method moved into the ⓘ tooltip next to the title.
  - The notebook's long interpretations are folded into "What notebook 08 concludes".
  - Captions on Countries & compare, the World map card, About and Limits were shortened.
  - Why: "i think many parts mostly text based stuff is way to busy and not easy to look at"
- **Findings rebuilt around the three research questions:**
  - Three answer cards at the top, computed from the result files:
    - democracy −0.022 after 6–9 years (clear);
    - arms imports +0.011 (not clear);
    - suppliers −0.005 (not clear).
  - A sample line: 281 onsets, 182 countries, 11,553 country-years.
  - Then 1 · event study, 2 · arms imports (A1), 3 · suppliers (C3 with the suppliers-over-time chart), and Limits.
  - Each question has a "What we estimate" section with its regression equation.
  - The duplicate "two terms" charts moved into an expander, and "Checks and splits" is gone.
  - Why: "is this currently the strongest version of findings? if not, what is missing or redundant? should we show what we are regressing?" and "Yes, both".
- **FAQ:**
  - Updated the answers on dark-grey countries, how to compare countries, and what Findings shows.
  - New questions on "not clearly different from zero", why compare with countries without a conflict, why standard deviations, and how to read the event-study chart.
  - Why: "what about the faq page?"
- **Full test run and less flicker:**
  - Every page, Play in every mode, mode switches, page switches and the main controls were measured in the browser: charts drawn anew, the page dimming while Streamlit reruns, and console errors.
  - The fixed map geometry (country outlines, conflict stripes, the land of the compare page's arms-flows map) is now served once as static files (`app/static/`, `server.enableStaticServing`) instead of being sent again on every Play step and every click.
  - Data sent per run:
    - World map: 0.44 to 0.12 MB;
    - compare with one country: 1.35 to 0.25 MB;
    - compare with G7: 2.07 to 0.96 MB.
  - Switching map modes and the automatic stop at the end of Play no longer dim the page.
  - The duplicate "no data" note in Regimes mode was removed.
  - Why: "run it all through and tell me how to remove all flickering if possible and other issues"
- **Hover outline on the World map no longer flickers:**
  - **Cause:** the outline layer is drawn with a transparent fill, so it lies over the whole hovered country. The country layer then reported "pointer left", the outline disappeared, the country was under the pointer again, and the outline came back, over and over. Stripes, dots and bubbles had the same effect.
  - **Fix:** the outline has no fill at all, so the pointer passes through it to the country. Stripes, dots, bubbles and bubble labels each have their own hover selection, and the outline shows the country of any of them, written out with `empty: false` on each.
  - **A first attempt went wrong:** combining the selections with `|` dropped `empty: false`, and every country was outlined all the time. Reported as "now all countries are alight always, before it was just on hover".
  - **Checked frame by frame in the browser, counting outlined countries:**
    - none with the pointer off the map;
    - exactly one while on a country, steady across striped Russia;
    - a direct switch from country to country across borders;
    - the tooltip shows the hovered country;
    - Play rebuilds no charts.
  - Why: "hovering over countries on the map still flickers the outline, you didnt check thoroughly enough" and "now all countries are alight always, before it was just on hover"

## 2026-11-25 · Real regression results, no more high vs low importers

**Commit `d7e07d6`:** Findings shows the real Part A results of notebook 08.

**What changed:**
- The main finding is regression A1:
  - It explains the change in the democracy index 1 to 10 years after a conflict onset by the onset and by onset × arms imports.
  - Arms imports are the mean of the 5 years before onset, standardised.
- `tools/export_reg_a1.py` (new) saves the A1 results as `data/clean/reg_results.csv`:
  - It runs the notebook's own code, cell for cell: cells 3 to 10, 15 and 17.
  - It also saves the 95% interval of b1 + b2, from the covariance.
  - The notebook itself only writes this file in Part G, which is not done yet.
- The event study is the stacked event study A3, from the notebook's own file `data/clean/reg_eventstudy.csv`, all onsets only.
- The notebook's written interpretations of A1 and A3 appear under each result as "What it means". The sentence comparing high and low importers is left out.
- The placeholder warning names only the parts that are still placeholders (who supplied the arms, Part C). About and the FAQ say the same.
- Every mention of a high vs low importer split is removed from the app, including the unused event-study groups and the old comparison loader.
- `linearmodels` is installed in the environment. It was already in `requirements.txt`.

**Why:** "new push, include all new findings points and tell me what you used. and as i said before no more high vs low importer". Before this, I had pulled Yair's commits that finish Part A of notebook 08: `f65883f`, `6045ec7` and `dd74af3`.

## 2026-11-25 · Arms flows map size, logo, menu, page switching

**Commit `cc8ee56`:**
- **Arms flows map:** now the same size as in the other two modes, with the 10 largest suppliers beside it and the chord ring in its own row below.
  - Why: "arms flow is smaller now"
- **Logo and menu:**
  - The logo is on two lines, so the name reads larger.
  - The base font is 16 px instead of 15, so the sidebar menu is larger.
  - Why: "the title and tabs can be more prominent"
- **Year bars:** both stay on one line (the slider shrinks instead).
- **World map legend:** a sans-serif fallback, because it showed in a serif font.
- **Compare scatter, followed countries:** the "Follow" list is kept when you switch pages. Streamlit deleted the widget's value on another page, so the scatter came back with no paths and no labels.
  - Why: "sometimes go back and forth in tabs and reload and a graphic doesnt load even after waiting"

## 2026-11-25 · World map like the HTML, but bigger

**Commit `8fd8b6f`:**
- **One map for all three modes:**
  - The same map, projection and size in Regimes, Arms flows and Arms build-up.
  - Its height follows its width, so it is larger than in the HTML version.
  - The side panel sits beside the map, and the river of time runs at full width below.
  - Why: "why cant in world map all maps of the three settings show the same kind of map and not like 3 different maps tht all look different and have different sizing etc???" and "why are our main maps so small? in the html they were so much bigger and prominent".
- **Main finding card:** now regression A1.
- **Hover:** cheaper. Only the hovered country's outline is redrawn, not the whole map.
  - Why: "when hovering over the maps the popup is still very laggy when you hover over a country and the data changes, fix that"
- **Year bar:** "Year", the large year number and "Period", as in the HTML.

## 2026-11-25 · Closer to the HTML version

**Commit `5fe1fe6`:**
- **Main finding:** regression A1 replaces the high vs low importer comparison (split at the median).
  - Why: "our low vs high importer seperation is still [not valid] and depends on an arbitrary border weve set, replace that with the regression and our main finding will be the regression"
- **Menu:**
  - The page menu moved from the top bar into the sidebar.
  - The menu no longer jumps sideways between pages.
  - Glossary & FAQ is a tab inside About the data.
  - Why: "these move depending on which menu were in i dont liek that" and "put glossary faq into the about the data tab so the menu side left isnt redundant and is the primary one".
- **Logo and search:** the ADC logo of the HTML and a "Search a country" box in the sidebar.
- **Countries & compare:** rebuilt in the order and layout of the HTML version.
- **Glossary and FAQ:**
  - The glossary is one calm reading column.
  - The FAQ is themed cards with short answers.
  - Why: "the glossary is still super ugly and not readable well its all cluttered" and "the faq is so lame and unreadable wall of text its horrible".
- **Theme:** the heading sizes, number size, link colour and country colours of the HTML. Start and Findings no longer use Plotly.
- **Start page:** the preview map fills its card.
- **About:** the cards are in two columns as in the HTML. The onset definition is corrected to "after two years without conflict", as in notebooks 06 and 08.
- **Why for this whole round:** "the html is still miles better, fix everything possible in streamlit" and "compare everything against the html".
  - I also asked for two control agents that compare the Streamlit app against the HTML: "run 2 control agents: everything that was in the html with the whole look and feel should be tried and tested to be made in streamlit".

## 2026-11-25 · Compare page fixes, Play bar at the bottom

**Commit `3e15782`:**
- **Regime chart:** no longer empty for a single country. The legend had taken all of its height.
  - Why: "why is this empty??"
- **Compare scatter, whole path:** when paused, the scatter shows each followed country's whole path. Older years are fainter, and newer stretches are drawn on top so overlapping parts stay readable.
  - Why: "there should be the case that under like pause or another view it shows the whole snake and like fade from old to new so the older the less visible while still visible with layers being easily readable even when its like back and forth over each other"
- **Play bar:** Play, speed, year slider and period are pinned to the bottom of the screen with `st.bottom`.
  - Why: "no possibility to make the play button fixed at the bottom of the users screen?"
- **FAQ:** themed cards.

**Commit `5f4076f`:**
- **Compare scatter:** it was blank. Numbers in a format Vega could not read (`np.float64(...)`) had got into its axis labels.
  - Why: "push then check again" (the check found it)

## 2026-11-25 · Smooth Play without flicker

**Commit `ba1e8e9`:**
- **Charts:** all charts that change with the year on World map and Countries & compare are now Altair. Only the year moves, so Play no longer rebuilds them.
- **Year controls:** the compare page has its year controls in the page instead of the sidebar.
- **Why:** "anywhere else where we can increase fluidity with streamlit?" and "Yes, do 1–3".

**Commit `d986871`:**
- **Compare scatter:** "Democracy vs. arms imports" is now Altair, so it no longer flickers when the year changes.
- **Why:** "is there no ingenous solution to fix the democracy vs arms import graphic not flickering as much, so like something below loads once and assets load above it so it flickers less"

## 2026-11-25 · Glossary redesign, faster compare

**Commit `c1df0b2`:**
- **Glossary:** in tabs, with a regime scale and a conflict ladder.
  - Why: "fix the glossary and faq page its horrendous looking"
- **Big selections in compare:** much faster (from about 2 minutes to about 1.5 seconds for all countries), with a loading bar. New "All countries" preset.
  - Why: "for many countries add a bar load overlay like for all countries it loads forever and lags and bugs"
- **Polish:** small changes on Start and the World map.

## 2026-11-24 · Glossary & FAQ page, conflict counts

**Commit `465c8e9`:**
- **Glossary & FAQ page:** new. It defines political regimes, conflict types and arms terms, and has a FAQ.
  - Why: "glossary about definitions on political regimes, war types etc and faq"
- **River headline:** in Regimes mode it shows both counts: countries in armed conflict, and countries at war.
  - Why: "put of them in war over this or if we have more than one definiton both"
- **Compare and Findings:** made closer to the HTML version.
  - Why: "run two agents so we get clean ui and ux and maybe something is missing when it was translated to streamlit or not working fully and correct that, never add html we cant use more of it"

## 2026-11-24 · Native Streamlit version of the website

**Commit `070b8be`:**
- **The app:** a native Streamlit app (`app/native_app.py` with pages in `app/native_pages/`). It has the same pages as the HTML website: Start, World map, Findings, Countries & compare, About the data.
- **HTML:** none on the pages themselves.
  - Two small custom components draw what Streamlit cannot: the chord ring, and the regime map with striped conflict countries.
  - Rule from then on: "never add html we cant use more of it".
- **Why:** the HTML website inside Streamlit was not allowed ("they dont want us to use html").

**Commit `be09916`:** progress PDF and preview settings (local files).

## 2026-11-24 · HTML website and notebook 08

These commits come before the Streamlit rebuild. The reasons are taken from the commit messages.

- **`edd4172`, `bf0ca7b`:** the ADC website as one HTML page shown in Streamlit (`app/adc_app.py`, `app/site/`), with its data export and map reprojection tools. The regression guide for Yair was added too.
- **`eebc88e`:** the same year bar on World map and Countries & compare: Play, speed, slider, period.
- **`7ab64ca`:** World map selection tray, zoom (+, −, Fit, pinch) and pan.
- **`440d0db`:** the guided notebook `08_regressions.ipynb`, with tasks and checkpoints and empty code cells for Yair.
- **`ea55ab3`:** the Findings page and the supplier views, with placeholder results (`data/demo/`) until notebook 08 is done.
- **`6c2b67e`, `eb95dc9`, `33d82cc`:**
  - layout fixes for the conflict and supplier lists;
  - messages when there is no data;
  - ticking countries to follow them in the scatter;
  - a country card and a richer tooltip on Arms flows.
- **`5d41d6e`:** website data (`adc_data.json`) and preview settings.

## 2026-11-16 to 2026-11-18 · First app tries

- **`23d3a50` (2026-11-16):** test website (`app/try_streamlit_nicolas.py`).
- **`c95bf5b`, `9837e82` (2026-11-17):** removed a duplicate build file that had been saved with the command in its name.
- **`f50e9cf` (2026-11-17):** `requirements.txt` updated.
- **`f8257d5`, `cdf7111`, `86e29b6` (2026-11-17 and 18):** worked through the app guide notebook (`app_guide_nicolas.ipynb`, up to task 6) and copied the result into `app/build_nicolas.py`.
- **`56e4d58` (2026-11-17):** build checker (`tools/check_build.py`) to test the app build.
- **`ae93574` (2026-11-17):** AI log update.
- **`639a7d7` (2026-11-18):** sandbox test.

## 2026-11-12 to 2026-11-14 · Merge, analysis and a first Streamlit start

- **`54e992e` (2026-11-12):** sandbox check.
- **`1b21373`, `a5c80c8` (2026-11-13):** copied the code out of the sandboxes into the main notebooks (02 UCDP, 03 V-Dem, 07 charts) and into `app/panels_conflict.py`.
- **`d8a0005` (2026-11-13):** notebook 07 charts.
- **`9c0f46c` (2026-11-14):** a basic start in Streamlit (`app/streamlit_app.py`) and the Streamlit skill, plus the first `panel.csv`.
- **`a0accf7`, `7172632` (2026-11-14):** worked on the merge (05) and the analysis (06), including the event files `event.csv` and `event_time.csv`, plus CONVENTIONS and the AI log.
- **`4d0b958`, `b5b4a64` (2026-11-14):** checked an overlap in the merge, then used Yair's version of 05.
- **`409e0db`, `f34c50b` (2026-11-14):** Yair's sandbox and the 06 analysis notebook.

## 2026-11-02 to 2026-11-12 · Data cleaning

- **`1d9fe1a` (2026-11-02):** added the raw UCDP (v26.1) and SIPRI (trade register) files.
- **`c5338de`, `5d15413`, `746c4e7`, `342dfa1` (2026-11-02):** sandbox progress through parts A and B. This made the V-Dem tables `vdem.csv` and `vdem_regime_spans.csv`, with notes in the AI log.
- **`0526c47`, `d2bbb2b` (2026-11-04 and 05):** the crosswalk notebook (01), making `crosswalk_gw.csv` and `crosswalk_sipri.csv`, to join the three sources on one country code.
- **`7eca524`, `e4e9c7a` (2026-11-05):** UCDP country-years and spans (`ucdp_cy.csv`, `ucdp_spans.csv`), descriptives, up to D2 in the sandbox.
- **`f430b54` (2026-11-12):** finished my sandbox and the crosswalk notebook.

## 2026-10-27 to 2026-10-28 · Project setup

- **`77d800a` to `ef98da4` (2026-10-27):**
  - created the repository and its folder structure (`app/`, `data/raw/`, `data/clean/`, `docs/`, `notebooks/`);
  - uploaded README, CONVENTIONS, AI log, requirements, the build guide, the daily routine guide, the notebooks 00 to 07, the sandboxes and the first app files.
- **`dd613a1` (2026-10-28):** rewrote the code to fit our skills and what was covered in the lectures.
- **`49ef866`, `52c8522` (2026-10-28):** edited `.gitignore` (local V-Dem raw file, environment, secrets) and updated the AI log.
