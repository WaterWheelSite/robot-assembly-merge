# Release, Legal and Production Plan

Standard-preset checklist-level output. Platform rules are owned by [`registers/policy-register.md`](registers/policy-register.md) and verified there with source URLs, dates, owners and next-review dates; this file consumes those `POL` IDs rather than duplicating the rules. Risks live in [`registers/risk-register.md`](registers/risk-register.md); decisions in [`registers/decision-log.md`](registers/decision-log.md); open questions in [`registers/open-questions.md`](registers/open-questions.md).

## 1. Policy register summary

`registers/policy-register.md` contains **16 rows** (`POL-001..016`) checked 2026-12-31, next review 2027-03-31: Google Play target API, Data safety, Families/content rating, billing (N/A — no IAP), store listing; Apple App Review Guidelines, App Privacy, age rating/Kids Category, current SDK requirement; Steam onboarding/review, content survey, store page assets; ESRB/IARC and PEGI rating guides; GDPR; COPPA; WCAG 2.2 AA baseline. Conservative values are used wherever a limit is uncertain; every row says "verify current platform policy" where applicable. **Re-verify all rows at build, beta and launch.** No ad network, ad SDK, analytics SDK, IAP library, account system or notification service is planned (`DEC-008`, `ASM-023`).

## 2. Production plan and scope

### 2.1 Launch scope (MVP)

**v1.0 launch scope (must ship):** 10 chapters (Workshop Prologue + 8 factory-wing chapters + Core finale), 30 chains, 180 Assembly Bench components, 49 Build Orders consuming 116 component requirements, 40 Repair Nodes, 10 abilities, 10 Robot Cards, 5 factory wings + Rivet's Workshop, 5 Memory Fragments, 2 complete endings with replay, 5 stations × 3 tiers, 5 keepsakes after all stations T3, 22 screens, tutorial, free Echo Hint/Undo/Bench Tidy, accessibility settings, English text, Android + iOS + Windows builds, 0 open P0/P1 defects. All story content, abilities and both endings are non-negotiable; accessibility and the no-ads/no-IAP/no-tracking/no-robot-neglect stance are non-negotiable.

**Cut list (only if schedule slips; each cut needs a DEC, re-run of `simulate_economy.py`/validators, and `economy.md`/`screens-and-ui.md` updates; cut in this order):**
1. **Free Roam Mode** (`STA-05 T1` effect) and **Rivet Notes** (`STA-05 T2`) — replace with cosmetic Test Floor art stages; Test Floor tiers remain visible upgrades without replay/commentary effect.
2. **Factory Gallery** (`STA-05 T3`) and **Robot Portraits** (`STA-03 T2`) — replace with cosmetic gallery text; station costs unchanged only if simulator still passes.
3. **Keepsake vignette playback** — keepsakes remain shelf items with text captions; no animated vignette.
4. **Robot Gallery** (`STA-03 T3`) — replace with extended Robot Card view.
5. **Keepsake count 5 → 3** — requires `economy.json` update and 10,000-run simulator re-run; never cut stations below 5.
6. **Bench Tidy once per chapter** (`STA-04 T2` effect) — replace with cosmetic Control Room stage.

**Never cut:** any of the 10 chapters, 10 abilities or 2 endings; Memory Fragments or MOTHER/Rivet reveals; tutorial; Echo Hint/Undo; the 4-layer wings or restored overlays; accessibility settings; no-ads/no-IAP/no-tracking/no-robot-neglect stance.

**Out of MVP and launch:** multiplayer/network, cloud sync/accounts, voice-over, additional languages, achievements/leaderboards, the optional post-launch Bonus Shift, photo mode, console ports, user-generated content, any social feature.

### 2.2 Post-launch backlog (optional; no live ops at launch)

| Update | Candidate content | Preconditions | Go / no-go rule |
|---|---|---|---|
| Update 1 (weeks 5-8 after launch) | Bug/polish patch + optional "Rivet Notes" text pack if cut or extended; localization feasibility audit | Stability P0/P1 = 0; review sentiment/feedback collected without in-game telemetry | Go only if launch stability holds and a new DEC approves scope; no new monetisation. |
| Update 2 (weeks 9-12) | Optional free/paid "Bonus Shift — Sprocket's First Day" (2-chapter short story starring Sprocket and the early Workshop; new lineages and abilities; requires new art/audio batch, content validation and new DEC) | Base game stable; player demand evident from reviews/playtest feedback; art budget secured | Go only with a new DEC, new IDs, re-run validators and policy review. |
| Update 3 (later, optional) | Localization pack (Spanish, French, German, Portuguese, Japanese) and store metadata | `OQ-009` resolved; font/glyph audit; pseudo-localization QA; budget approved | Go only after QA passes text-expansion tests on 150% and all screens. |

No daily login, streak, FOMO, limited-time event, robot maintenance/decay mechanic, paid random reward or ads may be added.

### 2.3 Definition of Done

- **Feature:** meets its linked `REQ-*` acceptance criteria, has unit/PlayMode or manual tests, passes accessibility modes, no P0/P1 defects, save/load covered, code reviewed, docs updated.
- **Chapter:** data passes `verify_content.py`; all Build Orders (and 116 component requirements) and Repair Nodes playable without hints and with hints; canonical replay and Golden Bolt boundary tests pass; every node's required ability is unlocked and hinted; narrative beats reviewed; screen/layout/audio/animation IDs present; human play check within expected time or DEC-adjusted; all text keyed.
- **Screen:** specified in `screens-and-ui.md`; all states and edge cases implemented; layout passes 5-resolution matrix at 100% and 150%; keyboard/gamepad focus order and ability palette work; reduced motion and sound-off verified; no baked text; no flat unshaded final rectangles.
- **Asset:** in `data/asset-register.csv`; has prompt in `asset-engine.md`; passes acceptance check in the actual Unity scene/camera; licence/provenance recorded; replaces any `TEMP-ASSET`; no existing IP/watermark/baked UI text/robot gore or horror imagery.
- **Build:** green pipeline (compile, tests, validators, size check), version/build number set, debug menu absent, save migration verified, no P0/P1, store build signed, release checklist complete.

