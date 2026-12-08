#!/usr/bin/env python3
"""Build the fictional Formula Zero STUDIO 03 business-and-release kit.

The video deliverable is an 18-second edit from the previously labeled concept MP4.
This script does not publish, spend money, create accounts, or contact anyone.
"""
from pathlib import Path
import math
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageOps
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor

ROOT = Path(".").resolve()
OUT = ROOT / "03-business-and-release"
A2 = ROOT / "02-art-and-video"
ADS = OUT / "ads"
SALES = OUT / "sales"
RELEASE = OUT / "release"
SUPPORT = OUT / "support"
for folder in [ADS, SALES, RELEASE, SUPPORT]:
    folder.mkdir(parents=True, exist_ok=True)

NAVY = "#0B121C"
PANEL = "#121D2B"
RED = "#F0443E"
WHITE = "#F3F5F7"
SILVER = "#B7C2CE"
CYAN = "#54D9E8"
AMBER = "#FFC45B"
MUTED = "#8392A3"
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(size, bold=True):
    try:
        return ImageFont.truetype(FONT_B if bold else FONT_R, size)
    except OSError:
        return ImageFont.load_default()

def draw_text(draw, xy, value, size, fill=WHITE, bold=True, anchor=None):
    draw.text(xy, value, font=font(size, bold), fill=fill, anchor=anchor)

def round_panel(draw, box, fill=PANEL, outline="#3B4C60", radius=24, width=3):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)

def vertical_ad():
    src = Image.open(A2 / "art/03-wide-ad.png").convert("RGB")
    w, h = 1080, 1920
    im = Image.new("RGB", (w, h), NAVY)
    pix = im.load()
    top = (8, 16, 27)
    bottom = (34, 48, 63)
    for y in range(h):
        t = y / (h - 1)
        color = tuple(int(top[i] * (1-t) + bottom[i] * t) for i in range(3))
        for x in range(w):
            pix[x, y] = color
    d = ImageDraw.Draw(im)
    draw_text(d, (64, 76), "V.L. ILLUSTRATIONS", 29, SILVER)
    draw_text(d, (64, 165), "FORMULA", 105, WHITE)
    draw_text(d, (64, 275), "ZERO", 145, RED)
    draw_text(d, (68, 415), "SPEED IS ONLY HALF THE BATTLE.", 30, SILVER)
    # Contain the complete wide composition so the title panel and both cars remain visible.
    hero = ImageOps.contain(src, (1000, 650), method=Image.Resampling.LANCZOS)
    mask = Image.new("L", hero.size, 0)
    md = ImageDraw.Draw(mask)
    md.rounded_rectangle((0, 0, hero.width-1, hero.height-1), radius=26, fill=255)
    hero_x = (w - hero.width) // 2
    hero_y = 500 + (650 - hero.height) // 2
    im.paste(hero, (hero_x, hero_y), mask)
    d = ImageDraw.Draw(im)
    round_panel(d, (55, 1200, 1025, 1510), fill="#0A111C", outline="#40546A", radius=26)
    draw_text(d, (100, 1245), "RACE WITH A TACTICAL TWIST", 38, CYAN)
    draw_text(d, (100, 1325), "•  Arcade circuit racing", 30, WHITE, bold=False)
    draw_text(d, (100, 1380), "•  Limited missiles + arc shield", 30, WHITE, bold=False)
    d.rounded_rectangle((58, 1570, 1022, 1715), radius=28, fill=RED)
    draw_text(d, (540, 1642), "$14.99  |  PLANNED PC PRICE", 40, WHITE, anchor="mm")
    draw_text(d, (540, 1780), "AI GAMEPLAY CONCEPT — NOT A PLAYABLE GAME", 23, WHITE, anchor="mm")
    draw_text(d, (540, 1840), "FICTIONAL STORE LISTING • PRICE IS A PLAN", 17, SILVER, anchor="mm")
    im.save(ADS / "01-vertical-ad.png", optimize=True)

def wide_ad():
    src = Image.open(A2 / "art/03-wide-ad.png").convert("RGB")
    im = ImageOps.fit(src, (1920, 1080), method=Image.Resampling.LANCZOS, centering=(0.5, 0.5))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 920, 1920, 1080), fill="#07111D")
    draw_text(d, (70, 950), "FORMULA ZERO", 42, RED)
    draw_text(d, (70, 1015), "PLANNED PC RELEASE  •  $14.99  •  ONE-TIME PURCHASE", 30, WHITE, bold=False)
    draw_text(d, (1850, 963), "AI GAMEPLAY CONCEPT — NOT A PLAYABLE GAME", 21, CYAN, anchor="ra")
    draw_text(d, (1850, 1020), "FICTIONAL AD MOCKUP", 18, SILVER, anchor="ra")
    im.save(ADS / "02-wide-ad.png", optimize=True)

