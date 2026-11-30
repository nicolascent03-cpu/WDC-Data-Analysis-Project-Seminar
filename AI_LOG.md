# AI log

We used AI (Claude) as a tutor. This file records honestly what it did and what we did ourselves.
Add a line every time you use AI for the project, in your own words, on the same day.

## What AI prepared before we started coding

- Help choosing the research question and the three datasets
- The project plan, the timeline and the work split
- The repo structure, `CONVENTIONS.md` and this log
- The guided notebooks: task descriptions, hints (some with short code fragments), the setup and data-loading cells, and the checkpoint tests. All other code cells were empty and are written by us.
- The Streamlit practice exercises (`try_streamlit_*.py`) and the list of steps for the app (comments only, no code)
- `docs/build_guide.md` and `docs/process_guide_daily_routine.pdf`
- A review of the notebooks for feasibility and difficulty

## What we did ourselves

- All analysis and app code (everything except the setup, loading and checkpoint cells listed above)
- All decisions in the decisions log (`CONVENTIONS.md`)
- The analysis, the findings and their interpretation
- Slides and presentation
- The final report (written without AI)

## Log

| Date | Who | Notebook / step | What we asked | What we learned or changed |
| --- | --- | --- | --- | --- |
| 27.10.2026 | Both | Planning | Project plan, repo structure, guided notebooks | We chose the research question and the datasets with AI help; AI turned the plan into tasks |
| 27.10.2026 | Both | Repo review | Review of notebooks, app files and guides (two rounds) | Fixed run order, owners, file names and checkpoints |
| 27.10.2026 | Nicolas | Sandboxes | Sandboxes were too hard; rebuilt with worked examples using only lecture tools (weeks 2 to 5), charts in matplotlib | Each task now starts with an explanation and an example; we write the project code ourselves |
| 27.10.2026 | Both | Final check | Switch of all charts to matplotlib, world map removed, third review of notebooks, app and guides | Fixed wording, names and two checkpoints |
| 24.11.2026 | Nicolas | Website (app/) | AI (Claude Code) built the interactive website: app/adc_app.py, app/site/ (HTML/JS, flows.js, Equal Earth map), the tools in tools/ (build, export, reprojection, smoke test), docs/adc_app.md and docs/mockups/ | The visualisation/website part is AI-built ("vibecoded"), directed by Nicolas; the figures it shows come from our own data pipeline (notebooks 01 to 06) |
| 24.11.2026 | Nicolas | Regressions (08) | AI wrote a guided task sheet for the regressions: docs/regression_guide_yair.pdf, and the guided notebook notebooks/08_regressions.ipynb (task texts, setup and loading cells, checkpoints; all model code cells empty) | Yair runs the models and is responsible for the regression code and interpretation|
| 24.11.2026 | Nicolas | Native Streamlit app | AI (Claude Code) rebuilt the website as a native Streamlit app: app/native_app.py, app/native_pages/ (Start, World map, Findings, Countries & compare, About), app/native_data.py, app/native_results.py, and two small custom components in app/native_components/ (chord ring with country card, regimes map with striped conflict countries), plus the theme in .streamlit/config.toml | Same split as the HTML version: the website is AI-built under Nicolas's direction; the regression analysis stays Yair's |
|  |  |  |  |  |


#What we had to drop: # Dropped 1 row: Turkmenistan 1990 had missing democracy_index and regime_type. Not accounted for




#Nicolas Notes
#02.11.2026: So far using AI mostly for comprehension in the tasks and general fixing of what i wrote. the task guide is very loose and then i like create a dataframe and not a list or something and forget brackets/add them when they arent needed in like a print function with like .shape(). ai tells me shape is stored as a tuple. what??? but now head needs the brackets. its very confusing. also used claude code desktop to help me navigate the huge vdem file and understanding quickly what each column we work with are about.
#02.11.2026: I sometimes have the right approach but miss certain crucial things. i need ai in ask mode to help me guide through the task, because im given the structure but i dont understand what to put inside/what the task wants from me and why. but sometimes i also hit it right the first time. On things i write badly or have errors in, i ask how to fix my version and not copy the version ai gives me back as the correct working one that may be shorter and more concisely written.
#04.11.2026: The coding is getting increasingly complex, I had claude write the instructions too loosely and need increasingly more aid by the copilot in helping me code what i want to do the further i go. its not like theyre hard tasks, its just not giving me enough structure to figure it out myself. and even after lots of work with aid, i need help fixing errors which i dont know how to fix myself.
#05.11.2026: finished crosswalks notebook
#12.11.2026: Continuation on part D.
#13.11.2026: Copied code out of the sandbox into the other files, then started already on some streamlit with a basic page and a country selector so far. Next is