### 2.4 Roles and responsibilities (RACI-style, small team)

| Role | Owns (A/R) | Consults / supports | Approval authority |
|---|---|---|---|
| Product owner / business owner | Scope, budget, price, business model, store submission, go/no-go | All roles | Final scope, budget and release decisions (`OQ-001..003`, `OQ-011`) |
| Creative director / game designer | Vision, mechanics, abilities, levels, economy, UX; `profile.md`, `mechanics.md`, `levels.md`, `economy.md`, `simulation.md` | Narrative, art, tech | Design decisions within approved scope (`DEC-004..007`, `DEC-010`) |
| Narrative lead | Story, cast, Memory Fragments, endings, localization keys; sensitivity review with advisor | Game designer, art | Narrative/copy lock (`OQ-014`) |
| Unity developer(s) | Architecture, systems, save, UI, ability palette implementation, tools, builds, performance | Designer, QA | Technical decisions (`DEC-015`, `OQ-005`) |
| UI/UX designer + art director / illustrator | Screens, visual identity, asset production/review, store art | Narrative, marketing | Art lock and asset acceptance (`OQ-006`) |
| Audio designer / composer | Music, SFX, mixing, haptics spec, loudness | Art/game designer | Audio asset acceptance (`OQ-008`) |
| QA / playtest lead | Test plan, automation, device matrix, playtest protocol, defect management | All | Quality sign-off and Gate 4/6 evidence |
| Producer / business manager | Schedule, vendors, budget tracking, licence register, milestone gates | All | Milestone exit and change control |
| Legal / privacy reviewer | Policy register, privacy, age rating, IP/trademark, contracts, AI disclosure | Product owner, producer | Legal/privacy sign-off (`OQ-007`, `OQ-010`, `OQ-012`, `OQ-015`) |

### 2.5 Milestones (all durations `ASM`, overlapping allowed; 9-11 months to launch)

| Milestone | Duration | Deliverable | Exit criteria | Dependencies |
|---|---|---|---|---|
| M0 Build-start gate | 1 week | Signed design baseline, repo/pipeline, Unity patch pinned, assumptions confirmed | `OQ-001..003`, `OQ-005` resolved; P0/P1 design gaps closed; prototype criteria agreed | This package; product owner |
| M1 Greybox prototype | 2 days build + 3 days test | CH-02 greybox slice (`ASM-021`) with 3 lineages, 5 Build Orders of 2-3 components, Factory Gate, 4-node Quiet Assembly Line run using Patch-Up and Sky Scout, Memory Fragment stub, tutorial prompts, Shift Report | Runs on Windows + one phone; 5 target players tested against Gate 4 thresholds (`OQ-004`); result PASS/REVISE/HOLD/CANCEL | M0 |
| M2 Vertical slice | 6 weeks | CH-01 + CH-02 fully art/audio-polished; 22-screen navigation shell; save, settings, accessibility, first station tiers, ability palette for 2 abilities | Gate 4 revised result PASS; technical/performance spike passes budgets; art/audio pipeline proven on 2 chapters | M1 |
| M3 Content production A | 8 weeks | CH-03..CH-06 (Assembly II, Labs I/II, Tunnels I) art, audio, story, tests, abilities Machine Whisper/Floodlight/Memory Song/Magnet Pull | All four chapters pass validator, human play check, device timing; no new P0/P1 | M2 |
| M4 Content production B | 8 weeks | CH-07..CH-10, remaining abilities (Tunnel Bore/Magnetic Guard/Lift Up/Spark Link), all 5 stations, 5 keepsakes, archives tabs, both endings | All 10 chapters/stations/keepsakes implemented; content feature-complete; economy re-simulated PASS | M3 |
| M5 Alpha / content lock | 3 weeks | Full game from New Game to both endings; localization keys locked; no placeholder art | All content in build; 0 open P0; P1 burn-down plan; accessibility modes functional; sensitivity review done | M4 |
| M6 Beta / playtest round | 4 weeks | Beta build, content-round playtest (5-8 players incl. 2 accessibility/low-skill testers), device matrix, 30-min soak, save migration tests | Gate 4 & 6 criteria met or documented fixes retested; store assets/screenshots/trailer captured; policy re-check | M5 |
| M7 Limited-region launch / demo | 2-4 weeks | Windows demo/Next Fest and/or limited Android region, store review submissions | Platform vitals ≥99.5% crash-free, store rating ≥4.0 (`ASM`), refund rate <8%, no P0/P1; go/no-go | M6 |
| M8 Launch | 2 weeks | Global release Android/iOS/Windows; launch checklist complete | All `POL` rows re-verified; store pages live; support ready; ethics/licence sign-off complete | M7 |
| M9 Post-launch 90 days | 90 days | Hotfixes, tuning patches, optional updates 1-2 | P0/P1 response within 48 h (`ASM`); review response within 3 business days (`ASM`); stability maintained | M8 |

**Work breakdown / communication:** weekly design-tech-art sync; daily async build status in final 8 weeks; QA build every Friday from M2 onward; playtest notes stored without personal data; document change control through `registers/decision-log.md` and re-run of affected validators/tests.

