# AI usage log: hours, prompts and credits

Compiled 28 Nov 2026. Two sources: (1) Claude Code sessions in this repo, measured from the local transcripts; (2) claude.ai chats in the project, estimated (no usage data is visible there).

## Overall summary

| Source | Period | Prompts | Active hours | API-equivalent cost |
|---|---|---|---|---|
| Claude Code (measured) | 24–28 Nov 2026 | 129 | 11.2 h | $298 |
| claude.ai chats (estimate) | 14 Oct – 28 Nov 2026 | ~300–450 | ~40–70 h | tens to low hundreds of $ (not measurable) |
| **Total (approx.)** | 14 Oct – 28 Nov 2026 | **~420–570** | **~51–81 h** | **~$330–$600 API-equivalent** |

All Claude Code calls ran on Claude Opus 5.5. The cost is the value at API list prices; on a Pro/Max plan the real charge is the subscription fee plus any extra usage shown in claude.ai billing settings.

## Claude Code sessions (measured)

| Session | Title | Dates | Active h | Prompts | Model calls | Subagents | Cost |
|---|---|---|---|---|---|---|---|
| 2dd2bc7d | ADC website Streamlit rebuild | 11-24–11-28 | 8.68 | 96 | 2721 | 30 | $252.10 |
| d8cb91ac | Viewing ADC website work in desktop | 11-25–11-25 | 0.07 | 3 | 25 | 0 | $1.65 |
| 0b8d391c | ADC presentation conclusion slide | 11-28–11-28 | 1.79 | 21 | 326 | 13 | $33.48 |
| 41c4e8eb | ADC presentation conclusion slide | 11-28–11-28 | 0.63 | 6 | 119 | 3 | $9.59 |
| f15b1b5c | Usage assessment: hours, prompts, credits | 11-28–11-28 | 0.02 | 2 | 7 | 0 | $0.81 |
| 56e15882 | Project usage and costs summary | 11-28–11-28 | 0.01 | 1 | 3 | 0 | $0.30 |

**Cost by token type** (Opus 5.5: $4/M input, $20/M output, $0.20/M cache read, $5/M 5-min cache write, $8/M 1-h cache write)

| Token type | Tokens | Cost |
|---|---|---|
| Cache reads | 835,892,992 | $167.18 |
| Output | 2,727,238 | $54.54 |
| Cache writes (5 min) | 10,058,325 | $50.29 |
| Cache writes (1 h) | 3,235,495 | $25.88 |
| Fresh input | 6,892 | $0.03 |

Active time counts gaps of up to 15 minutes between events (main session and subagents) and drops longer idle gaps.

## claude.ai chats (estimate)

22 chats from 14 Oct to 28 Nov 2026. Prompt counts are estimates from the chat list; hours assume ~6–10 minutes per prompt.

| Chat | Load | Est. prompts |
|---|---|---|
| Exam prep Jupyter notebook (quiz trainer, 250 questions, PDF guide) | very heavy, sub-agents | 50–80 |
| Full project build guide (notebooks 00–07, sub-agent reviews) | very heavy | 50–80 |
| Geopolitics project data sources (PDF guide, repo, Streamlit app) | very heavy | 50–80 |
| Git merge not empty (notebooks 05/06, git conflicts) | heavy | 30–50 |
| Project status overview (Streamlit build, checker script) | heavy | 30–50 |
| Streamlit app notebook tutorial | heavy | 20–40 |
| Geopolitics data project (mockups, 15 ideas) | medium | 10–20 |
| Presentation / website timeline chats (24–28 Nov) | medium | 15–30 |
| 14 short chats (lookups, git fix, email, quiz questions) | light | 30–50 |

## All Claude Code prompts

Every prompt typed, in order, with time (UTC). Pasted blocks are shown as a placeholder; very long prompts are cut at 600 characters.

### ADC website Streamlit rebuild (2dd2bc7d)

