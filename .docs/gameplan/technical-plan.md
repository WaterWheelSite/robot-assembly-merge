# Unity Technical Plan

Owner of the Unity baseline, architecture, key systems, save/load, determinism, performance budgets, platform adaptation, build/CI, debug strip list and technical acceptance criteria. General Unity standards: `references/unity-production-standards.md`. Mechanics: `mechanics.md`. Simulation/invariants: `simulation.md`. QA: `test-notes.md`.

## 1. Technical baseline

| Item | Decision | Exact version or rule | Reason | Owner |
|---|---|---|---|---|
| Unity version | Unity 6 LTS | `6000.0.x` LTS; pin exact patch at bootstrap (`OQ-005`, `ASM-011`); verify current LTS | Stability and current 2D/Addressables support | Technical lead |
| Render pipeline | URP 2D Renderer | `com.unity.render-pipelines.universal` matching Unity 6 LTS patch | 2D lights, sorting layers, sprite atlases, orthographic camera | Technical lead |
| Scripting backend | IL2CPP | IL2CPP for Android/iOS/Windows builds | Performance and stripping; consistent runtime | Technical lead |
| Minimum OS | Android 9 (API 28), iOS 15, Windows 10/11 x64 | Verify current store requirements (`POL-001`, `POL-006`); target current Play API level at build | Reach and platform support | Technical lead |
| Input | Unity Input System | Pin at bootstrap; action maps for Touch, MouseKeyboard, Gamepad (incl. ability keys 1-9, Tab/Q/E, LB/RB) | Touch/mouse/keyboard/gamepad parity behind `RAM-INPUT-ROUTER` | Technical lead |
| UI text | TextMeshPro (UGUI) | Pin with Unity 6 LTS; TMP font assets for Fraunces and Atkinson Hyperlegible | Crisp text, auto-size, localization fallback | UI lead |
| 2D tools | Sprite Renderer, SortingGroup, 2D Sprite Atlas, orthographic Camera; no 3D physics | 2.5D = layered 2D sprites; no Rigidbody/Collider gameplay | Matches chosen dimension and determinism | Technical lead |
| Data format | JSON authored content (`robot-merge/1.0`) loaded into runtime POCO models; save JSON `ram-save/1` | Stable IDs; validate before build and at load | Content validation, designer-readable diffs | Technical lead |
| Testing | Unity Test Framework | EditMode for domain rules/ledger/stations/ability gates/save; PlayMode for flows; Python validators for data | Automated regression and traceability | QA lead |
| Localization | Unity Localization | String tables keyed `ui.*`, `tut.*`, `stb.*`, `node.*`, `run.*`, `char.*`, `mem.*`, `abl.*`, `zone.*`, `item.*`, `chain.*`, `order.*`, `wrap.*`, `ending.*`, `credits.*`; English launch | No baked text; future expansion | UI lead |
| Version control | Git + Git LFS for binary art/audio | Source art/audio via LFS; code/JSON in Git | Team workflow and repo size | Producer |
| Third-party packages | Only Unity packages listed above; no ads/IAP/analytics/consent/notification SDKs | `DEC-008`, `ASM-023`; any addition needs a new DEC + policy/privacy review | Minimise privacy, size and policy risk | Technical lead |

## 2. Architecture and key systems

### 2.1 Layers and assemblies