### 2.6 Budget/cost assumptions (`ASM`, verify with vendors)

**Planning envelope USD 180,000-280,000 over 9-11 months** (`ASM-010`). No external funding, publisher or ad revenue is assumed.

| Cost line | Low | High | Notes |
|---|---|---|---|
| Engineering (Unity dev, tools, builds, QA automation) | $78,000 | $115,000 | 1.5 dev FTE blended over ~10 months; regional rate assumptions |
| Art/UI/illustration + review | $44,000 | $72,000 | 180 components, 12 characters, 5 wings, Workshop, UI; hybrid in-house/AI-assisted with human polish (`OQ-006`) |
| Audio composition + SFX + mixing | $12,000 | $20,000 | 27 music cues, 65 SFX bases / 126 variants; contract composer/designer (`OQ-008`) |
| Design, narrative, production (part-time) | $14,000 | $24,000 | 0.5 design + 0.3 narrative + 0.3 producer FTE blended |
| QA / playtest / device access / accessibility testers | $10,000 | $16,000 | 5+5-8 playtest participants, 3 device classes, incentives modest |
| Tools, fonts, store fees, QA devices, localization/legal review, contingency | $22,000 | $33,000 | Fonts free OFL; store fees, one low/mid/high device, trademark search, legal review, 10% contingency |

Vendor quotes, platform fees and any AI-tool subscription must be recorded in the licence register and actuals tracked by producer; assumptions change → update `ASM-010` and budget sheet.

### 2.7 Build-start gate

Design baseline signed off (this package + resolves `OQ-001..003`, `OQ-005`), no P0/P1 design gaps, prototype pass criteria agreed, repository/branch/CI and asset storage ready. Any scope change after sign-off goes to the Decision Log and re-runs affected requirement, traceability, validator and test review. Gate 4/6 statuses are `HOLD` until build evidence exists (`DEC-018`).

## 3. Store and launch assets

### 3.1 Platform checklist

| Platform | App icon | Feature/cover image | Screenshots | Video | Short/long description | Keywords/category | Age rating | Submission notes |
|---|---|---|---|---|---|---|---|---|
| Google Play (Android) | 512×512 PNG 32-bit with alpha (`AST-STORE-001` resized; verify current Play spec) | 1024×500 PNG/JPEG (`AST-STORE-007`) | At least 2 phone landscape screenshots, 1920×1080 source (`AST-SHOT-001..008`), real gameplay only; verify current count/size | Optional preview video, 30 s (`AST-VIDEO-001`), verify current | Short ≤80 chars, full ≤4000 chars (verify current limits) | Adventure/Puzzle/Casual; keywords in listing | IARC questionnaire; expected E / E10+ / PEGI 3-7-equivalent; no ads/IAP | AAB, target API current, Data safety "no data collected", privacy URL, content rating certificate; verify current platform policy |
| Apple App Store (iOS) | 1024×1024 PNG in asset catalog (`AST-STORE-001`; no transparency) | Optional promo art (`AST-STORE-002`) | Required iPhone/iPad sizes from real build (`AST-SHOT-001..008` at required device aspect; verify current list) | Optional app preview 15-30 s (`AST-VIDEO-001`) | Promotional text ≤170 chars, description ≤4000 chars, What's New (verify current limits) | Games > Adventure / Puzzle; keywords ≤100 chars (verify current) | Age rating questionnaire; expected 4+/9+; not Kids Category unless `OQ-012` says so | App Privacy "Data Not Collected"; no IAP; current SDK/Xcode; privacy URL; landscape only; verify current platform policy |
| Steam (Windows) | N/A (client icon) | Main capsule 1232×706 (`AST-STORE-006`), header 920×430 (`AST-STORE-004`), small 462×174 (`AST-STORE-005`), library 600×900 (`AST-STORE-003`), library hero 3840×2160 (`AST-STORE-008`); verify current sizes | ≥5 real gameplay screenshots 1920×1080 (`AST-SHOT-001..008`), no text baked | Trailer 30 s (`AST-VIDEO-001`), optional | Short/long description; What's New template | Adventure, Indie, Casual; tags like Story Rich, Puzzle, Relaxing, Automation, Cute, Robots; verify current taxonomy | Content survey: mild emotional themes, no violence/sex/drugs/gambling | Steamworks onboarding/review, build depot, store page review, EULA/privacy URL; verify current fees and review timing |

All store artwork is **text-free generated art** (`AST-STORE-001..010` prompts in `asset-engine.md` Batch 5); the localized wordmark is composited in a layout tool using the licensed fonts (`AST-FONT-001/002`). Screenshots and trailer must be captured from the real build (`AST-SHOT-001..008`, `AST-VIDEO-001`, source-only). No mock-up may be presented as gameplay.

### 3.2 Store copy and metadata (English draft; no guaranteed claims)

- **Title:** Robot Assembly Merge — The Robots Nobody Wanted (working title; trademark clearance required `OQ-007`).
- **Short description (≤80 chars):** "Assemble forgotten robots into friends and repair a sleeping factory." (69 characters)
- **Feature bullets:**
  1. Merge Frame, Parts and Core components into 49 multi-part Build Orders and bring 10 quirky robot friends to life — Patch, Skylark, Echo, Glow, Hum, Tug, Grit, Bumper, Lift and Rivet, Whole.
  2. Use each friend's real ability in 2.5D factory wings: rebuild catwalks, scout high gaps, whisper to forgotten machines, floodlight dark labs, open resonance locks, move scrap carts, bore rubble, shield friends, lift shutters and link every voice to MOTHER's core.
  3. Restore five vast factory wings and Rivet's Workshop across 10 hand-crafted chapters, uncovering five Memory Fragments about MOTHER, the humans who left and why the robots were left behind.
  4. Discover why the robots were abandoned and choose between two complete endings — give MOTHER the freedom to be imperfect, or shut her down with grace.
  5. No fail states, no timers, no energy, no ads, no in-app purchases and no tracking — play offline at your own pace.
  6. Your robot friends never decay, never hunger and never beg; build, repair and befriend at your own pace.