#14.11.2026: continued on merge and analysis notebooks, checking onset wars and sorting all countries conflicts with t = 0 so they can be compared for democracy and import amount. sorted importers into two groups: high and low importers

#16.11.2026: ai built a working Streamlit version from the mockup we did earlier. then decided on an additional notebook for both of us to learn a bit how to code the website framework in streamlit

#17.11.2026: Before, I had vibecoded a nice working website in streamlit, now I had it create another jupiter notebook to help us try ourselves at the task of writing the code for the website, so now weve got app guide ipynb, where we both work and try to write the parts that make up the website. Started with mine, progress up to task 4.


#24.11.2026: decided ill take care of the website with ai help, yair will take on the regression so we have our actual findings clean even if they arent very meaningful results. 

#25.11.2026: removed the high vs low importer arbitrary split that made no sense. 

#28.11.2026: moved the website prototype to streamlit cloud, easier to always see the progress than having it run locally in the browser. used way more ai than anticipated, but ai was crucial to have a website that was able to portrait our data in a nice way since our first approach showed us our limitations in not only mathplotlib but in streamlit in genereal

#29.11.2026: more fixes to the website, total hours: Day	Hours
24.11	5.8 h
25.11	3.4 h
28.11	3.0 h
29.11	1.5 h


| Date | Type | Area | What I asked for, found or decided | What Claude did |
| --- | --- | --- | --- | --- |
| 15.10.2026 | Request | Design | Had first page mockups made, to decide what the website should show and how it should look | Made HTML mockups and 10 Streamlit page mockups (claude.ai) |
| 13.11.2026 | Own work | Streamlit | Wrote a first basic Streamlit page with a country selector; it came up blank on localhost, so I had to find out why | — |
| 14.11.2026 | Own work | Streamlit | Committed the basic start in Streamlit together with the first `panel.csv` | — (`9c0f46c`, `app/streamlit_app.py`) |
| 14.11.2026 | Request | Design | Looked for the right mockup for the country compare page, to have a target design | Found the earlier Streamlit project mockup again (claude.ai) |
| 16.11.2026 | Request | Streamlit | Wanted to see what a finished app could look like | Built a test website in Streamlit (`23d3a50`, `app/try_streamlit_nicolas.py`) |
| 17.11.2026 | Decision | App guide | Decided we should first try to write the app ourselves | Wrote the guided app notebook with tasks for each part of the website, code cells empty (`f8257d5`) |
| 17.11.2026 | Request | App guide | Wanted a way to test whether our own app build runs | Wrote the build checker `tools/check_build.py` (`56e4d58`) |
| 18.11.2026 | Own work | App guide | Worked through the app guide up to task 6 and copied my code into `app/build_nicolas.py` | — (`86e29b6`) |
| 24.11.2026 | Request | HTML site | Gave Claude the "Conflict, Arms and Democracy" HTML page: rebuild it for our project, title "Arms, Democracy and Conflict (ADC)" | Rebuilt the HTML website on our data and showed it inside Streamlit (`app/adc_app.py`, `app/site/`); wrote the tools that export our data to the website and reproject the map (`edd4172`) |
| 24.11.2026 | Request | HTML site | Remove the Play button from the country timeline, but keep it on the first page | Removed it from the timeline, kept it on the start page (`bf0ca7b`) |
| 24.11.2026 | Request | Start page | Straight title; the map should not start playing by itself but show a proper start screen first | Straightened the title and added a start screen; the map waits for Play (`bf0ca7b`) |
| 24.11.2026 | Request | Compare | Regime type under the first comparison, democracy index lines overlapping, one conflicts table and one suppliers table per country, labelled with the country | Rebuilt the compare page in that order, with a labelled conflicts table and suppliers table for each country (`bf0ca7b`) |
| 24.11.2026 | Request | Compare | Compare many more countries, with ready-made groups such as Soviet Union, Europe, EU, Latin America and North America | Allowed many countries at once and added preset groups (`bf0ca7b`) |
| 24.11.2026 | Request | Layout | A "theatre mode" button that makes all charts bigger without going full screen | Added theatre mode for all charts (`bf0ca7b`) |
| 24.11.2026 | Request | Layout | Cleaner UI with better spacing that makes sense for any user; decide where the animation goes | Ran three review agents, cleaned up spacing and placed the animation (`bf0ca7b`) |
| 24.11.2026 | Request | Animations | Asked for 10 kinds of animation, then mockups of all 10, so I could choose | Wrote the 10 ideas and built mockups of all 10 (`docs/mockups/`) |
| 24.11.2026 | Decision | Animations | Chose the chord diagram and the river over time (always next to the main map), the bubble map (option 3), and arms-flow lines 3, 5 and 7 because they are slow, calm and less busy | Combined my picks into the website and made the flow lines slow and calm (`bf0ca7b`) |
| 24.11.2026 | Request | Animations | TIV military build-up animated smoothly over the years | Made a mockup, then built the "Arms build-up" map mode (`bf0ca7b`) |
| 24.11.2026 | Found | World map | The bubbles moved around too much and sat where the countries are not in reality | Placed each bubble on its country's real position (`bf0ca7b`) |
| 24.11.2026 | Decision | World map | Chose the newer Equal Earth projection instead of the old one | Reprojected the map to Equal Earth with a reprojection tool (`bf0ca7b`) |
| 24.11.2026 | Found | Layout | Text got selected by accident; the Arms flows and Regimes buttons changed the layout drastically; the main finding still said "test run" | Blocked accidental text selection and gave every mode the same layout (`bf0ca7b`) |
| 24.11.2026 | Found | Charts | The regime bars needed thin lines between them, to see which name belongs to which bar | Added thin separators between the bars (`bf0ca7b`) |
| 24.11.2026 | Found | Layout | A box was cut off and could be moved | Fixed the box in place so it shows everything (`bf0ca7b`) |
| 24.11.2026 | Request | Controls | The year slider at the bottom of the page | Moved the year slider to the bottom (`bf0ca7b`) |
| 24.11.2026 | Request | Compare | A button that opens all armed-conflict lists at once | Added an "open all" button for the conflict lists (`bf0ca7b`) |
| 24.11.2026 | Found | Charts | Missing: one clear chart that shows democracy, conflict and arms together | Built "Democracy, conflict and arms on one axis" (`bf0ca7b`) |
| 24.11.2026 | Decision | Layout | Dark mode only, desktop only, everything fits on a normal laptop screen | Removed light mode and the phone layout; fitted all pages to a laptop screen (`bf0ca7b`) |
| 24.11.2026 | Found | Layout | The page overhung and you could scroll far past the content; the About page was left-bound | Cut the extra scroll height and centred the About page (`bf0ca7b`) |
| 24.11.2026 | Found | World map | The hover box did not update ("why would i hover it too not see the data?"); Switzerland and Liechtenstein could not be hovered | Made the hover box update on every country and enlarged the hover area of small countries (`bf0ca7b`) |
| 24.11.2026 | Found | Compare | The layout changed between a group and a single country | Explained why and gave both the same layout (`bf0ca7b`) |
| 24.11.2026 | Request | Review | A UI agent and a UX agent at the end to check spacing and usability | Ran both agents and fixed what they found (`bf0ca7b`) |
| 24.11.2026 | Found | Controls | On fast scrolling the slider lagged behind; on the World map the slider also had to be at the bottom | Made the slider follow scrolling and put one shared year bar at the bottom of World map and Countries & compare (`eebc88e`) |
| 24.11.2026 | Request | Regressions | Which more regressions does our data allow? | Listed possible regressions with our panel |
| 24.11.2026 | Found | Charts | The lines faded too strongly; conflict years should be marked so a line gets "wrapped" by war | Faded the lines less and marked conflict years on them (`eebc88e`) |
| 24.11.2026 | Found | World map | When switching modes, the map faded out and in although it showed the same outlines | Kept the map in place when switching modes (`eebc88e`) |
| 24.11.2026 | Request | World map | Select several countries like files on a desktop (Shift/Cmd or a drawn box), confirm in a popup, compare them and jump there, with a note so users know the feature exists | Built the selection tray, Shift/Cmd and box selection, the confirm popup and the jump to the selected countries (`7ab64ca`) |
| 24.11.2026 | Found | Controls | The line animation took far too long at 2x and was too slow at 0.5x | Retuned the speeds (`eebc88e`) |
| 24.11.2026 | Decision | Work split | I build the website, Yair does the regressions | Wrote the regression guide (`docs/regression_guide_yair.pdf`) and the guided notebook `08_regressions.ipynb`, with tasks and checkpoints and empty code cells for Yair (`bf0ca7b`, `440d0db`) |
| 24.11.2026 | Request | Controls | All Play bars on the whole page should be the same | Used one shared Play bar everywhere (`eebc88e`) |
| 24.11.2026 | Found | World map | The selection box covered countries I wanted to click; I could not zoom in to pick Monaco or Togo | Moved the tray above the map and added zoom (+, −, Fit, pinch) and pan (`7ab64ca`) |
| 24.11.2026 | Request | Git | Why is not everything in main? | Merged the branch into main |
| 24.11.2026 | Decision | Findings | Continue as if Yair's regressions were finished, to see how it will look | Built the Findings page and the supplier views with placeholder results in `data/demo/` (`ea55ab3`) |
| 24.11.2026 | Found | Compare | With many countries in the scatter I could not hover the lower ones; I wanted checkboxes on the right to pick countries and then play | Added checkboxes to follow chosen countries in the scatter (`33d82cc`) |
| 24.11.2026 | Found | World map | On China hover far too much lit up; the hover should show information that is actually relevant | Added a country card and a richer tooltip on Arms flows hover (`33d82cc`) |
| 24.11.2026 | Found | Layout | Boxes cut off, empty charts and short names | Aligned the conflict and supplier lists with their axis, added no-data messages, balanced the Findings cards and showed full names on hover (`6c2b67e`, `eb95dc9`) |
| 24.11.2026 | Decision | Streamlit | Rebuild everything in native Streamlit, because the course does not want us to use HTML | Rebuilt the website as a native Streamlit app: `app/native_app.py`, `app/native_pages/`, `app/native_data.py` and the theme in `.streamlit/config.toml` (`070b8be`) |
| 24.11.2026 | Found | Streamlit | The first native version looked far worse than the HTML; every HTML feature had to be checked against its closest Streamlit replacement | Went through every HTML feature and matched it to a Streamlit part (`070b8be`) |
| 24.11.2026 | Decision | Streamlit | "There's so much missing now": chose options 2 and 3 to keep as small custom parts | Built two small components: the chord ring with a country card, and the regimes map with striped conflict countries (`070b8be`) |
| 24.11.2026 | Found | Charts | The flow lines were missing in the Streamlit version | Brought the flow lines back on the Arms flows map (`070b8be`) |
| 24.11.2026 | Decision | World map | The striped countries for wars are a must | Drew the war countries striped in the regimes map (`070b8be`) |
| 24.11.2026 | Decision | Streamlit | Two agents for clean UI and UX and anything lost in the move; never add more HTML | Ran both agents and brought compare and Findings closer to the HTML, without new HTML (`465c8e9`) |
| 24.11.2026 | Request | About | A glossary with definitions of political regimes, war types and more, and a FAQ | Built a Glossary & FAQ page; the river headline now shows both armed-conflict and war counts (`465c8e9`) |
| 24.11.2026 | Found | About | The glossary and FAQ page looked "horrendous" | Redesigned the glossary in tabs, with a regime scale and a conflict ladder (`c1df0b2`) |
| 24.11.2026 | Found | Compare | With "all countries" the page loaded forever, lagged and broke | Cut the load from about 2 minutes to about 1.5 seconds, added a loading bar and an "All countries" preset (`c1df0b2`) |
| 25.11.2026 | Found | Charts | The democracy vs arms import chart flickered; I suggested the base loads once and only the data on top changes | Rewrote the scatter in Altair, so only its data changes and it stops flickering (`d986871`) |
| 25.11.2026 | Request | Streamlit | Where else can the app be more fluid? Chose fixes 1–3 | Moved every year-driven chart on World map and Countries & compare to Altair, so Play no longer rebuilds them; year controls on the compare page (`ba1e8e9`) |
| 25.11.2026 | Request | Review | Push, then check again | Found that the compare scatter was blank (numbers Vega could not read in the axis labels) and fixed it (`5f4076f`) |
| 25.11.2026 | Found | Compare | The regime chart was empty ("why is this empty??") | Found that the legend took all its height and fixed it (`3e15782`) |
| 25.11.2026 | Request | Compare | When paused, show each country's whole path ("the whole snake"), older years fainter, still readable when paths cross | Drew whole fading paths when paused, newer parts on top (`3e15782`) |
| 25.11.2026 | Request | Controls | Can the Play button stay fixed at the bottom of the screen? | Pinned Play, speed, slider and period to the bottom with `st.bottom` (`3e15782`) |
| 25.11.2026 | Found | Layout | The top menu moved depending on the page | Used the same sidebar on every page, so the menu stays put (`3e15782`) |
| 25.11.2026 | Found | About | The FAQ was "a lame and unreadable wall of text" | Turned the FAQ into themed cards with short answers (`3e15782`) |
| 25.11.2026 | Decision | About | Put Glossary & FAQ into "About the data", so the left menu is the only menu | Moved Glossary & FAQ into a tab of About the data; menu, ADC logo and country search in the sidebar (`5fe1fe6`) |
| 25.11.2026 | Decision | Findings | The high vs low importer split depends on a border we set ourselves; replace it with the regression as our main finding | Made regression A1 the main finding instead of the median split (`5fe1fe6`) |
| 25.11.2026 | Found | About | The glossary was still cluttered and hard to read | Rewrote it as one calm reading column (`5fe1fe6`) |
| 25.11.2026 | Found | Streamlit | "The HTML is still miles better": fix everything possible and compare every part against the HTML | Ran two control agents against the HTML; rebuilt the compare page in the HTML layout; used the HTML's sizes and colours; dropped Plotly from Start and Findings; corrected the onset definition (`5fe1fe6`) |
| 25.11.2026 | Found | World map | The three modes showed three different maps; the maps were far smaller than in the HTML | Used one large map for all three modes, sized by its width so it is bigger than in the HTML, with the side panel beside it and the river at full width (`8fd8b6f`) |
| 25.11.2026 | Found | World map | Hovering was laggy when the data changed | Redrew only the hovered country's outline instead of the whole map (`8fd8b6f`) |
| 25.11.2026 | Found | World map | The Arms flows map was smaller than the others; the title and menu could be more prominent | Made Arms flows as large as the others with the top 10 suppliers beside it and the chord ring below; larger logo and menu (`cc8ee56`) |
| 25.11.2026 | Found | Compare | After switching pages a chart sometimes did not load, even after waiting | Kept the "Follow" list when switching pages, which Streamlit had been deleting (`cc8ee56`) |
| 25.11.2026 | Request | Findings | Put Yair's Part A results into the app, report what was used, and no high vs low importers anywhere | Showed A1 and the stacked event study with the notebook's own interpretations; wrote `tools/export_reg_a1.py` to save the A1 results; removed every high vs low importer mention (`d7e07d6`) |
| 28.11.2026 | Request | Docs | A file with what I changed, on which date and why, including my chat messages | Wrote `docs/changelog_nicolas.md` from git and the chat (`eeb6838`) |
| 28.11.2026 | Decision | Deploy | Put the app on Streamlit Cloud; chose the URL `adcuzh.streamlit.app` | Explained the deploy steps, suggested URLs, required Streamlit 1.66 for the cloud (`eeb6838`) |
| 28.11.2026 | Request | Findings | Yair updated the README and findings: what is still needed to finish the website? Fix all | Connected the app to Yair's finished notebook 08 (real A1, C3 and supplier results), added the Part C interpretation, removed the export script and all prototype notes (`eeb6838`, `6360c0a`) |
| 28.11.2026 | Found | Layout | The app was too small; I always zoomed to 67% for a good view | Made 67% the default: base font 11 px, headings and numbers scaled, chart text at 70% (`28d3823`) |
| 28.11.2026 | Found | Layout | Many text parts were too busy and not easy to look at | Kept one short takeaway per card, moved method notes into ⓘ tooltips, folded long interpretations away (`dfffb12`) |
| 28.11.2026 | Request | Findings | Is Findings the strongest version? What is missing or redundant? Should we show what we regress? Chose both changes | Rebuilt Findings around the three research questions: answer cards with the real numbers, event study first, then A1 and suppliers, each with its regression equation (`68d5082`) |
| 28.11.2026 | Request | About | Update the FAQ for the final results | Updated three answers and added four new questions on reading the results (`68d5082`) |
| 28.11.2026 | Request | Review | Run through everything and remove all flickering and other issues | Tested every page in the browser; map outlines now load once as static files (World map 0.44 → 0.12 MB per run); no dimming on mode switches (`85f35a3`) |
| 28.11.2026 | Found | World map | Hovering still made the outline flicker ("you didnt check thoroughly enough") | Found the cause (the outline covered the country it outlined) and fixed it (`624704a`) |
| 28.11.2026 | Found | World map | After the fix, all countries were lit up all the time | Fixed it and checked frame by frame: exactly one country outlined on hover (`a08c95f`) |
| 28.11.2026 | Found | Units | The exports number was hidden behind the chart icons; imports were shown without their TIV unit | Showed TIV with its unit on every page and freed the hidden number (`adb1131`) |
| 28.11.2026 | Found | World map | I could not zoom inside any of the three maps, only the page; zoom had to work in fullscreen | Added a Zoom window (`adb1131`) |
| 29.11.2026 | Found | World map | Zoom still did not work, and Back left the fullscreen map open | Built zoom inside the map in fullscreen for all three modes (scroll, drag, double-click to reset) without new HTML; removed the Zoom window; made it work on short screens too (`dbe774a`, `414748a`) |
| 29.11.2026 | Found | World map | A fade-in after every map load still counted as flickering: "it has to go away" | Found the two causes and kept each chart the same between years so only its data changes; reruns now take about 0.1–0.3 s (`b58a9e8`) |
| 30.11.2026 | Request | Findings, repo | A review of the slides, the app and the repo before the presentation listed fixes | Finished the cut-off title in section 3, made the C3 interval match the results file (−0.062 to +0.053) everywhere, added one sentence on why the regressions use fewer country-years than the panel, listed altair, pydeck and numpy in `requirements.txt`, and ran the clean-clone test |
| 30.11.2026 | Request | World map | The Play bar should always stay at the bottom, also in the full-size map view | Streamlit's own fullscreen covers the year bar and cannot be changed without CSS, so added a "Full size" button: the map fills the window, zoom is on, and the year bar stays at the bottom (`5450dac`) |
| 30.11.2026 | Found | Navigation | Switching from the World map to Countries & compare reloads with a fade | Measured it: Streamlit clears the old page and builds the new one in about 0.2–0.4 s, and no setting keeps the old page; only merging the pages into one would avoid it, so it stays |
| 30.11.2026 | Request | Navigation | Countries & compare below the World map and Findings below Countries & compare, for a better structure | Reordered the menu and the buttons on the Start page (`5450dac`) |
| 30.11.2026 | Found | Controls | No year shows when hovering the red year line of the Play bar, so you cannot aim at a year | Replaced the year slider with a year line drawn like it: hovering shows the year, a click jumps there, decades labelled below (`5450dac`) |
| 30.11.2026 | Request | Controls | Remove the predefined period buttons, but do not stretch the Play bar: leave their space blank | Removed them and left a fixed empty space, so the year line keeps its width (`5450dac`) |
| 30.11.2026 | Request | World map | Numbers that only change over the years, like the regime counts and the largest importer, should be charts | Turned the row of yearly numbers into two trend charts per mode, the year marked and its values written at the mark; conflict counts moved into the regime bars; the main finding became a link to Findings (`f8a527b`) |
| 30.11.2026 | Request | Findings, About | Findings, glossary and FAQ cleaner and more legible | Findings: one line of facts and one "Details" fold-out with tabs per question, shorter charts; About: Pipeline beside Caveats, the glossary as cards in two columns, the FAQ in two columns starting with the results (`f8a527b`) |
| 30.11.2026 | Request | Review | Check the presentation and the website for every inconsistency, so we are not asked about a mistake | Checked every number on the slides against the data, notebooks and git; fixed the SIPRI name count, outdated glossary entries and an outdated FAQ answer on the website; sent the slide fixes to the slides session (`c6ae660`) |
| 30.11.2026 | Decision | Data | Czechoslovakia stays unmatched like Palestine, because matching it to Czechia is beyond our expertise; add it to the caveats | Added a caveat for the six SIPRI recipients left out: Czechia shows no arms imports before 1993 (`c6ae660`) |
| 30.11.2026 | Found | World map | The river changed its size when I clicked it to jump to a year | Found a feedback loop (its year columns were as tall as the whole chart, so the plot shrank on every redraw) and fixed it; the river keeps its size (`0e54b14`) |
| 30.11.2026 | Request | World map | All charts, like the regime and the importer chart, clickable to jump to a year; also an exporter chart | Made the trend charts clickable, with the hovered year shown; added "Major arms exported" (United States, Soviet Union / Russia, all others) with the year's largest exporter (`0e54b14`) |
| 30.11.2026 | Found | World map | The year marks of the charts did not move at the same time | Found that Streamlit only applies new chart data when its byte size changes, so some charts stayed on an old year; fixed that and drew all charts together, within about 30–100 ms of each other (`0e54b14`) |
| 30.11.2026 | Request | World map | "Highlight a supplier" should offer any country, with "show all" first; typing Switzerland should show only Switzerland's deliveries | Listed every supplier with "All suppliers" first; picking one draws all its deliveries of the year, lit, with the largest others dimmed (`0e54b14`) |
| 30.11.2026 | Request | World map | A "show all" option for the deliveries drawn on the map | Added "All" next to Top 25 and Top 60 (up to 459 deliveries in 2015) (`e33b644`) |
| 30.11.2026 | Found | Deploy | The online app showed an error in the trend charts *(screenshot only)* | Found that Streamlit Cloud reused chart specs from before the update; the spec store now starts fresh whenever the code changes (`e33b644`) |






#Yair Notes
#10.11.2026: I worked about 5 hours on actual code till now and i mostly used copilot in ask mode to understand what certain commands do/ how certain pandas work. We created a cheatsheet for pandas but sometimes its difficult to understand what arguments are needed in a pandas function. I also feel like the code i need to write gets more complex as i advance and merge different tables.

#16.11.2026: By now i finished big parts of my code and i continued using copilot in ask mode but i also learned some of the pandas commands by now so its quite satifying not needing to look them up all the time. tbf i think i also had some easy tasks and the next part(creating the charts out of the finished dataset) will be harder. so maybe i will need to rely more on ai in this next part

#25.11.2026: Last week i finished coding all the analysis functions by hand that will create the plots for the website, i needed to use a bit of ai at first but eventually was able to write the plots by myself. 
we decided to add regressions to the project, so i started doing them. I needed a lot of AI for Part A of the regression notebook, as it was the first time i did them in python(only in R before). 
I managed to finish a part of the regressions but not on my own.

#27.11.2026: Today i finished the last regression we need and created the full suppier table for each country, not just the top 3. I had to rely on AI quite a lot but i understood what he did in terms of regression. All in all more AI use than i planned.