def write_text_ad():
    (ADS / "03-short-text-post.md").write_text("""# Ad 3 — short text post

**Platform:** TikTok caption / Discord announcement adaptation

🏁 **Formula Zero** — speed is only half the battle.

Race tight circuits, collect a limited-use missile, decide when to attack, then dodge a rival’s incoming shot with your arc shield. Driving skill still decides the finish.

**Planned PC price: $14.99 one-time.** No pay-to-win purchases.

**AI gameplay concept — not a playable game.** The clip and screens show a design proposal, not a released product.

#FormulaZero #ArcadeRacing #IndieGames
""", encoding="utf-8")

def cut_concept_video():
    source = A2 / "video/gameplay-concept.mp4"
    target = ADS / "04-18-second-concept-ad.mp4"
    if not source.exists():
        raise FileNotFoundError(f"Required Studio 02 concept video not found: {source}")
    cmd = [
        "ffmpeg", "-y", "-ss", "16", "-i", str(source), "-t", "18",
        "-vf", "scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "23",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k",
        "-movflags", "+faststart", str(target)
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(target)],
        check=True, capture_output=True, text=True
    )
    duration = float(probe.stdout.strip())
    if not 15 <= duration <= 20:
        raise RuntimeError(f"Concept ad cut must be 15–20 seconds; got {duration:.3f}")
    return duration

