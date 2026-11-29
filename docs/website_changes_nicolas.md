# Website log: what I directed and what Claude built

This log shows how the ADC website (`app/`) was made. Claude (Claude Code) wrote most of the website code. I directed the work: I decided what the website shows, chose between designs, tested every version in the browser, reported what was broken or badly designed, and made the decisions about content and method.

Each row is one change, with what I asked for, found or decided, and then what Claude did about it, with the commit where there is one.

**Sources:**
- my prompts in the Claude Code website session (24.–29.11.2026);
- my commits and `docs/changelog_nicolas.md`;
- screenshots of the problems, in the folder "ADC website screenshots" on my Desktop.

The claude.ai chats before 24.11 are only summarised, because their prompts are not stored locally.

**Effort on the website (15.10.–29.11.2026, without exam prep and notebook work):**
- **Time:** about 40–50 hours.
- **Prompts:** about 215–285.
  - Claude Code (measured): 104 prompts, about 12.7 h of active AI time, about $299 at API list prices.
  - claude.ai chats (estimated): about 15–23 h, about 110–180 prompts.

**Type:**
- **Request:** I asked for it.
- **Found:** I found it while testing.
- **Decision:** a choice I made.
- **Own work:** I did it myself.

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