1. `11-24 08:22` @"/Users/nicolas/Downloads/Conflict, Arms and Democracy (1).html" i want you to rebuild this website for streamlit for the project, make the title arms democracy cofnlict adc, and remove in the country timeline the play button, but keep it on the first page
2. `11-24 08:28` make the title straight, make the map not start automatically but have nice ui for first startup, make the compare have the regime type below the first comparison one, democracy index overlapping. armed conflicts a new table under the first with written on both which country is selected, for arms import the same: the supplier of country 1 and then below of country two. make it possible to compare many more states, so then we can add premade lists : ex soviet, europe, eu, latin america, north america, etc pp.
3. `11-24 08:35` add a button to make all charts big, like a not full screen but bigger viewing button like theatre mode
4. `11-24 08:36` Commit the working tree changes with a sensible message.
5. `11-24 08:36` <create-pr-command> ## Overview  Create a pull request for the changes in this session, ready for review (not a draft).  ## Steps  1. Check for uncommitted changes. If any exist, stage and commit them with a message that describes what changed and why. 2. Push the branch to the remote. 3. Open the PR with `gh pr create`. Do not pass `--draft`: the user chose “Create PR”, not “Create draft PR”, for this request, and that explicit choice overrides any saved memory, standing instruction, or earlier plan to open it as a draft. When the target below names a base branch and that branch exists on ori …
6. `11-24 08:38` Signed in
7. `11-24 08:40` now run 3 agents and fix all ui cleaner with better spacing, that it makes most sense for any user, think about where to place the animation
8. `11-24 08:43` run as many agents as possible to use up my 10% remaning weekly credit in max 10min
9. `11-24 09:09` continue
10. `11-24 09:15` give me 10 different sophisticated kinds of animations that look nice so i choose one
11. `11-24 09:17` now a mockup of all 10
12. `11-24 09:24` run a board of agents that complie the best version or combined one, i like the chord we will use that always besides the main map one, also same with river over time
13. `11-24 09:31` how about the tiv military capability like this over time animated smoothely over period
14. `11-24 09:40` yes mockup
15. `11-24 09:48` 3 for the map bubbles, for the arms flow animation we like 3 5 and 7 since they are less busy and fast, we need slow and calm
16. `11-24 09:49` but like the bubble one has to be better located for the countries they move around too much and are in places they arent really irl
17. `11-24 09:51` is this whole earth map the new un projection or the old one, id rather have the new one
18. `11-24 10:02` this selecting text is a problem, arms and regime flows buttons switch the layout drasticaly, main finding is still test run   [pasted text, 491 chars]  the bars should have slight lines between them so we can clearly see what name is which bar, this whole box is cutoff, make it not movable and not cutting off stuff, make the year slider on the left or at the bottom, maybe bottom better, for armed conflicts a button that makes all lists open up fully so you see all at once, why is this one more, also what im missing is like a clearer chart or visualization of all three things and how they are  …
19. `11-24 10:05` keep dark mode only, make it pc only so no phone viewing, make it better all fit on a normal sized pc laptop screen rn its overhanging downwards, the scroll goes way further than the content, the about page is still left bound
20. `11-24 10:11` on hover it doesnt update, why would i hover it too not see the data? make it always on country hover show the box correctly, also make it possible to hover eg switzerland or liechtenstein even though they are small on this map
21. `11-24 10:12` why does the layout change in groups vs in single country?
22. `11-24 10:13` at the end run a ui agent that checks everything so it is clean and has no weird spacing etc, also one for ux
23. `11-24 10:25` give me the command so that you dont sleep that i can put into terminal
24. `11-24 10:28` on fast scroll the slider lags behind, and even in the worldmap page the slider should be at the bottom
25. `11-24 11:06` also what more regressions could we make with our data?
26. `11-24 11:09` have a better way to show the lines better and not fade it so hard, maybe not at all idk, also make it so if its conflict in one year dot, mark that year so if next year is also warthe whole line stuff gets like wrapped by war, for conflict the same
27. `11-24 11:11` when you switch these theres like a fade in of the map below which is weird becuase it fades out and in again showing the same outlines,
28. `11-24 11:13` make this like i can select like files with either shift or cmd with like an area square like on desktop or like selecting mulitple on the map and then make a comparison of those, make it work on all maps and make it like jump to that part of the map, so like if i do it on germany andsouth kroea in the arms flows one it compares those two and jumps there, but make it like confirmable with either shift or cmd, not automati, so theres like a popup and also some description that makes people aware it exists this function
29. `11-24 11:18` do all of this   [pasted text, 3619 chars]
30. `11-24 11:22` certain animations like the lines take way too long in 2x and too slow in ..5x
31. `11-24 11:22` make me a pdf guide on how to do the regressions so i can forward that to yair so he can do that so we split the new things i do website he does care for the regression
32. `11-24 11:29` commit so he can pull and he can work on it, the visualization part is in here with ai vibecoded but the hard data he has to do
33. `11-24 11:30` all play button bars are the same on the whole page
34. `11-24 11:32` well here first of all i cant select coutnries under the thing, move it elsewhree, anad i cant zoom in so i cant reliably select like monaco or togo etc
35. `11-24 11:39` why is everything not in the main?
36. `11-24 11:39` Yes, merge to main
37. `11-24 11:50` continue the website and work as if you had yair finihsed work so i can see how it will look
38. `11-24 12:02` show me iteration screenshots of the progress of this website page throughout this session
39. `11-24 12:07` continue on the page
40. `11-24 12:08` put it back int o a local host so i can look at it
41. `11-24 12:20` i cant hover a further down one once i look at more than x contries, and for the second one i dont really understand how it works why is on china hover so much on the right highlighted and isn tthere a better way to do it so when i hover i get actual relevant information
42. `11-24 12:22` thats why i meant checkboxes on the right so i can select x amount then let it play further up
43. `11-24 12:25` what happens if we now do everything in streamlit, how will it then look? i think they dont want us to use html, it should be in streamlit
44. `11-24 12:26` do it
45. `11-24 12:30` there has to be like addons and other stuff to make it more close to the html version rn it looks [bad]
46. `11-24 12:30` check for everything that was in the html version and check if theres a 1 to 1 or whatever else closest replacement there is
47. `11-24 12:32` yes
48. `11-24 12:39` theres so much missing now
49. `11-24 12:40` do that, meanwhile tell me what biggest is missing which we could implement as html in streamlit, tell me all so i choose what we include
50. `11-24 12:41` i dont understand what features you mean with those names
51. `11-24 12:43` do 2 and 3
52. `11-24 12:46` theres no lines
53. `11-24 12:46` then finish everything and tell me when its finished
54. `11-24 12:47` and include the striped countries for wars thats mayor
55. `11-24 12:56` fix this
56. `11-24 13:04` now commit and then run two agents so we get clean ui and ux and maybe something is missing when it was translated to streamlit or not working fully and correct that, never add html we cant use more of it
57. `11-24 13:12` glossary about definitions on political regimes, war types etc
58. `11-24 13:12` and faq
59. `11-24 22:02` continue
60. `11-24 22:12` push, then fix the glossary and faq page its horrendous looking, then for many countries add a bar load overlay like for all countries it loads forever and lags and bugs
61. `11-25 10:09` continue
62. `11-25 10:12` is there no ingenous solution to fix the democracy vs arms import graphic not flickering as much, so like something below loads once and assets load above it so it flickers less
63. `11-25 10:40` anywhere else where we can increase fluidity with streamlit?
64. `11-25 10:43` Yes, do 1–3
65. `11-25 13:01` push then check again
66. `11-25 13:07` why cant in world map all maps of the three settings show the same kind of map and not like 3 different maps tht all look different and have different sizing etc??? why is this empty?? there should be the case that under like pause or another view it shows the whole snake and like fade from old to new so the older the less visible while still visible with layers being easily readable even when its like back and forth over each other. no possibility to make the play button fixed at the bottom of the users screen? totaly not?
67. `11-25 13:08` these move depending on which menu were in i dont liek that. and the faq is so lame and unreadable wall of text its horrible
68. `11-25 13:15` put glossary faq into the about the data tab so the menu side left isnt redundant and is the primary one
69. `11-25 13:30` but our low vs high importer seperation is still [not valid] and depends on an arbitrary border weve set, replace that with the regression and our main finding will be the regression
70. `11-25 13:33` the glossary is still super ugly and not readable well its all cluttered
71. `11-25 13:33` the html is still miles better, fix everything possible in streamlit
72. `11-25 13:34` where in our github folder is the streamlit site located?
73. `11-25 13:35` now its much less lines of code than html right
74. `11-25 13:38` why are our main maps so small? in the html they were so much bigger and prominent. i told you check the html and do everything besides the changes so far like the html!!!! why are you not listening
75. `11-25 13:38` compare everything against the html you
76. `11-25 13:54` push
77. `11-25 13:55` arms flow is smaller now, the title and tabs can be more prominent
78. `11-25 14:51` push
79. `11-25 14:51` local hoste
80. `11-25 15:00` new push, include all new findings points and tell me what you used. and as i said before no more high vs low importer
81. `11-28 11:34` write in a md file what i changed on what date and why for all
82. `11-28 11:34` also from here in the caht all my messages have that info
83. `11-28 12:09` run it locally again
84. `11-28 12:13` @"/Users/nicolas/Downloads/week6_presentation.pdf" what is our stand out gimmick that give us at least a 5.75??
85. `11-28 12:16` how to run it on streamlit   [pasted text, 334 chars]   cloud
86. `11-28 12:26` give 20 ideas for 6 letter url
87. `11-28 12:27` either with adc or something else it cant be catchy or just 2/3 topics
88. `11-28 12:28` this is the ending, it also can be up to 8-9 letters .streamlit.app
89. `11-28 12:29` is the newest version the one in github?
90. `11-28 12:30` Yes, do all three
91. `11-28 12:35` yair told me he updated readme and findings, what is there still to do to finish the website so the presentaion and document can be written
92. `11-28 12:37` fix all
93. `11-28 12:40` when i run it now its so small and i resize to 67% for a nice view, change that to default sizing
94. `11-28 13:12` i think many parts mostly text based stuff is way to busy and not easy to look at
95. `11-28 13:18` Yes, both
96. `11-28 13:46` run it all through and tell me how to remove all flickering if possible and other issues

