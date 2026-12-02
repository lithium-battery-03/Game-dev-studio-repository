# Studio jobs and production board

## Eight studio jobs — who does what and how they connect

| Job | Main responsibility | Works closely with |
|---|---|---|
| 1. **Game designer** | Defines race rules, handling goals, weapons, balance, win condition, and player experience. | Programmer, QA, producer |
| 2. **Gameplay programmer** | Implements driving, weapons, AI, race flow, controls, and game logic. | Designer, artist, audio, QA |
| 3. **Art director / 3D artist** | Creates the visual style, cars, track, props, UI art, and readable effects. | Designer, programmer, producer |
| 4. **Audio designer** | Creates engine, tire, pickup, weapon, warning, menu sounds, and music. | Programmer, designer |
| 5. **QA tester** | Tests controls, race flow, balance, accessibility, performance, records bugs, and verifies fixes. | Everyone; especially programmer and designer |
| 6. **Marketing / advertising lead** | Plans the game announcement, trailer/screenshots, store description, and audience-facing promotion. | Art director, producer |
| 7. **Player support lead** | Answers player questions, organizes reports, explains known issues, and passes feedback to the team after release. | QA tester, programmer, producer |
| 8. **Producer / project manager** | Sets scope, schedule, priorities, dependencies, release checklist, and team communication. | Everyone |

### How the jobs affect each other
A design change to missile speed affects programming, animation/effects timing, warning UI, audio cues, and QA balance tests. If the designer increases blast radius, the programmer changes collision logic, the artist adjusts the effect scale, the audio designer changes the warning cue, and QA retests fairness. Marketing may need updated screenshots or trailer footage, player support needs an updated explanation, and the producer adjusts the schedule because several tasks depend on the change. This is why changes must be shared before dependent work is considered finished.

## 12-task production board

| Stage | Task | Owner | Dependency / evidence of completion |
|---|---|---|---|
| **1. Try it** | 1. Write the core concept, player goal, and win condition. | Game designer | Team agrees on the core race loop. |
| **1. Try it** | 2. Make a paper/prototype test of steering, one pickup, and one missile. | Gameplay programmer + designer | A short test demonstrates the basic interaction. |
| **1. Try it** | 3. Ask a small group to try the prototype and record confusion/fun. | QA tester | Feedback notes identify the top three issues. |
| **2. Make it** | 4. Build one greybox circuit with start, corners, laps, and finish. | Art director / 3D artist + programmer | Track can be completed from start to finish. |
| **2. Make it** | 5. Implement responsive driving and one AI rival. | Gameplay programmer | Player can race a full lap without control failures. |
| **2. Make it** | 6. Add one missile and one defensive gadget with clear warnings and sounds. | Programmer + art + audio | Attack and counterplay are visible and understandable. |
| **3. Test it** | 7. Test controller and keyboard controls on target devices. | QA tester | Input issues are logged and prioritized. |
| **3. Test it** | 8. Balance weapon timing, cooldowns, and counterplay with repeated races. | Game designer + QA tester | No single gadget dominates every race. |
| **3. Test it** | 9. Test readability, accessibility, performance, and race restart/results. | QA tester + programmer + artist | Critical bugs fixed; HUD readable at target display sizes. |
| **4. Release it** | 10. Prepare announcement art, screenshots, store copy, and launch materials. | Marketing / advertising lead + art + producer | Player-facing information is accurate and ready. |
| **4. Release it** | 11. Publish the approved PC/console build after platform checks. | Producer + programmer | Release checklist signed off; no known blocker bugs. |
| **4. Release it** | 12. Monitor reports, answer player questions, and route bugs into a patch plan. | Player support lead + QA + producer | Reports are categorized, acknowledged, and triaged. |

## Process from idea through player support
Try the smallest playable idea first. Only then build the art and systems around a proven loop. Test on the actual target devices, fix high-impact problems, prepare accurate advertising, release a stable scoped build, and keep a support/patch process after launch. Player feedback can send a feature back to design or development; the producer records the change and checks which other jobs and tasks are affected.
