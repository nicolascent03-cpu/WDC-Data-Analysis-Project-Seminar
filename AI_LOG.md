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






#Yair Notes
#10.11.2026: I worked about 5 hours on actual code till now and i mostly used copilot in ask mode to understand what certain commands do/ how certain pandas work. We created a cheatsheet for pandas but sometimes its difficult to understand what arguments are needed in a pandas function. I also feel like the code i need to write gets more complex as i advance and merge different tables.

#16.11.2026: By now i finished big parts of my code and i continued using copilot in ask mode but i also learned some of the pandas commands by now so its quite satifying not needing to look them up all the time. tbf i think i also had some easy tasks and the next part(creating the charts out of the finished dataset) will be harder. so maybe i will need to rely more on ai in this next part

#25.11.2026: Last week i finished coding all the analysis functions by hand that will create the plots for the website, i needed to use a bit of ai at first but eventually was able to write the plots by myself. 
we decided to add regressions to the project, so i started doing them. I needed a lot of AI for Part A of the regression notebook, as it was the first time i did them in python(only in R before). 
I managed to finish a part of the regressions but not on my own.

#27.11.2026: Today i finished the last regression we need and created the full suppier table for each country, not just the top 3. I had to rely on AI quite a lot but i understood what he did in terms of regression. All in all more AI use than i planned.