### Viewing ADC website work in desktop (d8cb91ac)

1. `11-25 14:00` im here in desktop mode, how to see the work i put into the adc website? what are the options
2. `11-25 14:01` no i mean like statistics how many prompts messages work credit etc? what are the options to display the effort put into it
3. `11-25 14:02` yes

### ADC presentation conclusion slide (0b8d391c)

1. `11-28 11:40` @"/Users/nicolas/Downloads/ADC_presentation.pptx" i want you to have a try at this the chat wasnt able to fullfil my demands, look at it through and find a place for the last slide stuff where to put it as like a conclusion like learing page, i dont think we really have something like that yet, but its very important to talk about what have we learned from this project
2. `11-28 11:47` huh so many things arent fixed read it all through and work on it in here in a pptx editor
3. `11-28 12:01` so did you include all progress from the text i gave you into the what we changed slide?
4. `11-28 12:07` improve it on the basis what the course says we should talk about and how, run 3 agetns and propose changes
5. `11-28 12:16` also think about how to implement this   [pasted text, 3362 chars]
6. `11-28 12:18` my commits are inflated bc of setting the guide framwork up and doing the website while he did the regression, the rest is split as good as possibly 50/50
7. `11-28 12:29` Not now
8. `11-28 12:30` adcuzh.streamlit.app
9. `11-28 12:47` run 3 agents and fix ai slop language, remove titles like this A small drop, and no clear role of arms, • “.” and “push” are not commit messages. make this a block underneath:How do you learn to code when AI exists? Basics with guardrails first, then more AI, and check everything. rmeove this: More commits for Nicolas: the guide setup and the website, remove bonus: technical complexity
10. `11-28 13:03` finish
11. `11-28 13:05` whats least human
12. `11-28 13:05` Yes, fix 1–4
13. `11-28 13:08` run 5 agents assesing the whole presi
14. `11-28 13:11` it can be up to 11min
15. `11-28 13:12` Yes, apply A–D
16. `11-28 13:18` i think some things can use basic powerpoint green or red to show bad or good and visualize for the viewer beter
17. `11-28 13:20` and you cant talk about either of us in 3rd person we present
18. `11-28 13:25` run 5 agents again to go thoroughly through it
19. `11-28 13:33` i want 5.5-5.75 range, classmate takeaway better and fix all other issues
20. `11-28 13:38` i think we move the demo to the end whilst waiting on faq or if there are no questions or not a lot or just showing questions
21. `11-28 13:43` Closed it, render

### ADC presentation conclusion slide (41c4e8eb)

1. `11-28 11:40` @"/Users/nicolas/Downloads/ADC_presentation.pptx" i want you to have a try at this the chat wasnt able to fullfil my demands, look at it through and find a place for the last slide stuff where to put it as like a conclusion like learing page, i dont think we really have something like that yet, but its very important to talk about what have we learned from this project
2. `11-28 11:47` huh so many things arent fixed read it all through and work on it in here in a pptx editor
3. `11-28 12:01` so did you include all progress from the text i gave you into the what we changed slide?
4. `11-28 12:07` improve it on the basis what the course says we should talk about and how, run 3 agetns and propose changes
5. `11-28 12:16` also think about how to implement this   [pasted text, 3362 chars]
6. `11-28 12:18` my commits are inflated bc of setting the guide framwork up and doing the website while he did the regression mainly

### Usage assessment: hours, prompts, credits (f15b1b5c)

1. `11-28 13:49` assess how much hours and prompts and credits in usd was used so far
2. `11-28 13:49` in this project

### Project usage and costs summary (56e15882)

1. `11-28 13:50` compiler of all hours prompts and credits   [pasted text, 1851 chars]