- **Long description (draft):** "Rivet wakes in a quiet corner of Halcyon Works, a vast abandoned factory full of unfinished robots. With Sprocket, a small rule-following hover-drone, Rivet discovers a magnetic gift: loose Frames, Parts and Cores can be merged on the Assembly Bench into entirely new machines — and every new machine is a friend with a fear, a quirk and a real ability. Build Patch from a cleaning bot and a construction arm, give Skylark old security plating and wobbly wings, and let Echo's dish-headed curiosity wake forgotten conveyors. Each assembled friend joins a 2.5D factory run: Patch-Up rebuilds broken catwalks, Sky Scout crosses high gaps, Machine Whisper wakes dormant lifts, Floodlight reveals hidden glyphs, Memory Song opens resonance locks, Magnet Pull moves scrap carts, Tunnel Bore clears rubble, Magnetic Guard shields friends through spark fields, Lift Up raises great shutters and Spark Link brings every voice to MOTHER's core. Restore five factory wings and Rivet's Workshop, uncover five Memory Fragments, and learn the truth: the robots were not thrown away. MOTHER ordered their memories erased because feelings looked like a defect — and Rivet was the first independent robot, whose original core holds the truth. At the heart of the factory, choose how the story moves forward. *Robot Assembly Merge — The Robots Nobody Wanted* is a warm retro-futurist puzzle adventure about friendship, second chances and imperfect choices: 10 chapters, 30 merge chains, 180 components, 49 Build Orders, 10 robot abilities and two complete endings. No fail states, no timers, no energy, no ads, no in-app purchases and no tracking."
- **What's New template:** "Patch {version} — {summary}. Includes {fixes/features}; thank you for playing. Save-compatible with previous versions." (No invented urgency or apology.)
- **Keywords (draft):** cozy game, merge puzzle, robot game, story rich, relaxing game, family friendly, offline game, no ads, crafting puzzle, cute robots.
- **Category:** Games > Adventure / Puzzle / Casual (store categories vary; verify current taxonomy per platform).
- **Differentiation:** merge games usually stop at the order board; here every assembled robot is a character with a real ability that changes how the next 2.5D factory run is explored and repaired, and the factory itself is a gentle mystery about a flawed protector AI who erased memories out of fear. The premium no-ads/no-timer/no-energy/no-robot-neglect design is part of the promise. No competitor names or unverifiable claims in public copy.
- **Review response tone:** warm, specific, never argue; never promise features/dates; route bugs to support and fixes.
- **Trademark/similarity summary:** working title contains generic genre words ("Robot", "Assembly", "Merge") and a common English phrase ("The Robots Nobody Wanted"); character names include common words ("Rivet", "Echo", "Patch", "Glow", "Bumper", "MOTHER"). No clearance search has been performed. `OQ-007`/`RSK-008`: run USPTO/EUIPO/UKIPO/App Store/Google Play/Steam searches for "Robot Assembly Merge", "The Robots Nobody Wanted", "Halcyon Works" and character names; rename via DEC if conflict; never use existing characters, logos, music or art. `DEC-019`.

### 3.3 Screenshot plan (captured from real build)

| ID | Capture | Orientation / size | Caption (English) | Feature proved | Owner |
|---|---|---|---|---|---|
| `AST-SHOT-001` | Rivet's Workshop restored with stations lit and Work Board visible | Landscape 1920×1080 | "A tiny workshop for the robots nobody wanted." | Workshop, stations, Work Board | QA/art |
| `AST-SHOT-002` | Assembly Bench mid-chapter with 3 lineages, multi-part Build Order cards and Workshop preview | Landscape 1920×1080 | "Merge Frames, Parts and Cores into new friends." | Assembly Bench, Build Orders | QA/art |
| `AST-SHOT-003` | Patch using Patch-Up to rebuild a broken catwalk in the Quiet Assembly Line | Landscape 1920×1080 | "Every friend has a gift that repairs the factory." | Build Order→ability payoff | QA/art |
| `AST-SHOT-004` | Abandoned Laboratories + Memory Fragment card/caption (no ending spoilers) | Landscape 1920×1080 | "Every wing remembers something." | Exploration, Memory Fragments | QA/art |
| `AST-SHOT-005` | Maintenance Tunnels with Tug's Magnet Pull moving a heavy scrap cart | Landscape 1920×1080 | "Friends with surprising abilities." | Ability variety | QA/art |
| `AST-SHOT-006` | MOTHER's Tower with Bumper's Magnetic Guard carrying friends across a spark field | Landscape 1920×1080 | "Rebuild a factory, one robot at a time." | Later-wing spectacle | QA/art |
| `AST-SHOT-007` | Final choice FREE/OFF cards (premise-level reveal only) | Landscape 1920×1080 | "One question. Two complete endings." | Final choice, no good/bad framing | QA/art |
| `AST-SHOT-008` | Rivet's Workshop fully restored + Lucky Shelf | Landscape 1920×1080 | "Watch your workshop come home with every friend." | Completion, keepsakes | QA/art |