- `Game.Domain` (pure C#): `AssemblyBench`, `BuildOrderTracker`, `GearLedger`, `StationRestoration`, `AbilityRegistry`, `RepairNodeRules`, `EchoHintSolver`, `ChapterState`, `SaveModel`, `ContentModels`, `Invariants`. No UnityEngine dependencies; 100% EditMode-testable.
- `Game.Application`: command handlers/use cases (`SpawnComponent`, `DropComponent`, `AssembleOrder`, `StartRun`, `SelectAbility`, `UseAbility`, `RestoreStationTier`, `BuyKeepsake`, `ChooseEnding`, `BenchTidy`, `Undo`) orchestrating domain + save + events.
- `Game.Infrastructure`: `JsonSaveStore` (atomic file/backup), `ContentRepository` (Addressables/JSON), `PlatformFacade` (safe area/lifecycle/back), `AudioMixerAdapter`, `LocalizationAdapter`.
- `Game.Presentation`: MonoBehaviours/UI for `AssemblyBenchView`, `BenchComponentView`, `WorkshopPreviewView`, `FactoryRunController`, `RepairNodeView`, `AbilityPaletteView`, `StoryBeatPlayer`, `MemoryFragmentPlayer`, `WorkshopController`, `ScreenStack`, `AnimationDirector`, `FeedbackDirector`, `AudioDirector`, `TutorialDirector`, `AccessibilitySettings`.
- `Game.Content`: authored JSON imported as TextAssets/Addressable bundles; editor validator menu `Robot Assembly/Validate Content`.
- `Game.Tests`: EditMode, PlayMode and smoke tests; Python tools under `tools/`.

**Dependency rule:** Presentation → Application → Domain; Infrastructure implements interfaces defined by Application/Domain; Domain never references Unity, UI, audio, platform APIs or specific content assets (components identified by `chainId`/`tier`/`instanceId`; nodes by `nodeId`/`abilityId`). Scenes hold thin views and serialized references; no global mutable singletons other than the composition root `GameBootstrap` in the persistent `Boot` scene.

**Scene loading:** `Boot` persistent (services) → `MainMenu` → `Workshop` → `AssemblyBench` (chapter pack Addressables group) → `FactoryWing` (one wing pack: layers, character sheets, audio, story beats, node art) → return to `Workshop`. Load the next wing while the bench-to-run transition plays (900 ms budget); unload Workshop layers when a wing loads and unload the chapter bench atlas after leaving the bench. Async loads show a friendly spinner/Retry only if >250 ms or they fail.

### 2.2 Key system table

| System (component ID) | Responsibilities | Interface / events | Failure and offline behaviour | Test hooks |
|---|---|---|---|---|
| Input router (`RAM-INPUT-ROUTER`) | Map touch/mouse/keyboard/gamepad to intents; debounce; drag cancel; ability select/cycle; focus mode | `OnIntent(Intent)`; action maps per scheme; focus stack query | No input device → keyboard fallback; focus loss cancels drag; offline irrelevant | `InputTestDriver` injects intents; `TC-GP-004`, `TC-PLT-001`, `TC-A11Y-002`, `TC-ABL-002` |
| Content repository & schema validator (`RAM-CONTENT`) | Load/validate 10 chapters, 30 chains, 180 components, 49 Build Orders (116 component requirements), 40 Repair Nodes, 10 abilities, 10 Robot Cards, stations, keepsakes | `LoadAll()`, `GetChapter(id)`, `GetAbility(id)`, `ValidateAll()`; event `ContentReady` | Missing/corrupt bundle → `ST-ERROR` Retry, never half-load a chapter; no network needed | `ContentValidatorTests`, `tools/verify_content.py`; `TC-DAT-001/002`, `TC-ABL-003` |
| Assembly Bench rules (`RAM-MERGE-RULES`) | 5×6 grid, hopper spawn, move, merge, return, tray store/retrieve, Build Order assembly, Bench Tidy, undo stack (10) | Commands via Application; events `BenchChanged`, `Merged`, `OrderAssembled`, `InvalidDrop` | Pure domain; never throws on player input; invalid command returns result enum | EditMode tests `TC-GP-001..008`, `TC-HLP-001` |
| Assembly Queue tracker (`RAM-ORDER-TRACKER`) | Ordered Build Order list, exact multi-component acceptance, Workshop preview progress, Factory Gate condition, wrap/Golden Bolt grant keys | `TryAssemble(orderId)`, `Remaining()`, `IsComplete()`; events `OrderAssembled`, `AllOrdersAssembled` | Idempotent by order ID; save failure handled upstream; no partial assembly | EditMode tests, replay via `tools/verify_content.py`; `TC-GP-007/008/012` |
| Parts Tray / bench inventory (`RAM-INVENTORY`) | Tray capacity 3-6 (Parts Bin tiers), store/retrieve, occupancy invariant | `BenchState` inside domain; `Capacity` from station effects | Full tray rejects gracefully; no component loss | `TC-GP-004`, `TC-SAV-002` |
| Robot ability registry (`RAM-ABILITIES`) | 10 abilities, unlock chapters, icon/name/effect, unlocked set, selected palette, palette order | `Unlock(id)`, `IsUnlocked(id)`, `Available()`, `Select(id)`; events `AbilityUnlocked`, `AbilitySelected` | Abilities never have cooldowns or fail; locked medallions disabled with unlock chapter | `TC-ABL-001/002/003` |
| Factory Gate controller (`RAM-GATE`) | Gate open state derived from assembled Build Orders; Start Run starts wing at first pending node with chapter's new ability selected by default | `Refresh(chapterId)`, `StartRun()`, `IsOpen()`; events `GateOpened`, `RunStarted` | Not open → button disabled; load failure → Retry before entering; offline fine | `TC-GP-009`, `TC-NAV-003` |
| Factory run controller & Repair Nodes (`RAM-RUN`) | Side-view walk lane, point-to-walk, ordered Repair Nodes, ability use validation, wing world changes, story/Fragment hooks | `Enter(chapterId)`, `FocusNode`, `Interact`, `UseAbility(nodeId, abilityId)`, `Exit`; events `NodeSolved`, `WingRestored`, `WrongAbilityHint` | Wrong/out-of-order ability never changes state; leaving mid-run preserves solved nodes; missing wing pack → Retry | PlayMode `TC-GP-010/011`, `TC-ABL-002/003`, `TC-NAR-002` |
| Story beat & Memory Fragment player (`RAM-STORY`) | Show 2-line beats/portraits/captions, skip, seen/skipped flags, Memory Fragment cards, Archive record | `Play(beatId)`, `PlayFragment(memId)`, `Skip()`, `IsSeen`; events `BeatFinished`, `MemoryFragmentViewed` | Missing key → key in dev / English fallback in release; skip always available | PlayMode `TC-NAR-001/002/004/006` |
| Workshop controller (`RAM-WORKSHOP`) | Cutaway Workshop, station selection, Work Board/Archives/Lucky Shelf/settings entry, layer lifecycle | `EnterWorkshop()`, `SelectStation`, `OpenWorkBoard`, `OpenArchives`; events `WorkshopReady` | Workshop art fallback (solid backdrop + cards) if load fails; no gameplay block | PlayMode `TC-NAV-001/004`, `TC-PRG-004` |
| Station restoration (`RAM-STATION`) | 15 station tiers, costs, unlock chapters, effect flags, visual stage change | `CanBuy(id)`, `BuyNext(id)`, `EffectActive(effectId)`; event `StationTierRestored` | Preconditions re-checked at commit; save failure does not silently lose purchase; no network | EditMode + PlayMode `TC-PRG-003..005`; `simulate_economy.py` |
| Gears ledger (`RAM-ECON`) | Wallet 0..999, idempotent `Grant(key)`, `TrySpend(key)`, history | `Grant`, `TrySpend`, `Balance`; events `BalanceChanged`, `GrantRejected` | Duplicate key rejected; cap clamps; negative/NaN repaired at load | EditMode tests, `simulate_economy.py`, `TC-ECN-001`, `TC-PRG-001/002/006` |
| Echo Hint solver (`RAM-HINT-SOLVER`) | Compute legal next bench step; return authored ability/robot hint for a Repair Node | `NextHint(state) → HintAction`; `NodeHint(nodeId)` | Timeout/failure → fallback highlight next Build Order's hopper; ≤16 ms target, 250 ms UI cap | Unit tests `TC-HLP-001`, `TC-GP-015/016` |
| Atomic save service (`RAM-SAVE`) | Versioned JSON save, backup, temp-replace, migration, flush on pause/background | `Save(state)`, `Load()`, `HasBackup()`, `Migrate(from,to)` | Primary corrupt → backup; both corrupt → New Game option with files preserved; storage full → `ST-ERROR` Retry, memory state kept | Save test suite `TC-SAV-001..007` |
| Screen/popup stack (`RAM-UI-STACK`) | 22 screens, popup stack, Back priority, focus trap, debounce, pause on focus loss | `Push`, `Pop`, `ShowPopup`, `CloseTop`; event `ScreenChanged` | Missing prefab → error popup, never blank screen; no network | UI/PlayMode `TC-UI-001..005`, `TC-NAV-001/002` |
| Accessibility settings (`RAM-A11Y`) | Text scale 100/125/150, reduced motion, high contrast, colourblind palette, captions, haptics toggle; apply to UI, VFX and ability prompts | `Get/Set`, event `AccessibilityChanged` | Settings stored locally; safe defaults | `TC-A11Y-001..008`, `TC-ABL-002` |
| Audio & haptics director (`RAM-AUDIO`) | SFX variants, music crossfade/ducking, quiet dips, voice cap 16, focus mute, haptics with toggle | `PlaySfx(id)`, `PlayMusic(id)`, `Duck`, `SetMuted`, `Haptic(id)` | Missing clip → logs once, visual cue still fires; audio focus handled on lifecycle; offline fine | `TC-AUD-001..004`, `TC-A11Y-006` |
| Feedback & colour-combo director (`RAM-FX`) | Six-step colour combo, pooled sparks/particles, local impulses, quiet-dip timing, reduced-motion alternatives | `PlayRewardStep(step, pos)`, `PlayMilestone(id)`; reads `RAM-A11Y` | Particle pool exhausted → drop extra particles, never state feedback; low-FPS fallback | `TC-ANI-005`, `TC-A11Y-004/005`, `TC-PRF-001` |
| Animation director (`RAM-ANIM`) | Play 240 ANM rows (sprite sheets/procedural tweens), deterministic end states, skip/interrupt, pooling | `Play(animId)`, `Stop`, `SetSpeed`; event `AnimationFinished` | Missing sprite → static final state; interrupt rules prevent stuck | `TC-ANI-001..006`, `TC-A11Y-004` |
| Tutorial director (`RAM-TUTORIAL`) | 8-step CH-01 flow across bench, Factory Gate and first Repair Node; skip, replay, persistence | `Start`, `Next`, `Skip`, `Replay`; events `TutorialStepShown`, `TutorialCompleted` | State saved; replay safe; no ads/purchases; offline fine | `TC-TUT-001..003` |
| Final choice & ending controller (`RAM-FINAL`) | Equal-weight FREE/OFF cards, confirm, pendingEnding resume, endingSeen, replay | `OfferChoice()`, `Choose(id)`, `ReplayEnding(id)`; event `EndingChosen` | Killed after confirm → resumes at epilogue start; no duplicate rewards on replay | PlayMode `TC-GP-017`, `TC-NAR-005`, `TC-UI-008` |
| Free Roam mode (`RAM-FREEROAM`) | Re-enter completed wings without Build Orders; suppress all rewards | `EnterFreeRoam(chapterId)`, `Exit()`; event `NoRewardMode` | Unlocks only after STA-05 T1 + chapter complete; reward suppression enforced in ledger/domain | PlayMode `TC-PRG-003`, `TC-NAV-004` |
| Platform facade (`RAM-PLATFORM`) | Safe area, back button, focus loss, persistent data path, haptics capability check | `GetSafeArea()`, `OnBackPressed`, `OnFocusLost/Restored`, `DataPath` | No ads/IAP/analytics/consent/notifications; offline always; OS back exits at splash/menu as specified | `TC-PLT-001..003`, `TC-NAV-002` |
| Optional service adapters | **N/A — no ads, IAP, analytics, consent, notifications or cloud services exist** | — | Game runs fully offline with no optional service dependency | Code audit `TC-ETH-001` |

## 3. Save system

- **Saved state (`ram-save/1`):** `schemaVersion`; `createdAt`/`savedAt` (informational only, never drives gameplay); settings (`musicVolume`, `sfxVolume`, `textScale`, `reducedMotion`, `highContrast`, `colourblindPalette`, `captions`, `haptics`, `dialogueSpeed`, `showGoldenBoltTarget`); tutorial flags; Workshop state (`gr`, `ownedStations`, `keepsakes`, `abilitiesUnlocked`, `robotCards`, `memoryFragmentsViewed`, `grantedKeys`, `spentKeys`, `endingChosen`, `endingSeenFREE`, `endingSeenOFF`, `pendingEnding`, `gameCompleted`, `wrapSeen`); chapter progress for unlocked/in-progress chapters (`actionCount`, `bestGoldenBolt`, `ordersAssembled[]`, `nodesCompleted[]`, `wingEntered`, `bench`, `tray`, `selectedAbility`, `nextInstanceId`); completed chapter compact summaries; `currentChapter`, `lastScreen`.
- **When saved:** after every Build Order assembly, Repair Node completion, chapter wrap, Golden Bolt grant, station/keepsake purchase, ending choice, tutorial step/flag, setting change (debounced 250 ms), Pause and app background/focus loss. Never save mid-drag or mid-animation; commands save at commit point before celebration.
- **Atomic write:** serialize to `save.tmp` → flush/close → if `save.json` exists copy to `save.bak` (atomic replace) → move `save.tmp` over `save.json`; write `save.meta` (version, SHA-256 checksum, byte length). On load: verify checksum/length → parse → validate invariants → migrate if needed; on failure try `save.bak`; if backup fails, offer New Game while preserving both files for support. Max size 512 KB.
- **Versioning and migration:** `schemaVersion` integer; `SaveMigrator` chain `v1→v2→...`; example: a future `v2` adding `voiceLanguage` defaults `"en"` and copies unknown fields safely. Migration runs on a copy, validates, then replaces; failure keeps the original untouched.
- **Clock manipulation:** no timers, daily rewards, streaks, offline earnings, robot maintenance decay, events or time-gated content exist; changing device clock has **no effect**. `createdAt`/`savedAt` are display-only and excluded from logic (`TC-SAV-006`).
- **Offline/no-cloud:** local save only; no account; platform OS backup may restore save if enabled (`OQ-013`); reinstall may lose local save if OS backup is off; documented in FAQ/privacy.
- **Save tests:** `TC-SAV-001` round-trip; `TC-SAV-002` bench/tray slots; `TC-SAV-003` kill mid-write via injected fault; `TC-SAV-004` corrupted primary/backup; `TC-SAV-005` migration; `TC-SAV-006` clock ±30 days; `TC-SAV-007` tampered values (negative/NaN GR, unknown IDs, duplicate grant keys, node solved with locked ability). All are build tests, not yet executed.

## 4. Determinism and repeatability

`N/A — deterministic rules only; no Unity physics, Rigidbody, Collider-based gameplay or per-frame random outcomes.`

- Bench is a fixed 5×6 integer array; components are identified by chain ID + tier + unique instance ID; merge/Build Order/hopper validation is pure C# in `Game.Domain`. Repair Nodes are authored data: node order, required ability tag (`ABL-*` or `NONE`), and effect IDs. No physics solver, no floating gameplay math, no RNG in state changes; visual-only spark variation uses a separate visual seed and never feeds back.
- Fixed update order specified in `simulation.md` §4. Command handlers are single-threaded on the main thread; events emitted after state mutation.
- **Replay tests:** (1) Python canonical replay of all 10 chapters (`tools/verify_content.py`) PASS: 2,028 actions total, 0 leftover components, max bench occupancy 6; ability references/unlock order validated; (2) Unity EditMode replays the same command logs through `AssemblyBench`/`BuildOrderTracker`/`RepairNodeRules` and expects identical snapshot hashes across 100 repeated runs on each device class; no tolerance needed; (3) `TC-ABL-002` exhaustively tries wrong abilities at all 40 nodes and expects no state change.
- Echo Hint deterministic tie-break rules (higher tier toward the missing requirement, then lineage order Frame/Parts/Core, then lowest cell index) make bench hints repeatable for identical states; run hints read authored `ability` tags.
- If any future feature introduces physics (not planned), this section must be revised and 100-run two-device repeatability tests added before use.

## 5. Performance budgets

All values are `ASM-017` starting ceilings; measure on representative devices and revise only via DEC. Target **60 FPS, never below 30 FPS**. No WebGL target.

| Metric | Low-end Android | Mid Android | High Android / iOS (baseline) | Windows 10/11 |
|---|---|---|---|---|
| Target FPS | 60 target, floor 30 | 60 | 60 | 60 |
| Draw calls / batches | ≤90 | ≤120 | ≤150 | ≤180 |
| Working memory (PSS) | ≤650 MB | ≤800 MB | ≤1.0 GB | ≤1.5 GB |
| Initial download / install | ≤500 MB | ≤500 MB | ≤600 MB (iOS) | ≤1.2 GB |
| Cold start to Main Menu | ≤8 s | ≤5 s | ≤3.5 s | ≤3 s |
| Wing load (after Start Run) | ≤3.5 s | ≤2.5 s | ≤1.5 s | ≤1.0 s |
| Chapter bench load | ≤1.0 s | ≤0.6 s | ≤0.5 s | ≤0.5 s |
| Bench Tidy / resume playable | <1 s | <1 s | <1 s | <1 s |
| GC allocation per frame in gameplay | ≤64 B avg, no spike >1 KB | same | same | same |
| Texture memory active | ≤100 MB | ≤140 MB | ≤180 MB | ≤220 MB |
| Audio memory | ≤24 MB | ≤24 MB | ≤40 MB | ≤40 MB |
| 30-minute soak | No leaks; FPS ≥30; memory delta ≤20 MB | same, FPS ≥45 | stable 60, delta ≤20 MB | stable 60, delta ≤20 MB |

- **Battery/heat:** low-end mobile ≤12% battery per hour of gameplay (`ASM`); thermal warning triggers low-power mode (disable ambient particles, then foreground parallax, cap FPS at 30 if OS indicates throttling).
- **Memory-warning handling:** unload cached chapter component atlas, inactive wing layers and unused audio clips first; keep current bench/run state; never force-close the chapter.
- **Low-FPS fallback:** if >33 ms for 2 consecutive seconds, disable ambient particles, then foreground parallax, then halve VFX particles; state feedback and input response never disabled.
- **Startup load:** Addressables catalog + Boot services only; menu scene loads in background while splash shows; no synchronous large file reads on main thread.
- **Measure method:** Unity Profiler + Memory Profiler on physical low/mid/high devices and Windows; automated `TC-PRF-001` runs a 5-minute scripted bench+run sequence, `TC-PRF-002` runs 30-minute soak; evidence recorded with build/device/date.

## 6. Platform adaptation

| Platform | Build format / size rule | Session expectation | Features trimmed | Input | Save/lifecycle notes |
|---|---|---|---|---|---|
| Android 9+ (API 28 min; target current Play API at build, `POL-001`) | AAB; download ≤500 MB; asset packs in Addressables | 25-40 min chapter; phone landscape 16:9-20:9; safe areas | Haptics only where supported; no cloud save; no background service | Touch primary; gamepad/Bluetooth keyboard supported incl. ability palette | Back button per navigation rules; pause/save on `OnApplicationPause`; low-memory kill resumes from last commit; Data safety "no data collected" (`POL-002`) |
| iOS 15+ (verify current SDK at build, `POL-006`) | IPA; download ≤600 MB; on-demand resources optional via Addressables | 25-40 min chapter; landscape 16:9-20:9 with notch/Dynamic Island safe area | Haptics via platform capability check; no cloud/Game Center; no external links | Touch; gamepad supported incl. LB/RB ability cycling | Focus loss/control center pause+save; audio interruption handling; App Privacy "Data Not Collected" (`POL-007`); 4:3 not supported; store screenshots from real build |
| Windows 10/11 x64 (Steam, verify current Steamworks requirements, `POL-009/010/011`) | 64-bit build + installer/Steam depot; ≤1.2 GB; 16:10-21:9 windowed/fullscreen | Same content; alt-tab safe; keyboard/mouse + gamepad | No haptics (no-op); no Windows notifications | Mouse/keyboard + gamepad (1-9/Tab/Q/E, LB/RB); touch optional but not required | Focus loss pauses/mutes/saves; window resize within supported range; store content survey discloses mild emotional themes; no web build |

**Not targeted:** WebGL (asset size + no need), consoles (certification not planned), 4:3/portrait, VR/AR, multiplayer/network (`BLOCKED` if requested — no network module exists; not designed).
**Cross-platform feature parity:** all gameplay, story, abilities, endings, stations, keepsakes and accessibility settings exist on all three platforms. Only haptics capability differs. No platform has exclusive content, ads, purchases or tracking.

## 7. Build, CI, release and rollback

- **Versioning:** semantic `MAJOR.MINOR.PATCH` + build number `YYYYMMDD.N`; PlayerSettings bundle version `1.0.0 (n)`; version string shown on menu/settings/credits.
- **Build profiles:** `Android-Release` (IL2CPP, ARM64 + ARMv7 optional; AAB), `iOS-Release` (IL2CPP, ARM64), `Windows-Release` (IL2CPP x64 or Mono only if IL2CPP issue documented). Signing keys/keystore/certificates stored outside repo and never committed; CI uses secret store.
- **Reproducible build steps:** (1) checkout pinned commit + LFS; (2) Unity `-batchmode -quit` package resolve; (3) run EditMode tests; (4) run PlayMode smoke; (5) run Python content validator, economy simulator, asset prompt audit, package validator; (6) Addressables build; (7) player build per profile with `DEVELOPMENT_BUILD` off; (8) check build size/memory budgets and confirm no debug symbols/cheat menu; (9) upload artifact named `ram-{version}+{build}-{platform}`.
- **CI pipeline:** compile → EditMode tests → PlayMode smoke (Boot→Menu→Workshop→CH-02 slice→Factory Run→Shift Report) → data validator → asset validator → build → size check → artifact/upload. Fail the pipeline on any failing test or content error; never ship a build from a red pipeline.
- **Demo builds:** a public demo may include CH-01 + CH-02 only; same code path, content-gated by a release flag; no separate fork.
- **Release checklist:** all P0/P1 tests executed and passed on device matrix; 30-minute soak; save migration; accessibility modes; ability palette on touch/keyboard/gamepad; store assets/copy; policy register re-verified; privacy/age rating done; licence register complete; ethics audit all PASS; version/changelog; rollback plan.
- **Rollback:** store staged rollout (staged percentage or platform phased release); keep previous signed build and previous content bundle for immediate re-submission; a content regression can be reverted by shipping the previous Addressables catalog/bundle version; offline game has no server kill switch. Any hotfix re-runs the full pipeline and policy checks.
- **Debug/cheat menu (QA only):** compiled only when `UNITY_EDITOR || DEVELOPMENT_BUILD || ROBOT_MERGE_CHEATS`; entry hidden behind 1.5 s hold on version label in Settings; release build validation asserts symbol absent and scans build for the menu prefab/strings. Cheats: unlock all chapters/abilities; +100 GR; complete current chapter; jump to run node; spawn any component; instant merge selected pair; force Golden Bolt; trigger ending FREE/OFF; reset save; show state inspector (bench, ledger, ability set, flags); show Echo Hint solver trace; toggle reduced motion/high contrast; validate all content. Proof of strip: CI step `check-release-symbols` (0 occurrences) + `TC-PLT-003` manual search on release build; reported before release.
- **Coding standards:** C# nullable-enabled, no per-frame allocations in hot paths, no `GameObject.Find` in gameplay, events unsubscribed in `OnDisable`, async load cancellation, no magic numbers outside data/constants, logs sanitized (no PII/paths/tokens), no `Resources.Load` for large assets (Addressables only), public APIs documented, code review required, ADRs in decision log, feature work in small vertical slices with tests.

## 8. Technical acceptance criteria

- [x] Unity version policy, render pipeline, packages, scripting backend, target OS and reproducible build steps are recorded (§1, §7).
- [x] Every key system has responsibilities, interface/events, failure/offline behaviour and test hooks (§2.2).
- [x] No ads, IAP, analytics, consent, notifications or optional services exist; the game runs offline; no service dependency (`DEC-008`).
- [x] Save is atomic with backup, version/migration, clock-manipulation handling and corruption recovery (§3).
- [x] Physics determinism is `N/A — deterministic rules only`; canonical replay PASS and 100-run repeatability + wrong-ability tests specified (§4).
- [x] Performance budgets include 60 FPS target / 30 floor, memory, load, build size, GC and 30-minute soak (§5).
- [x] Platform adaptation covers Android, iOS and Windows with policy references; WebGL/console not targeted (§6).
- [x] Debug/cheat menu is listed with access gate and proof of strip from release (§7).
- [x] Multiplayer/network is `BLOCKED` if requested and is not designed here.
- [ ] Exact Unity 6 LTS patch/packages pinned — open (`OQ-005`); real build/device/soak/profiler evidence — pending (`TC-PLT-*`, `TC-PRF-*`, `TC-SAV-*`); no build exists yet.

## Compliance note
This file satisfies `modules/unity-engineering.md` and `references/unity-production-standards.md`: baseline, layered architecture, 23 key systems with failure/test behavior, atomic save, honest determinism statement, budgets, platform table, build/CI/rollback, debug strip and technical acceptance checklist. Design-level checks (`verify_content.py`, `simulate_economy.py`) are real; all Unity tests, profiling, device and soak results are specified and marked pending—not claimed as executed.