def write_docs():
    (OUT / "README.md").write_text("""# STUDIO 03 — Formula Zero: business and release

This is a fictional studio business plan for V.L. Illustrations. No money is spent, no store or social accounts are opened, and no emails or posts are sent.

## Contents
- team-and-schedule.md — the same eight Studio 01 jobs and twelve tasks, with effort, dependencies, deliverables, stage outcomes, and three schedule risks.
- budget-and-pricing.md — eight estimated cost rows, checked total, two payment models, Steam assumptions, and two break-even scenarios.
- marketing-channels.md — TikTok and Discord compared for reach, community expectations, and player support.
- sales/store-page.html and sales/store-page.pdf — updated fictional listing with $14.99 planned price and the selected launch features.
- ads/ — vertical image, wide image, text post, and 18-second cut of the labeled Studio 02 concept MP4.
- release/ — announcement draft, unsent publisher email, and nine-step launch checklist.
- support/ — five FAQs, bug-report form, help reply, three rules, first-update plan, and accessibility/minimal-data policy.
- publisher-challenge.md — AI publisher objections, studio responses, and one documented improvement.
- presentation-notes.md — decisions to explain in the final presentation.

## Business decision summary
- Launch plan: PC first on Steam; console versions remain a later option after the PC release is tested.
- Price: $14.99 one-time, no pay-to-win purchases.
- Channel choices: TikTok for discovery and Discord for an optional player community/support space.
- Planning budget: $34,661 estimated, including a 10% contingency.
- Break-even model: 3,304 copies at the base assumption; 4,448 in the conservative stress test.

## Honest status
All costs, work hours, dates, prices, sales volumes, and feature delivery are estimates or proposals. Formula Zero is not a finished or released game. The 18-second ad is cut from the previously labeled animated concept MP4, not actual gameplay. The planned price and store terms are fictional assumptions for this assignment.
""", encoding="utf-8")

    (OUT / "team-and-schedule.md").write_text("""# Team and schedule — Formula Zero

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
""", encoding="utf-8")

    (OUT / "budget-and-pricing.md").write_text("""# Budget and pricing — estimates, not spending

All figures are **fictional planning estimates in USD**. They are not quotes, payments, or offers of employment.

## Eight-row development and release budget

| Cost row | Estimate and calculation | Cost |
|---|---|---:|
| 1. People / time | 700 team hours across eight roles; breakdown below | $26,960 |
| 2. Art support | Additional asset/material/licensing allowance beyond the artist’s labour | $600 |
| 3. Sound | Licensed music/SFX allowance beyond the audio designer’s labour | $350 |
| 4. Tools | Build, collaboration, testing and production utility allowance | $450 |
| 5. Testing | Test hardware/peripheral allowance ($1,200) + player test sessions/incentives ($800) | $2,000 |
| 6. Store / release | Steam Direct app fee ($100) + release packaging/admin allowance ($250) | $350 |
| 7. Ads | Small paid awareness test allowance; organic posts remain the priority | $800 |
| 8. Backup / contingency | 10% of the $31,510 pre-contingency estimate | $3,151 |
| **Total planned budget** | **$31,510 + $3,151 contingency** | **$34,661** |

### People/time check — 700 hours

| Studio job | Estimated hours × hourly cost | Subtotal |
|---|---:|---:|
| Game designer | 60 h × $35/h | $2,100 |
| Gameplay programmer | 335 h × $45/h | $15,075 |
| Art director / 3D artist | 90 h × $40/h | $3,600 |
| Audio designer | 15 h × $35/h | $525 |
| QA tester | 120 h × $28/h | $3,360 |
| Marketing / advertising lead | 30 h × $30/h | $900 |
| Player support lead | 35 h × $25/h | $875 |
| Producer / project manager | 15 h × $35/h | $525 |
| **People/time total** | **700 hours** | **$26,960** |

### Math check

Pre-contingency total:

$26,960 + $600 + $350 + $450 + $2,000 + $350 + $800 = **$31,510**

Contingency:

$31,510 × 10% = **$3,151**

Final estimate:

$31,510 + $3,151 = **$34,661**

The total has been checked by adding the eight budget rows. The labour estimate is 700 hours, matching the twelve-task schedule.

## Two payment choices

| Choice | How it works | Advantages | Disadvantages |
|---|---|---|---|
| A. Premium one-time purchase — **$14.99** | Pay once to own the planned game; no gameplay advantages are sold afterward | Predictable revenue per sale; straightforward for families; avoids pay-to-win concerns and a constant cosmetics pipeline | Players must decide to pay before trying the full game; needs a convincing store page/demo |
| B. Free-to-play with optional cosmetic purchases | Game is free; optional appearance items might cost $2.99–$6.99 | Lower barrier to trying the game; cosmetics can create later revenue | Requires more cosmetic content, purchase support, careful child/family safeguards, and ongoing updates; low conversion can leave costs uncovered |

**Selected: Choice A — $14.99 one-time purchase.** Formula Zero is a focused arcade racer, not a live-service game. A premium price is simpler to explain and avoids selling weapon strength or competitive advantages.

## Selling platform and fee assumptions

**First platform:** Steam on PC. Controller and keyboard support are part of the plan. Console versions remain a later release stage after the PC version is tested; the original PC-and-console audience is not being abandoned.

**Planning store share:** assume a 30% platform share and 70% retained by the studio for the simplified base model. This is a planning assumption, not a quoted Steam contract. Actual Steam reporting applies adjustments such as returns, chargebacks and taxes before the agreed revenue-share percentage is applied. The signed distribution agreement and final sales reports would control the real figure.

Steam’s official documentation lists a **$100 USD Steam Direct fee per app**. It is not refundable, but is recoupable in a payment after the product reaches $1,000 in Adjusted Gross Revenue. The budget includes the $100 as an upfront release cost. See [Steam Direct Fee](https://partner.steamgames.com/doc/gettingstarted/appfee?l=english&language=english) and [Steam Reporting and Payments FAQ](https://partner.steamgames.com/doc/finance/payments_salesreporting/faq).

## Sales math — two scenarios

Both scenarios use the full estimated cost of **$34,661** as the amount to recover.

| Scenario | Assumed customer price | Assumed store/fee deduction | Studio keeps per sale | Copies to cover $34,661 |
|---|---:|---:|---:|---:|
| Base plan | $14.99 | 30% | $14.99 × 0.70 = **$10.493** | $34,661 ÷ $10.493 = 3,303.25 → **3,304 copies** |
| Worse-case stress test | $11.99 average price after discounts | 35% effective deduction | $11.99 × 0.65 = **$7.7935** | $34,661 ÷ $7.7935 = 4,447.42 → **4,448 copies** |

The 35% deduction is a conservative stress-test assumption, **not a claim that Steam charges 35%**. It models a higher effective reduction from platform share and sales adjustments. The $11.99 average selling price models discounts.

### What the numbers mean

At the base assumption, each sale contributes about $10.49 toward the studio’s estimated costs. The plan needs at least 3,304 full-price-equivalent copies to recover the budget under this simplified model. If discounts and deductions reduce the studio’s share, the target rises to 4,448 copies.

This is not a sales forecast or a guarantee. It does not fully model country pricing, taxes, refunds, chargebacks, withholding, or later discounts. Those adjustments can increase the real break-even target. The team should not spend the contingency just because the budget contains it; it is reserved for a real delay or necessary fix.

## Why PC / Steam first

A PC-first release keeps the initial store plan focused and supports both keyboard and controller. It also lets the team validate the race loop and player support process before taking on a separate console certification and launch schedule. Console versions remain a later possibility, not a promise for the first launch date.
""", encoding="utf-8")

    (OUT / "marketing-channels.md").write_text("""# Where to reach players — channel comparison

The two selected channels are **TikTok** and **Discord**. These are recommendations for a fictional campaign only. No accounts will be created and no posts will be published for this assignment.

| Channel | Best role | Reach and discovery | Community expectations | Support strengths / limits |
|---|---|---|---|---|
| TikTok | Awareness and discovery | Short vertical racing moments can introduce the game to people who do not already know the studio. Discovery is broad but unpredictable; views do not guarantee store visits or sales. | Viewers expect quick, visual content and short captions. Comments can move quickly and need moderation; the team must not overclaim that concept footage is real gameplay. | Good for sharing a short ad and pointing to the store page. Not a reliable place to diagnose individual bugs or provide detailed support. |
| Discord | Optional community and ongoing support | Smaller reach than a discovery feed; members usually arrive because they already have an interest or invite. | Members expect regular updates, clear rules, visible moderators, and respectful answers. A quiet or unmanaged server quickly loses trust. | Useful for known issues, FAQ links, structured feedback, and patch notes. Requires moderation and must not be a mandatory account to play or get help. |

## Selection and plan

1. **TikTok — discovery:** publish the vertical poster and 18-second concept cut as a clearly labeled concept preview. The caption says the video is not actual gameplay and lists only planned features.
2. **Discord — community/support:** if the fictional studio later opens a server, use read-only announcement and known-issue channels plus a moderated help/feedback area. Direct players to the bug-report form rather than asking them to post private information publicly.

The channels have different jobs: TikTok may attract attention, while Discord is for people who choose to stay and ask questions. Neither replaces the Steam store page or a structured bug-report process. Public social comments should never be used to collect a player's email, exact location, account password, or payment details.

Discord's own [Community Server Guidelines](https://support.discord.com/hc/en-us/articles/360035969312-Community-Server-Guidelines) describe the need for clear rules and moderators. Its [Safety Library](https://discord.com/safety-library) recommends moderation tools such as filters and AutoMod as communities grow. TikTok's [Community Guidelines update](https://newsroom.tiktok.com/create-discover-and-connect-on-tiktok-with-simpler-and-stronger-community-guidelines?lang=en) reinforces that creators must work within platform safety rules. These are reasons to treat each channel as a moderated community, not just a free advertising slot.

**All-ages safeguard:** social accounts are optional. The game’s store page, FAQ, and support instructions must remain accessible without joining a social server. Do not ask underage players to share personal contact details or move support conversations into private messages.
""", encoding="utf-8")

    (ADS / "03-short-text-post.md").write_text("""# Ad 3 — short text post

🏁 **Formula Zero** — speed is only half the battle.

Race tight circuits, collect a limited-use missile, decide when to attack, then dodge a rival’s incoming shot with your arc shield. Driving skill still decides the finish.

**Planned PC price: $14.99 one-time.** No pay-to-win purchases.

**AI gameplay concept — not a playable game.** The clip and screens show a design proposal, not a released product.

#FormulaZero #ArcadeRacing #IndieGames
""", encoding="utf-8")

    (RELEASE / "release-announcement.md").write_text("""# Release announcement — draft only

**V.L. Illustrations announces the planned PC launch of Formula Zero**

Speed is only half the battle.

Formula Zero is a planned all-ages arcade racer where players compete on a focused circuit, collect limited-use gadgets, and choose when to attack or defend. A missile can create an opening, but a well-timed dodge and clean racing line still matter most.

The planned first release includes responsive arcade driving, one polished starter circuit, an AI rival, a limited missile-and-arc-shield set, clear warnings, keyboard/controller support, and a complete race-results-restart flow.

**Planned price:** $14.99 one-time purchase on PC through Steam.  
**Studio:** V.L. Illustrations.  
**Release date:** To be announced only after testing and platform review are complete.

The current promotional animation is a concept presentation, not captured gameplay. No playable build or release date is being claimed in this draft.

*This announcement is saved for the assignment only. It has not been sent or published.*
""", encoding="utf-8")

    (RELEASE / "publisher-email.md").write_text("""# Pretend publisher email — draft only

**To:** submissions@example.invalid  
**Subject:** Formula Zero — focused PC arcade-racing concept from V.L. Illustrations

Hello Publisher Team,

V.L. Illustrations would like to introduce Formula Zero, an all-ages arcade racer built around a simple hook: speed is only half the battle. Players race a focused circuit, collect limited-use gadgets, and decide when to attack, dodge, or save an item. Driving skill remains the main path to winning.

Our proposed first release is intentionally scoped: one polished starter circuit, responsive arcade driving, one AI rival, a small missile/defensive-gadget set, readable attack warnings, keyboard and controller support, and a complete race/results/restart flow.

Our current business model is a $14.99 one-time PC purchase, with Steam as the proposed first storefront. The working development-and-release estimate is $34,661, including a 10% contingency. These are planning estimates, not a production quote or a claim that a playable build is finished.

Before full production funding, we would validate the core loop with a short prototype and a ten-player test. We would welcome a discussion about scope, funding milestones, and the evidence a publisher would need before considering a partnership.

Thank you for your time,

V.L. Illustrations  
Formula Zero project team  
press@vl-illustrations.example

*Fictional publisher placeholder. This email is not addressed to a real person and has not been sent.*
""", encoding="utf-8")

    (RELEASE / "release-checklist.md").write_text("""# Release checklist — exactly nine actions

## Before release (3)

1. **Approve the release candidate.** Complete the keyboard/controller matrix, finish a full race, verify results/restart, and resolve every blocker or critical bug. Confirm that the one-track/two-gadget scope has not expanded.
2. **Finish the store and legal/safety information.** Review screenshots, the $14.99 one-time price, PC requirements, accessibility notes, privacy statement, support link, age/content information, and refund route. For a first Steam release, include the platform's lead time: the official Steam Direct page describes a 21-day waiting period and a publicly visible Coming Soon page for at least two weeks before release.
3. **Prepare operations.** Back up the release build and store assets, prepare the known-issues list and FAQ, check support coverage, and stage the announcement and labeled concept ad. Do not use concept footage as proof of finished gameplay.

## On release day (3)

4. **Verify the live build.** Install from the storefront on a clean test PC, launch a race, test a gadget, finish, view results, and restart.
5. **Publish the approved announcement and store information.** Confirm price, features, platform, screenshots, and support links match the shipped build; concept material stays labeled.
6. **Monitor and record.** Check store/community reports during staffed hours, acknowledge urgent problems, and never request passwords, payment details, or personal information in public comments.

## First week after release (3)

7. **Triage player reports daily.** Group duplicates, label severity and affected version/platform, acknowledge blockers, and share a known-issues note.
8. **Test a focused hotfix.** Reproduce the highest-impact issue, verify the fix on keyboard and controller, run a regression race, and keep a rollback copy.
9. **Communicate and review.** Publish a short status/patch note, answer common questions, and review only aggregated sales/crash/report trends to decide the first update priority.

*This is a hypothetical checklist. No account is opened and no release step is carried out.*
""", encoding="utf-8")

    (SUPPORT / "faq.md").write_text("""# Formula Zero — five player FAQs

### 1. What do I do in a race?
Drive the circuit, complete the laps, and finish ahead of the rivals. Use the racing line and position awareness; gadgets create opportunities but do not replace driving skill.

### 2. How do the gadgets work?
The planned first release includes a limited-use missile and an arc shield. Pickups and warnings are shown with both text/icons and color cues. Ammo/cooldowns and a dodge opportunity are intended to keep attacks fair.

### 3. Does Formula Zero have online multiplayer?
Online multiplayer is not promised for the first release. The plan focuses on a polished core race, AI rival, local play, and complete results/restart flow. Any online mode would need separate design, testing, privacy and support planning.

### 4. What controls and accessibility options are planned?
Keyboard and controller support are planned, with remappable controls, readable/scalable interface text, and warnings that use icons/shapes as well as colors. The final options would be verified during accessibility testing.

### 5. How do I report a crash or request a refund?
Use the bug-report form in the support kit and include the game version, platform, and steps to reproduce. Never include passwords or payment details. Purchase/refund requests should go through the storefront’s official support process, not a community moderator.
""", encoding="utf-8")

    (SUPPORT / "bug-report-form.md").write_text("""# Formula Zero — bug report form

Please share only information needed to reproduce the issue. Do not include your real name, home address, passwords, payment information, private messages, or unrelated personal information.

- **Game version:**
- **Platform / operating system:**
- **Input method:** keyboard / controller / both
- **Where did it happen?** menu / race start / driving / gadget / results / restart / other
- **What happened?** (short description)
- **Steps to reproduce:** 1. ___ 2. ___ 3. ___
- **What did you expect to happen?**
- **What actually happened?**
- **How often?** every time / sometimes / once
- **Severity:** blocker / major / minor / visual
- **Optional screenshot or short clip:** (please remove names or notifications first)
- **Optional reply address:** only if you want a direct response; leave blank otherwise

**Consent:** I understand the optional reply address is used only to answer this report. I can submit the report without it.

**Support note:** Do not send crash dumps that contain account tokens, personal files, or unrelated device information. The support team may ask for a smaller redacted log if needed.
""", encoding="utf-8")

    (SUPPORT / "help-reply-template.md").write_text("""# Short player-support reply template

Hi there,

Thanks for reporting this. I’m sorry it interrupted your race.

We’ve logged the issue as **[issue ID / short title]** for **[game version / platform]**. The next step is **[reproduction or test being done]**. We do not have a confirmed fix date yet, but we’ll update the known-issues page when we have verified information.

You do not need to send passwords, payment information, your real name, or other personal details. If we need more information, we’ll ask only for the steps and version details needed to reproduce the problem.

Thanks for helping us improve Formula Zero,  
V.L. Illustrations Player Support
""", encoding="utf-8")

    (SUPPORT / "community-rules.md").write_text("""# Formula Zero community — three rules

1. **Be respectful.** No harassment, hate, threats, bullying, or targeting players. Critique the game or an idea, not a person.
2. **Keep posts useful and safe.** Use the right help/bug channel, avoid spam and spoilers without warnings, and never post passwords, payment details, private contact information, or someone else’s personal data.
3. **Keep feedback honest and age-appropriate.** No cheating/exploit instructions, impersonation, or misleading claims that concept footage is real gameplay. Moderators may remove posts or pause access to keep the community safe.

Moderators should explain actions calmly, document serious incidents, and escalate platform-policy violations through the platform’s own reporting tools. Community participation is optional; players can still use the game FAQ and support information without joining Discord.
""", encoding="utf-8")

    (SUPPORT / "first-update-plan.md").write_text("""# First update plan — version 1.0.1

**Target window:** within the first two weeks after launch, only if a verified issue warrants an update. Do not promise a calendar date before the bug list is understood.

## Goals
1. Fix the highest-severity crash, save, control, or race-progression issue confirmed by QA.
2. Improve any repeatedly misunderstood warning, pickup, or results message using player reports.
3. Adjust a gadget cooldown/impact only when repeated race tests show an unfair outcome.

## Process
- Player support groups duplicates and records the game version/platform.
- QA reproduces the top issue and gives it a severity.
- Programmer makes the smallest safe fix; designer/art/audio review any player-facing change.
- QA regression-tests start, laps, AI rival, pickup, missile, arc shield, finish, results, restart, keyboard and controller.
- Producer approves the update only when it fixes the issue without breaking the race flow.
- Publish concise patch notes and retain a rollback build.

## What will not be in the first update
No new track, weapon, paid item, online mode, or career progression. First update effort goes to stability, clarity, accessibility, and fairness rather than expanding scope.
""", encoding="utf-8")

    (SUPPORT / "accessibility-and-data.md").write_text("""# Accessibility, data needs, and player privacy

## Three player-friendly options

1. **Readable interface:** scalable HUD/menu text, high contrast, and captions/subtitles for important audio warnings. Players should not need to hear a cue to understand a threat.
2. **Color-safe signals:** warnings and pickups use a distinct icon/shape plus a text label and direction marker, not color alone. This supports players with different color-vision needs and improves quick recognition.
3. **Remappable controls:** players can remap keyboard and controller inputs, with a simple control preset and a reduced-input assist option for steering/handling if testing supports it.

These choices support the existing Studio 01 requirement for readable feedback and keyboard/controller support. The text-size and input-assist details are proposed additions to verify in testing.

## Data the game actually needs

- Local settings: selected controls, audio/accessibility settings, and local progress/results needed to resume or replay.
- Basic technical diagnostics, **only with clear notice/opt-in**: game version, operating system/platform category, error code, and a redacted crash trace needed to reproduce a crash.
- Player-submitted bug report: steps, version, platform, severity, and optional screenshot/clip. Optional reply email only when the player requests a reply.

## Data deliberately not collected by the game

No real name, exact home address, precise location, contact list, advertising ID, microphone/voice recording, biometric data, passwords, payment card/bank information, or continuous activity tracking. Steam handles its own account and payment processes; the fictional studio does not store card data.

## Retention and access

Keep an optional crash report only as long as needed to diagnose the issue, with a proposed 30-day rotation. Keep a support report and optional reply address for up to 90 days after resolution, then delete or anonymize it. Limit access to QA and player support staff who need it. Redact tokens and identifiers from logs before review.

## One privacy risk and why minimal data matters

A bug report or crash log can accidentally contain a username, account token, file path, or other identifying detail. If the studio collects more than it needs, a leak or mistaken public post can expose players to spam, account compromise, harassment, or unwanted identification. The team therefore requests only version/platform/steps, makes contact information optional, redacts logs, limits staff access, and deletes reports on a schedule. Less stored data means less data that could be exposed.

Social platforms have their own accounts and privacy rules. Joining TikTok or Discord is optional and must never be required to play or request basic support. Moderators should not ask players to reveal personal information in public channels.
""", encoding="utf-8")

    (OUT / "publisher-challenge.md").write_text("""# Doubtful publisher review — simulated Q&A

This is an AI-simulated publisher review for the assignment, not a real meeting or publisher endorsement.

### Publisher: “You have a $34,661 budget, but where is the playable game?”
**V.L. Illustrations:** There is no finished playable build yet, and we are not presenting concept art as gameplay. The budget is a proposal for a scoped production plan. We would fund a short prototype first and use Task 3 as a decision gate before committing the full production budget.

### Publisher: “Why should an unknown studio charge $14.99?”
**V.L. Illustrations:** The one-time premium model is simple and avoids selling weapon strength or creating a permanent cosmetics pipeline. We would not claim the price is validated until players have tried the prototype and reviewed the feature list. The price is a testable plan, not a proven market result.

### Publisher: “Your break-even target is over 3,300 copies. What if you sell fewer?”
**V.L. Illustrations:** The base scenario requires 3,304 copies at the simplified 70% retained share. The stress case requires 4,448 copies. We cannot guarantee either result. We would keep the $3,151 contingency reserved, use a PC-first launch, track only aggregate sales/feedback, and avoid committing to console costs until the PC release shows that the game has an audience.

### Publisher: “Why Steam first if the original audience includes consoles?”
**V.L. Illustrations:** PC first is a release sequence, not a change to the long-term audience. One storefront and one PC release process reduce launch complexity. Keyboard and controller support are still required. Console versions would be evaluated after stability, player interest, and a separate certification budget are demonstrated.

### Publisher: “How will you know the weapons are fun rather than unfair?”
**V.L. Illustrations:** Every attack has a visible warning, limited ammo/cooldown, and counterplay. The team will repeat race tests, ask players to explain what the cues mean, and reduce effect strength or add warning time if the same confusion appears repeatedly.

### Publisher: “Why collect player data at all?”
**V.L. Illustrations:** The game does not need a real name or location to run. Optional crash diagnostics and a voluntary bug report give QA enough information to reproduce technical problems. Optional contact information is used only when a player asks for a reply and is deleted after the support period.

## Weak part selected and improved

**Weak part:** demand is not validated. At this planning stage, the studio has no finished prototype, no real player survey, and no sales history. The break-even calculation is a model, not evidence that 3,304 copies will sell.

**Improvement added:** make the ten-player prototype test a formal funding gate in team-and-schedule.md. Proposed success targets are: 8/10 testers can explain the core race loop; 7/10 understand the missile/arc-shield decision; no blocker prevents a complete race. If those targets are missed, the team revises the prototype and repeats the test before full production spending.

This improves the plan because the studio learns whether the core idea is understandable before it commits the larger budget. The gate does not guarantee commercial success, but it reduces the risk of building an unclear game.
""", encoding="utf-8")

    (OUT / "presentation-notes.md").write_text("""# STUDIO 03 — final presentation talking points

## Our decisions
- Keep the eight Studio 01 jobs and twelve tasks, with 700 estimated team labour hours over a 17-week plan plus platform lead time.
- Preserve the deliberately small first release: one starter circuit, one AI rival, a missile and arc shield, clear counterplay, and a full race/results/restart loop.
- Budget estimate: $34,661, including a 10% contingency. People/time is the largest cost at $26,960.
- Price: $14.99 one-time purchase. Steam PC first; consoles are a later stage.
- Base break-even: 3,304 copies. Conservative stress-test break-even: 4,448 copies.
- Use TikTok for short-form discovery and optional Discord for moderated community/support.
- Keep privacy simple: local settings and progress, optional redacted crash diagnostics, optional bug report contact only when a reply is requested.
- First update focuses on verified bugs, clarity, control and balance—not new content.

## One decision to explain
The $14.99 premium model was chosen over free-to-play cosmetics because Formula Zero is not planned as a live-service game. A one-time purchase is easier to explain, avoids selling competitive advantages, and does not require a constant cosmetic-content pipeline.

## One risk to acknowledge honestly
There is no playable prototype or real market test yet. The ten-player prototype gate is therefore a required step before the full production budget is committed.

## What is fictional
The team, budget, hours, wage assumptions, price, store terms, sales scenarios, marketing accounts, publisher contact, release date, and game features are all planning examples. No money is spent, no accounts are opened, and no announcement or email is sent.
""", encoding="utf-8")

    (SALES / "store-page.html").write_text("""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Formula Zero — Fictional Store Page</title>
<style>
:root{--bg:#0b121c;--panel:#121d2b;--red:#f0443e;--white:#f3f5f7;--silver:#b7c2ce;--cyan:#54d9e8}
body{margin:0;background:var(--bg);color:var(--white);font:16px/1.55 Arial,sans-serif}
main{max-width:1120px;margin:auto;padding:32px}
h1{font-size:58px;line-height:1;margin:6px 0;color:var(--red)}
h2{font-size:23px;margin:0 0 12px}.muted{color:var(--silver)}
.grid{display:grid;grid-template-columns:1.6fr 1fr;gap:24px;margin:24px 0}
.card{background:var(--panel);border:1px solid #314154;border-radius:16px;padding:22px}
img{width:100%;border-radius:12px}.tag{font-weight:bold;color:var(--cyan)}
.price{font-size:30px;color:white;background:var(--red);border-radius:12px;padding:12px 18px;display:inline-block}
video{width:100%;background:black;border-radius:12px}
ul{padding-left:22px}footer{font-size:13px;color:var(--silver);margin-top:30px}
@media(max-width:760px){.grid{grid-template-columns:1fr}h1{font-size:42px}}
</style></head>
<body><main>
<p class="tag">V.L. ILLUSTRATIONS · FICTIONAL STORE PAGE CONCEPT</p>
<h1>FORMULA ZERO</h1>
<p class="muted">Speed is only half the battle.</p>
<p>Formula Zero is an all-ages arcade racer where circuit driving meets tactical vehicle gadgets. Take a clean racing line, collect a limited-use missile, decide when to attack, and dodge a rival’s incoming shot. Driving skill remains the main path to the finish.</p>
<img src="../ads/02-wide-ad.png" alt="Formula Zero wide promotional concept image">
<div class="grid">
<section class="card">
<h2>Concept trailer</h2>
<video controls poster="../ads/01-vertical-ad.png"><source src="../ads/04-18-second-concept-ad.mp4" type="video/mp4">Your browser does not support MP4 playback.</video>
<p class="tag">AI GAMEPLAY CONCEPT — NOT A PLAYABLE GAME</p>
</section>
<aside class="card">
<p class="price">$14.99 · planned one-time price</p>
<p><b>Planned device:</b> PC (Steam first)</p>
<p><b>Genre:</b> Arcade racing / vehicle combat</p>
<h2>Why play?</h2>
<ul>
<li>Responsive arcade racing on one focused starter circuit.</li>
<li>Limited-use missile and arc shield create tactical choices.</li>
<li>One AI rival, readable warnings, keyboard and controller support, and a complete race/results/restart flow.</li>
</ul>
<p class="muted">No pay-to-win purchases. Online multiplayer, extra tracks, and career progression are not launch promises.</p>
</aside>
</div>
<h2>More concept art</h2>
<div class="grid">
<img src="../../02-art-and-video/art/04-character-ari-vega.png" alt="Ari Vega player driver concept">
<img src="../../02-art-and-video/art/07-object-arc-shield.png" alt="Arc shield gadget concept">
</div>
<footer>Fictional listing for a classroom assignment. Planned price and features are proposals, not a released product. No store account is connected and no purchase is possible. The video is labeled concept animation, not captured gameplay.</footer>
</main></body></html>
""", encoding="utf-8")