Screenshot order: 002 (core loop) → 003 (hook) → 005 → 001 → 004 → 006 → 008 → 007. First screenshot must show real Assembly Bench gameplay + Workshop preview. No misleading rewards; captions localized for future languages.

### 3.4 Preview video storyboard (30 s; real build capture; English captions)

| Time | Visual (real gameplay only) | On-screen text | Audio / music | Purpose |
|---|---|---|---|---|
| 0-3 s | Quiet dark factory floor with rows of dormant friendly robot silhouettes; a tiny lens lights up (Rivet) | "The robots were left behind." | Soft factory hum + single kalimba note | Hook in first 3 s; gentle mystery |
| 3-8 s | Assembly Bench: Scrap Hoppers pop Loose Bolts, matching pieces merge Tier 1→6, Patch's Build Order completes and Patch hops out | "Merge what's left. Make a new friend." | Bench theme `MUS-004`-style build; spark pops C5-E5-G5 | Core mechanic + Build Order payoff |
| 8-13 s | Factory Gate opens; Rivet runs in; Patch uses Patch-Up to weld a broken catwalk and warm lamps come on | "Use their gift to repair the factory." | `SFX-RUN-001`, wing theme swell | Unique robot-ability hook |
| 13-19 s | Fast montage of Skylark's Sky Scout, Echo's Machine Whisper, Glow's Floodlight, Hum's Memory Song and Tug's Magnet Pull | "Rebuild a factory, one friend at a time." | Wing signature instruments interleave | Variety + growth |
| 19-24 s | MOTHER's calm lens, Rivet and friends linked by threads of light, FREE/OFF cards appear; no ending spoilers | "One question. Two complete endings." | Quiet celesta, soft warm chord | Emotional climax, agency |
| 24-30 s | Text-free key art `AST-STORE-002` with title/wordmark composited; platform availability line | "Robot Assembly Merge — The Robots Nobody Wanted" + "Out now" only when true; no fake countdown | `MUS-024/025`-style warm resolve | Title recall; honest CTA |

Audio: original cues from the game; captions burned/subtitled; no copyrighted music; no fake gameplay. Trailer thumbnail `AST-STORE-010`.

### 3.5 Store asset list

| File name (proposed) | Asset ID | Dimensions | Format | Size limit rule | Locale | Owner | Status |
|---|---|---|---|---|---|---|---|
| `store_icon_1024.png` | `AST-STORE-001` | 1024×1024 | PNG, no alpha (Apple) / alpha allowed Play | Verify current store limit | Neutral (emblem only) | Art lead | Prompt ready; production pending |
| `store_keyart_1920x1080.png` | `AST-STORE-002` | 1920×1080 | PNG sRGB | ≤ current store limit; no baked text | Neutral art; wordmark overlay per locale | Art lead | Prompt ready |
| `steam_library_600x900.png` | `AST-STORE-003` | 600×900 | PNG | Verify current Steam limit | Neutral | Art lead | Prompt ready |
| `steam_header_920x430.png` | `AST-STORE-004` | 920×430 | PNG | Verify current | Neutral | Art lead | Prompt ready |
| `steam_small_462x174.png` | `AST-STORE-005` | 462×174 | PNG | Verify current | Neutral | Art lead | Prompt ready |
| `steam_main_1232x706.png` | `AST-STORE-006` | 1232×706 | PNG | Verify current | Neutral | Art lead | Prompt ready |
| `play_feature_1024x500.png` | `AST-STORE-007` | 1024×500 | PNG/JPEG | Verify current | Neutral | Art lead | Prompt ready |
| `press_hero_3840x2160.png` | `AST-STORE-008` | 3840×2160 | PNG | Press kit | Neutral | Art lead | Prompt ready |
| `store_banner_1600x900.png` | `AST-STORE-009` | 1600×900 | PNG | Verify current | Neutral | Art lead | Prompt ready |
| `trailer_thumb_1280x720.png` | `AST-STORE-010` | 1280×720 | PNG/JPEG | ≤2 MB recommended | Neutral | Art lead | Prompt ready |
| `screenshot_01..08.png` | `AST-SHOT-001..008` | 1920×1080 source | PNG | Real build capture | Captions localized at store upload | QA/art | Source only — capture pending |
| `trailer_30s.mp4` | `AST-VIDEO-001` | 1920×1080, 30 s | MP4 H.264 | Verify current store limit | Captions English launch | Producer/editor | Source only — capture pending |

## 4. Soft-launch, launch and 90-day plan

### 4.1 Limited-region launch / demo (2-4 weeks, `ASM-019`)

- **Approach:** premium mobile has limited soft-launch tooling; use a 2-4 week limited-region Android launch (e.g., Canada/Australia/New Zealand, final markets confirmed by product owner) and/or a Windows Steam demo/Next Fest build covering CH-01 + CH-02. No in-game telemetry exists, so metrics come from platform dashboards (installs, crash-free sessions/vitals, ratings/reviews, refunds, demo wishlists) and opt-in post-playtest interviews.
- **Sample/traffic (`ASM`):** at least 1,000 Android installs and 30+ store reviews, or 5,000 Steam demo players and 200+ wishlists, before go/no-go; adjust with product owner.
- **Decision gates (`ASM`, platform reports only):** **Proceed** if crash-free users ≥99.5%, store rating ≥4.0, refund rate <8%, zero P0/P1 and playtest Thank You Test ≥4/5; **Tune** if rating 3.5-3.9 or playtest feedback indicates confusing Build Orders or ability nodes — fix, rebuild, re-test; **Fix** if crash-free <99% or P0/P1 open — hotfix before further rollout; **Stop** if rating <3.0 or repeated complaint about core loop cannot be fixed within 2 weeks — return to design (DEC).
- **No in-game tracking:** no SDK, no analytics events, no consent flow; platform vitals/reports are governed by the stores. Privacy notice says no data collected by the game.

