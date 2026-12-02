# Studio jobs and production board

## Eight studio jobs — who does what and how they connect

| Job | Main responsibility | Works closely with |
|---|---|---|
| 1. Game designer | Defines race rules, handling goals, weapons, balance, and player experience. | Producer, programmer, QA |
| 2. Producer / project lead | Sets scope, schedule, priorities, dependencies, and team communication. | Everyone |
| 3. Art director / concept artist | Owns visual direction, car/track concepts, UI look, and visual consistency. | 3D artist, UI artist, producer |
| 4. 3D environment & vehicle artist | Creates cars, track geometry, props, materials, and visual effects assets. | Art director, programmer |
| 5. Gameplay programmer | Implements driving, weapons, AI, race flow, controls, and game logic. | Designer, audio, QA |
| 6. UI/UX designer | Designs menus, HUD, pickup indicators, warnings, and accessibility/readability. | Designer, programmer, art |
| 7. Audio designer | Creates engine, tire, pickup, weapon, warning, and menu sounds/music. | Programmer, designer |
| 8. QA tester / player support | Tests builds, records bugs and player confusion, verifies fixes, and helps players after release. | Everyone; especially programmer and producer |

### How the jobs affect each other
A design change to missile speed affects programming, animation/effects timing, warning UI, audio cues, and QA balance tests. If the designer increases blast radius, the programmer changes collision logic, the artist adjusts the effect scale, the UI designer updates warning distance, and QA retests fairness. The producer then updates the schedule because several tasks depend on that change. This is why changes must be shared before dependent work is considered finished.

## 12-task production board

| Stage | Task | Owner | Dependency / evidence of completion |
|---|---|---|---|
| **1. Try it** | 1. Write the one-page core concept and define the win condition. | Game designer | Team agrees on the core race loop. |
| **1. Try it** | 2. Make a paper/prototype test of steering, pickup, and one missile. | Gameplay programmer + designer | A short test proves the basic interaction is understandable. |
| **1. Try it** | 3. Ask a small group to try the prototype and record confusion/fun. | QA tester | Feedback notes identify the top three issues. |
| **2. Make it** | 4. Build one greybox circuit with start, corners, laps, and finish. | 3D artist + programmer | Track can be completed from start to finish. |
| **2. Make it** | 5. Implement responsive driving and one AI rival. | Gameplay programmer | Player can race a full lap without control failures. |
| **2. Make it** | 6. Add one missile and one defensive gadget with clear warnings. | Programmer + UI/UX + audio | Attack and counterplay are visible and understandable. |
| **3. Test it** | 7. Test controller and keyboard controls on target devices. | QA tester | Input issues are logged and prioritized. |
| **3. Test it** | 8. Balance weapon timing, cooldowns, and counterplay with repeated races. | Designer + QA | No single gadget dominates every race. |
| **3. Test it** | 9. Test readability, accessibility, performance, and race restart/results. | UI/UX + QA + programmer | Critical bugs fixed; HUD readable at target display sizes. |
| **4. Release it** | 10. Prepare build, store/launch materials, and release notes. | Producer + art director | Build and player-facing information are ready. |
| **4. Release it** | 11. Publish the approved PC/console build after platform checks. | Producer + programmer | Release checklist signed off; no known blocker bugs. |
| **4. Release it** | 12. Monitor reports, answer player questions, and plan patches. | QA / player support + producer | Issues are triaged and fixes communicated. |

## Process from idea through player support
Try the smallest playable idea first. Only then build the art and systems around a proven loop. Test on the actual target devices, fix high-impact problems, release a stable scoped build, and keep a support/patch process after launch. Player feedback can send a feature back to design or development; the producer records the change and checks which other jobs and tasks are affected.