def make_store_pdf():
    out = SALES / "store-page.pdf"
    ad = ADS / "02-wide-ad.png"
    vertical = ADS / "01-vertical-ad.png"
    p = canvas.Canvas(str(out), pagesize=(792, 612))
    p.setFillColor(HexColor(NAVY)); p.rect(0, 0, 792, 612, fill=1, stroke=0)
    p.setFillColor(HexColor(RED)); p.setFont("Helvetica-Bold", 11)
    p.drawString(34, 580, "V.L. ILLUSTRATIONS  /  FICTIONAL PC STORE LISTING")
    p.setFillColor(HexColor(WHITE)); p.setFont("Helvetica-Bold", 34)
    p.drawString(34, 535, "FORMULA ZERO")
    p.setFillColor(HexColor(SILVER)); p.setFont("Helvetica", 13)
    p.drawString(36, 510, "Speed is only half the battle.")
    p.drawImage(str(ad), 34, 250, width=490, height=245, preserveAspectRatio=True, anchor="c", mask="auto")
    p.drawImage(str(vertical), 555, 285, width=175, height=310, preserveAspectRatio=True, anchor="c", mask="auto")
    p.setFillColor(HexColor(RED)); p.setFont("Helvetica-Bold", 20)
    p.drawString(550, 245, "$14.99")
    p.setFillColor(HexColor(WHITE)); p.setFont("Helvetica-Bold", 13)
    p.drawString(550, 222, "PLANNED ONE-TIME PRICE")
    p.setFillColor(HexColor(CYAN)); p.setFont("Helvetica-Bold", 12)
    p.drawString(34, 210, "WHY PLAY")
    p.setFillColor(HexColor(WHITE)); p.setFont("Helvetica", 11)
    lines = [
        "Responsive arcade circuit racing with one focused starter track.",
        "Limited-use missile and arc shield create tactical choices.",
        "AI rival, clear warnings, keyboard/controller support, full results and replay."
    ]
    y = 188
    for line in lines:
        p.drawString(40, y, "- " + line)
        y -= 17
    p.setFillColor(HexColor(SILVER)); p.setFont("Helvetica", 8.5)
    p.drawString(34, 28, "PC / Steam planned first. Concept listing only; not a released or playable game.")
    p.drawString(34, 15, "AI GAMEPLAY CONCEPT — NOT A PLAYABLE GAME")
    p.save()

def main():
    vertical_ad()
    wide_ad()
    write_text_ad()
    duration = cut_concept_video()
    write_docs()
    make_store_pdf()
    print("STUDIO 03 docs and ads generated in:", OUT)
    print("Task labour hours:", 700)
    print("Vertical ad:", (ADS / "01-vertical-ad.png").stat().st_size)
    print("Wide ad:", (ADS / "02-wide-ad.png").stat().st_size)
    print("Concept ad duration:", f"{duration:.3f}")
    print("Store PDF:", (SALES / "store-page.pdf").stat().st_size)

if __name__ == "__main__":
    main()