### 4.2 Launch/update checklist

- [ ] All store assets in every platform size/format; wordmark composited; no baked text errors.
- [ ] Store copy accurate, no guaranteed retention/revenue/addiction claims, no misleading screenshots.
- [ ] Privacy policy URL, terms/EULA (as required), Data safety/App Privacy answers, age-rating certificate, content descriptors complete.
- [ ] Policy register `POL-001..016` re-verified within 30 days of submission; owners/dates updated.
- [ ] Build signed, versioned, debug menu stripped, save migration verified on upgrade path, 30-min soak passed.
- [ ] Accessibility matrix (incl. sound-off, reduced motion, 150% text, ability palette by keyboard/gamepad) and device matrix passed; zero P0/P1 defects.
- [ ] Ethics audit all PASS; licence register complete; ownership contracts/AI disclosure addressed.
- [ ] Support contact, FAQ, review-response templates and incident runbook ready.
- [ ] Rollback plan: previous build and content bundle retained; staged rollout pause; hotfix pipeline tested.

### 4.3 90-day post-launch plan (rollback/kill-switch aware)

| Weeks | Focus | Activities | Evidence / metrics | Rollback / kill switch |
|---|---|---|---|---|
| 1-2 | Stabilise | Monitor platform crash vitals, reviews, refunds, support mail; hotfix P0/P1 within 48 h (`ASM`); respond to reviews within 3 business days (`ASM`) | Crash-free %, rating, P0/P1 count | Pause staged rollout; re-ship previous signed build; revert content bundle catalog. Offline game has no server kill switch. |
| 3-4 | Tune from feedback | Review pacing feedback (Tier 5-6 bench fatigue, Build Order clarity, ability-node clarity, hint clarity, text size, ending balance); make only data/copy/QoL fixes that preserve no-fail/no-purchase/no-robot-neglect design; re-run validators and simulator | Review themes, bug reports, opt-in playtest notes | Any tuning change behind a new DEC and versioned content bundle; can roll back to previous bundle. |
| 5-8 | Optional Update 1 | Stability polish + optional Rivet Notes text pack if cut or expanded; localization feasibility audit | Crash/rating trend, support volume | Staged rollout; pause/rollback as above; no server dependency. |
| 9-12 | Optional Update 2 + review | If evidence and budget support: Bonus Shift expansion (new DEC, new art/audio, validators) or localization; final 90-day satisfaction review | Review sentiment, sales, completion feedback; no in-game telemetry | Update 2 ships behind store staged rollout; reverting to previous build restores base game; all content remains offline. |

No seasonal events, limited-time offers, paid randomness or daily pressure are planned per `DEC-008`/`DEC-009`; any future proposal would need an ethics re-audit.

## 5. Legal, privacy and compliance

### 5.1 Ethics and policy summary

`ethics-audit.md` contains the full audit (`ETH-001..042` covering `EQ-01..EQ-21`), all PASS at design level with 0 open FIX; the Ethics Audit must be re-run on the build and any feature/copy/price change. No mechanic launches with an open FIX. Compliance sign-off owner: release/legal owner (name/date recorded at beta, currently unassigned).

### 5.2 Age rating and content descriptors

- **Target audience:** family-friendly **8+**, primary cozy sci-fi/robot/crafting/puzzle players 10-35, parent co-play welcome (`ASM-004`).
- **Expected ratings (not confirmed):** ESRB **E / E10+** for mild emotional themes; PEGI **3 or 7**; Apple age rating **4+ or 9+**; IARC equivalent. Final ratings depend on questionnaires; no guarantee.
- **Content descriptor prep:** *mild emotional themes* — a quiet factory of unfinished robots, a calm AI (MOTHER) who erased memories out of fear, a small robot discovering it was the first to ask "why", and a gentle choice about how the factory moves forward; *no violence* — no combat, weapons, blood, robot gore or peril; *no scary imagery/horror* — MOTHER is calm, geometric and lens-like, "shut down" is handled with grace and never shown as suffering or destruction, and both endings keep every robot alive and free; *no bad language*, *no sex/romance*, *no alcohol/tobacco/drugs*, *no gambling*, *no ads*, *no in-app purchases*, *no user-generated content*, *no sharing*, *no data collection*, *no robot hunger/neglect/death*.
- **Child-directed status (`OQ-012`):** currently treated conservatively as general 8+ family-friendly, not child-directed; no ads, IAP, external links, accounts, social features or data collection exist in either case. If child-directed is chosen, no code change is required beyond store listing/rating and parent-facing copy.

### 5.3 Privacy policy and data inventory

| Data item | Purpose | Required? | Legal basis | Collected from | Shared with | Retention | Deletion method | Consent category | Child rule |
|---|---|---|---|---|---|---|---|---|---|
| Local save file (`save.json`/backup) — game progress, settings, flags | Resume single-player progress on device | Not required to play; created automatically | N/A — processed only on-device; developer does not receive it | Device local storage only | No one | Until user deletes app data/uninstalls | Delete app data/uninstall; no account to delete | N/A — no consent needed (no transmission) | No personal data; same rule |
| No account, email, name, contacts, location, photos, microphone, camera, advertising ID, device fingerprint or gameplay telemetry | — | Not collected | — | — | — | — | — | — | — |
| Store purchase records (price, refunds) | Store billing only | N/A — no IAP | Store terms | Platform store | Platform only | Platform policy | Platform | N/A | No IAP |

