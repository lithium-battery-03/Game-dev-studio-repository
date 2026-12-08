# Team and schedule — Formula Zero

## The same eight studio jobs from STUDIO 01

| Job | Responsibility on this project | Key hand-offs |
|---|---|---|
| 1. Game designer | Race rules, handling targets, win condition, gadget balance, player experience | Gives programmer clear rules; checks balance with QA |
| 2. Gameplay programmer | Driving, weapons, AI rival, controls, race flow, results/restart | Builds from design; fixes QA findings |
| 3. Art director / 3D artist | Apex Motorsport look, player/rival cars, starter track, props, interface and clear effects | Keeps assets readable and consistent with the programmer’s camera/HUD |
| 4. Audio designer | Engine, tire, pickup, warning, gadget and menu sound | Coordinates sound timing with weapon warnings and gameplay events |
| 5. QA tester | Controller/keyboard, race flow, balance, accessibility, performance, bug reports | Tests every feature and verifies fixes before release |
| 6. Marketing / advertising lead | Store copy, announcement, screenshots, ads, launch communications | Uses only approved features and artwork from design/art |
| 7. Player support lead | FAQs, reports, player replies, community moderation, known issues | Routes bugs to QA/programmer and shares trends with producer |
| 8. Producer / project manager | Scope, budget, schedule, dependencies, release gate, team coordination | Keeps every hand-off tracked and blocks unapproved scope changes |

## Twelve tasks — same task set and order from STUDIO 01, now estimated

Hours below are **total team labour effort**, not calendar duration. Task totals add to 700 hours. Work can overlap where dependencies allow.

| Stage | Task | Effort | Calendar estimate | Owner(s) | Must happen first | Clear result / evidence |
|---|---|---:|---|---|---|---|
| 1. Try it | 1. Write the core concept, player goal, and win condition | 25 h | Week 1 | Game designer (20 h), producer (5 h) | Existing Studio 01 concept is the starting brief | Signed one-page race-loop and win-condition specification |
| 1. Try it | 2. Make a paper/greybox test of steering, one pickup, and one missile | 45 h | Week 1–2 | Gameplay programmer (30 h), game designer (15 h) | Task 1 | A short prototype demonstrates the basic race-and-gadget interaction |
| 1. Try it | 3. Ask a small group to try the prototype and record confusion/fun | 30 h | Week 3 | QA tester (25 h), game designer (5 h) | Task 2 | Ten-player test notes, top three issues, and a go/no-go recommendation |
| 2. Make it | 4. Build one greybox circuit with start, corners, laps, and finish | 70 h | Weeks 4–5 | Art director / 3D artist (45 h), programmer (25 h) | Tasks 1–2 | One lap can be driven from start to finish on the starter circuit |
| 2. Make it | 5. Implement responsive driving and one AI rival | 190 h | Weeks 5–9 | Gameplay programmer | Tasks 2 and 4 | Complete race loop with one AI opponent and working driving controls |
| 2. Make it | 6. Add one missile and one defensive gadget with clear warnings and sounds | 90 h | Weeks 9–11 | Programmer (50 h), artist (25 h), audio designer (15 h) | Task 5 | Missile and arc shield have readable warnings, cooldown/ammo limits, and sound cues |
| 3. Test it | 7. Test controller and keyboard controls on target devices | 40 h | Week 12 | QA tester (25 h), programmer (15 h) | Tasks 5–6 | Input test matrix; remapping and controller/keyboard failures logged |
| 3. Test it | 8. Balance weapon timing, cooldowns, and counterplay with repeated races | 35 h | Week 12–13 | Game designer (20 h), QA tester (15 h) | Tasks 6–7 | Short balance report showing that a gadget does not decide every race |
| 3. Test it | 9. Test readability, accessibility, performance, and race restart/results | 65 h | Weeks 13–14 | QA tester (35 h), programmer (20 h), artist (10 h) | Tasks 5–8 | Release candidate; critical bugs fixed; HUD readable and race can restart |
| 4. Release it | 10. Prepare announcement art, screenshots, store copy, and launch materials | 45 h | Week 15 | Marketing lead (30 h), artist (10 h), producer (5 h) | Task 9 and locked feature list | Store assets and announcement match the approved game and price |
| 4. Release it | 11. Publish the approved PC build after platform checks | 10 h | Week 16, after platform waiting/review | Producer (5 h), programmer (5 h) | Tasks 9–10; platform review and waiting periods complete | Approved PC build and accurate live store listing |
| 4. Release it | 12. Monitor reports, answer players, and route bugs into a patch plan | 55 h | First two weeks after release | Support lead (35 h), QA tester (20 h) | Task 11 | Acknowledged reports, known-issues list, severity-ranked patch plan |

### Stage outcomes and total time

| Stage | Tasks | Labour effort | Calendar estimate | Stage exit result |
|---|---|---:|---|---|
| Try it | 1–3 | 100 h | 3 weeks | The core loop is demonstrated and tested; top issues are known |
| Make it | 4–6 | 350 h | 8 weeks | One focused circuit race, one AI rival, missile and arc shield are integrated |
| Test it | 7–9 | 140 h | 3 weeks | Keyboard/controller, balance, accessibility, performance, and results flow are checked |
| Release it | 10–12 | 110 h | 3 weeks plus platform lead time | PC release kit is ready; first two weeks of player support are staffed |
| **Total** | **12 tasks** | **700 h** | **17 planned work weeks, plus required platform lead time** | **A scoped PC release with a support and patch process** |

The calendar estimate assumes several roles work in parallel. Platform review time is additional and must not be compressed just to meet a marketing date.

## Three schedule risks and backup plans

1. **Scope creep or complex vehicle handling takes longer than expected.**  
   *Warning sign:* the team adds extra cars, tracks, online modes, or more weapons before the starter race is stable.  
   *Backup:* freeze the launch scope at one starter track, one race mode, one AI rival, one missile, and one defensive gadget. Move extra content to later updates and re-estimate only if a must-have is affected.

2. **Combat feedback feels confusing or unfair.**  
   *Warning sign:* test players miss attack warnings, cannot tell which direction a missile comes from, or feel a gadget decides the race randomly.  
   *Backup:* pause new art/content, make warnings longer and text-plus-icon based, lower gadget impact, increase counterplay, then repeat the same test. Driving skill stays the main path to winning.

3. **Store review or release timing delays the launch.**  
   *Warning sign:* account verification, store setup, build review, or a required waiting period is incomplete near the planned date.  
   *Backup:* schedule the store process well before launch; keep a three-week buffer; delay the date rather than publishing an untested build. Launch PC first and move console versions to a later milestone.

## Publisher-style production gate

Before the full production budget is committed, the producer reviews Task 3. Proposed go/no-go targets: at least 8 of 10 testers can explain the basic race loop without coaching; at least 7 of 10 understand the missile/arc-shield choice; no unresolved blocker prevents completing a race. If the test misses these targets, revise the prototype and repeat the test before funding the full build.