- **Privacy policy outline:** what the game is; no data collected/shared by the game; local save on device; platform store metrics handled by stores; no ads, no IAP, no tracking, no accounts; children's privacy (no data, no ads, no links); user rights (delete app data/uninstall); changes to policy; contact/support placeholder defined before release; effective date.
- **Consent flow:** `N/A — no data collection, ads or analytics; no consent prompt exists.` This satisfies `ethics.md` rule 14 because there is no data/permission to consent to; if any SDK/telemetry is ever added, it must add consent (reject as easy as accept), update privacy/data inventory and policy rows before release.
- **Regional review:** GDPR/UK GDPR (no personal data processed by developer; still publish notice and legal review); CCPA/CPRA (no sale/share; no personal data); COPPA (no data; child-directed status `OQ-012`); platform Data safety/App Privacy forms. Verify with legal reviewer before launch; not legal advice.
- **Children's rules:** no social pressure, no purchases, no ads, no external links, no accounts, no data collection, no robot neglect/decay pressure, family-appropriate copy and visuals.
- **Data minimisation:** none collected beyond local save; no location/contacts/mic/camera/photos.

### 5.4 Ad and IAP disclosures

**None.** The game contains no ads, no ad offers, no in-app purchases, no subscriptions, no loot boxes, no paid randomness and no external purchase prompts. Price is a one-time store purchase in the player's regional currency set by the store. No refund/support purchase path inside the game; store refund policy applies; support contact for technical help is listed in Credits/FAQ at release. Store listings must not claim ads/IAP features.

### 5.5 Licence register

| Asset / Package ID | Name | Author / source | Type | Licence | Commercial use? | Attribution? | Modification? | Proof / link | Verification date |
|---|---|---|---|---|---|---|---|---|---|
| `AST-FONT-001` | Fraunces (display) | Undercase Type / Google Fonts | Font | SIL Open Font License 1.1 | Yes | Not required (OFL notice included) | Yes under OFL | https://fonts.google.com/specimen/Fraunces (store OFL.txt copy in repo `licences/` before build) | Planned — verify at build |
| `AST-FONT-002` | Atkinson Hyperlegible (body) | Braille Institute / Google Fonts | Font | SIL Open Font License 1.1 | Yes | Not required (OFL notice included) | Yes under OFL | https://fonts.google.com/specimen/Atkinson+Hyperlegible (store OFL.txt copy in repo `licences/` before build) | Planned — verify at build |
| `UNITY-URP2D` | Universal Render Pipeline (2D) | Unity Technologies | Code package | Unity Companion License | Yes under Unity terms | Per Unity terms | Limited per license | Package manifest / Unity licence | Pin at bootstrap (`OQ-005`) |
| `UNITY-INPUT` | Input System | Unity Technologies | Code package | Unity Companion License | Yes | Per Unity terms | Limited per licence | Package manifest | Pin at bootstrap |
| `UNITY-ADDR` | Addressables | Unity Technologies | Code package | Unity Companion License | Yes | Per Unity terms | Limited per licence | Package manifest | Pin at bootstrap |
| `UNITY-LOC` | Localization | Unity Technologies | Code package | Unity Companion License | Yes | Per Unity terms | Limited per licence | Package manifest | Pin at bootstrap |
| `UNITY-TMP` | TextMeshPro (UGUI) | Unity Technologies | Code package | Unity Companion License | Yes | Per Unity terms | Limited per licence | Package manifest | Pin at bootstrap |
| `UNITY-TEST` | Unity Test Framework | Unity Technologies | Code package | Unity Companion License | Yes | Per Unity terms | Limited per licence | Package manifest | Pin at bootstrap |
| `TOOL-PYTHON` | Python 3 (standard library) | Python Software Foundation | Tool | PSF License 2.0 | Yes (tools only; not shipped) | Notice per PSF | Yes | https://docs.python.org/3/license.html | 2026-12-31 |
| `ART-ORIGINAL` | All `AST-*` visual assets (342 bases / 415 outputs) and `ANM-CHAR-*` sheets | Project (generated from prompts + human polish per `asset-engine.md`) | Art | Project-owned upon creation; generator/tool terms to record (`OQ-015`) | Yes | No | Yes | `data/asset-register.csv`, `asset-engine.md`; production logs retained | Production pending |
| `AUDIO-ORIGINAL` | All `SFX-*` (65 bases / 126 variants) and `MUS-*` (27 cues) | Project (commissioned/generated per `animation-audio.md` prompts) | Audio | Project-owned upon creation; composer/tool terms to record (`OQ-008`, `OQ-015`) | Yes | No | Yes | `data/spec.json`, `asset-engine.md`; contracts/provenance retained | Production pending |
| `TOOL-UNITY` | Unity 6 LTS Editor | Unity Technologies | Tool | Unity licence (seat required) | Yes per seat | Per Unity terms | N/A | Unity account/licence record | At bootstrap |
| `TOOL-VENDOR-*` | Any image/audio generation or editing tool, Git LFS, OS image tools | To be recorded by producer | Tool | Verify at procurement | Verify | Verify | Verify | Invoice/licence stored in `licences/` | Before production |

**AI-generated content note:** `ASM-016` allows human-reviewed, AI-assisted generation from `asset-engine.md`; any tool used, terms of service, commercial-use rights and store disclosure obligations must be recorded before production (`OQ-015`). No AI-generated output is treated as cleared until human review and licence record.

### 5.6 IP clearance

- **Trademark/name search:** **not yet performed** — required before store assets and launch (`OQ-007`, `RSK-008`). Search "Robot Assembly Merge", "The Robots Nobody Wanted", "Halcyon Works", "Rivet", "Sprocket", "MOTHER" and all robot-friend names across relevant registers and store listings; record findings and any rename DEC. "Robot", "Assembly" and "Merge" are generic genre terms and the character names are common words, so existing apps/games may hold similar marks; clearance is required.
- **Similarity check:** no existing game's characters, art, UI layout, music, dialogue, level layouts or trade dress are copied; all 30 chains, 180 component names, 12 characters, 10 abilities, 49 Build Orders, 40 Repair Nodes, 40 story beats and 27 music cues are original for this project. MOTHER is an original character in this story and is not intended as a likeness of any existing AI character or robot antagonist; any resemblance beyond generic robot-factory and kind-AI archetypes is unintended.
- **Ownership:** commissioning contracts/contractor terms must assign project ownership of art, audio, narrative and code; freelancer licences recorded; fonts/tools licensed; AI terms reviewed (`OQ-015`). No real-world robot photographs, brand logos or trademarked machinery designs are used.
- **No copied assets/music:** generated assets rejected if they contain existing characters, logos, film footage, recognizable melodies or copyrighted text; negative prompts forbid them; human review checks.

### 5.7 Terms, support and incident handling

- **EULA/Terms:** use platform standard EULA plus a short privacy notice; no account/terms acceptance screen inside the game (no accounts/data). Store listing includes privacy policy URL and support contact.
- **Support:** support email/FAQ URL defined before store submission (placeholder not shipped); FAQ covers controls, ability palette, save location, both-endings replay, accessibility settings, refunds routed to store, bug-report info without personal data.
- **Security note:** no secrets in client, no PII in logs, no unnecessary permissions (no internet permission required on Android if store allows offline; verify `POL-`), no analytics/purchase SDK. Local save is not encrypted; tampering only affects the player's own offline progress (`economy.md` §6).
- **Incident process:** detect (store review/crash vitals/support) → classify (privacy/purchase/ad policy/legal/security) → pause staged rollout or pull update via store tools (no server kill switch exists) → notify owner/legal within 24 h (`ASM`) → fix and test → document in decision log → resume when cleared. Any privacy incident is treated as P0.

## 6. Documentation handoff and sign-off

| Role | Name | Decision | Date | Exceptions (with owner) |
|---|---|---|---|---|
| Product owner / business owner | Unassigned (user) | Pending — scope, price, model, budget (`OQ-001..003`, `OQ-011`) | — | `ASM-001..004`, `ASM-010`, `ASM-012` in use until confirmed |
| Creative director / game designer | Unassigned | Design package complete at design level | 2026-12-31 | Prototype build/test pending (`OQ-004`) |
| Narrative lead | Unassigned | Story/endings designed | 2026-12-31 | Human narrative/sensitivity review pending (`OQ-014`, `RSK-009`, `RSK-010`) |
| Technical lead | Unassigned | Technical plan complete | 2026-12-31 | Unity patch/packages to pin (`OQ-005`); no build exists |
| Art director | Unassigned | Art direction + asset prompts complete | 2026-12-31 | Asset production/review pending (`OQ-006`, `OQ-015`) |
| Audio lead | Unassigned | Audio spec/prompts complete | 2026-12-31 | Production pending (`OQ-008`) |
| QA lead | Unassigned | Test plan specified | 2026-12-31 | 0 tests executed on build; Gate 4/6 `HOLD` |
| Legal/privacy reviewer | Unassigned | Checklist-level review only | — | Trademark search, rating, final privacy/legal review pending (`OQ-007`, `OQ-010`, `OQ-012`) |

**Nothing in this package is a legal opinion, a store approval, a rating, or evidence of a working build.** All unchecked items require real-world execution.

## 7. Acceptance criteria

- [x] Every platform policy item has a `POL` entry with source, date, owner and next review (`registers/policy-register.md`, 16 rows).
- [x] Store assets, copy, preview video storyboard and screenshot plan are specified per platform (§3).
- [x] Soft/limited launch plan has a 2-4 week window, metrics and go/no-go gates (`ASM`; §4).
- [x] MVP scope, cut list, roles, milestones, budget assumptions and ≥10-row risk register exist (§2; `risk-register.md` 18 rows).
- [x] Age rating, privacy policy, data inventory, consent (N/A with reason), children's rules and disclosures specified (§5.2-5.4).
- [x] Every planned third-party asset/package is in the licence register; fonts/packages listed; tool/AI licences to be recorded before production (§5.5).
- [ ] Trademark/similarity check complete — **not performed** (`OQ-007`, `RSK-008`, `DEC-019`); required before store assets finalized.
- [x] 90-day post-launch plan has rollback/kill-switch provisions and review cadence (§4.3).
- [ ] Legal/privacy sign-off owner and date — pending at beta (table has unassigned placeholders, not claimed).
- [x] No store copy violates `ethics.md` rule 15: no guaranteed retention, revenue, addiction or "huge" claims.

## Compliance note
This file satisfies the Standard-preset `modules/release-and-legal.md` checklist: policy register reference, production scope/cut list, roles, milestones, budget assumptions, store assets/copy/video/screenshot plans, limited-launch gates, 90-day plan with rollback, privacy/data inventory, age-rating prep, licence register, IP clearance status and sign-off table. Completed design documents are not claimed as legal clearance, store approval, rating, executed tests or a build; those remain explicitly open with owners/milestones.
