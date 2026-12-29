# UX Research — 10 Repo, Focus #10 Awesome Material Apps

Date: 2026-12-30 · For: Alamin Sarkar Diganto · Question: tara UX kivabe baray, tader app etto perfect hoy keno, amader na keno?

## Short answer

Tara "sundor color" diye perfect hoy na. Tara 5 ta jinish eksathe kore:

1. **Ekta design system** — Material 3 / Material You / MD3 Expressive, sob screen e same token (color, shape, type, spacing).
2. **Kom feature, clear scope** — ekta kaj perfect, baki jinish bad / pore.
3. **Prottek state design kora** — loading, empty, error, offline, permission denied, double-tap.
4. **Feedback sob jaygay** — animation, haptic, progress, undo, search, favorite/recent.
5. **Bochor dhore iteration + test** — community feedback, accessibility, performance profile, release discipline.

Amader app e ulta hoy: ekbare onek feature, design token nai / screen onujayi alada, state miss, phone test diye bug dhora, screenshot dekhe "done" bola. Tai UI slop lage, bug thake.

---

## 1. Focus: #10 Awesome Material Apps

Repo: https://github.com/asimawdah/awesome-material-apps

Eta app na, curated directory. Nijer kothay: "A curated list of Android apps that use Material Design 3, Material You, and modern Material theming" — purpose onujayi sajano, tag diye design support bujhano hoy, open-source highlight kora.

### Tag system — eitai shikhar jinish

| Tag | Mane |
|---|---|
| `MD` | Material Design follow kore |
| `MDY` | Material 3 + dynamic color (wallpaper theke color) |
| `MD3E` | Material 3 Expressive — spring motion, bold shape/color, new component |
| `FOSS` | Open source |
| `FORK` | Onno project theke fork |

Lesson: user age thekei jane app ta kemon dekhabe. Amader app eo emon clear promise lagbe — ek line e bola jay app ta ki, kar jonno, ki korbe na.

### Category pattern

List ta 40+ category te vaga: Social, Streaming, Notes, Developer Tools, AI Assistants, Gallery, File Managers, Weather, Finance, Security, etc. Prottek category te 3-15 ta app, prottektar ek line description.

Lesson: **ek category = ek clear job**. Best app gula ekta job e focus kore. Jemon Seal = download, Auxio = local music, Breezy = weather. Amader Musenger/SwiftForge e job onek gula eksathe — tai prottekta ordhek hoy.

### Sample: #10 theke best UX app (verified)

#### A. MonoGram — chat app, Musenger er jonno direct reference
- List e: Telegram client, `MD3E` `FOSS`
- Repo: https://github.com/monogram-android/monogram
- Kotlin + Jetpack Compose + Material 3, phone/tablet/large display te adaptive layout.
- Scope limit clear: NFT/crypto/gift nai, karon oigula messaging er baire.
- **Follow:** chat list / conversation / folders / profile / settings alada feature module; adaptive layout; scope er baire jinish refuse kora.

#### B. RikkaHub — AI chat, SwiftForge er jonno direct reference
- List e: AI Assistants, `MDY` `FOSS`
- Repo: https://github.com/rikkahub/rikkahub
- Material 3 Expressive, multiple provider (OpenAI/Google/Anthropic compatible), custom API/URL/model, Markdown + code highlight + LaTeX + table + Mermaid, MCP, search, QR diye provider import/export, message branching, memory.
- **Follow:** provider = configuration, code na; rich output rendering perfect; setup friction kom (QR import); ek UI te sob provider.

#### C. Cosmic IDE — dev tool, SwiftForge IDE er jonno reference
- List e: Developer Tools, `MDY` `FOSS`
- Repo: https://github.com/Cosmic-Ide/Cosmic-IDE
- Custom Compose editor: multi-tab, autosave, sticky scroll, minimap, find/replace; LSP diagnostics/autocomplete/quick fix; command palette, problems panel, project search; terminal PTY tab, build log bottom panel; plugin marketplace diye heavy jinish on-demand.
- **Follow:** heavy tool base APK te na, plugin/on-demand; editor er prottek chhoto interaction (autosave, sticky scroll) design kora; bottom tool window pattern.

#### D. Lawnchair — customization kivabe clutter chara kore
- List e: Launchers, `MDY` `FOSS`
- Repo: https://github.com/LawnchairLauncher/lawnchair/blob/5f3a03f4fbe9752dc4ffebce49cba7f431ee285a/README.md
- Material You theming, At a Glance, global search, icon/font/color customization — kintu clean interface, clutter nai.
- **Follow:** customization beshi mane UI jhamela na; default sundor, option vitore lukano; live preview.

#### E. Auxio — "kom feature = best UX" er proof
- List e: Music Players, `MDY` `FOSS`
- Repo: https://github.com/OxygenCobalt/Auxio
- Nijer kothay: "fast, reliable UI/UX without the many useless features", "Opinionated UX that prioritizes ease of use over edge cases", snappy Material UI, edge-to-edge, size-adaptive widget.
- **Follow:** edge case er jonno main flow noshto na kora; useless feature bad deya; speed nijei UX.

#### List theke aro sample (tag shoho, ek line e)
- Summit for Lemmy `MD3E` — gesture navigation, post look customize
- LibreTube `MDY` — YouTube client, privacy + polish
- Metrolist `MD3E` — music streaming, player style customize
- Image Toolbox `MD3E` — image tool, search/favorite/recent
- Seal `MDY` — downloader, ek kaj perfect
- Breezy Weather `MDY` — weather visualization
- AntennaPod `MDY`, Immich `MDY`, Material Files `MDY`, ReadYou `MDY`, Droid-ify `MDY`, Aegis `MDY` — protteke ek job, Material You, FOSS

Pattern sob jaygay ek: **MDY/MD3E + ek job + FOSS iteration**.

---

## 2. Baki 9 repo — ki kore UX baray

### 1. Inure — https://github.com/Hamza417/Inure
Custom UI API, nijer theme engine, animation framework, crash handler. Material You dynamic color + accent/theme mode. Accessibility: pastel/coffee/retro color, clickable highlight, animation level komano/bondho. Menu 3 type: thumb-follow popup, modal, chip filter — option diye overload kore na.
**Lesson:** complex app eo menu/dialog context onujayi alada; accessibility option hisebe, pore na.

### 2. Breezy Weather — https://github.com/breezy-weather/breezy-weather?ref=makerparade
Material 3 Expressive, 50+ source, detailed 24-hour chart, MD3 block, widget + live wallpaper, icon pack, auto dark mode. Accessibility: screen reader description, numeral system, alternate calendar, localization. Privacy: data collect kore na, location optional.
**Lesson:** data ke chart/block e glanceable kora; widget/wallpaper diye app er baireo UX; privacy default.

### 3. Seal — https://github.com/junkfood02/Seal
yt-dlp er simple GUI. Playlist one-click, subtitle embed, custom command template, download manage. Material 3 + dynamic color. Pure Kotlin, single activity, composable destination.
**Lesson:** powerful engine (yt-dlp) + simple UI; power user er jonno template, normal user er jonno one-click. Scope clear: yt-dlp ja pare na, Seal o parbe na — agei bola.

### 4. LibreTube — https://github.com/libre-tube/LibreTube
Nijer kothay NewPipe theke difference: "much stronger focus on user experience", Material 3 Expressive, SponsorBlock/ReturnYouTubeDislike/DeArrow, sync. No ads/tracking, subscription group, playlist, download, background play.
**Lesson:** competitor theke alada hote UX te invest; onno service integrate kore user er birokti (sponsor, clickbait) dur kora.

### 5. Metrolist — https://github.com/metrolistgroup/metrolist
Material 3 Expressive, no ads, lyrics translation/romanization, player/thumbnail/miniplayer/background style, custom font/icon, backup/playlist import 30+ client theke, content filter.
**Lesson:** import/migration easy = user asha easy; player er moto main screen e style choice; lyrics er moto detail e translation.

### 6. Image Toolbox — https://github.com/T8RIN/ImageToolbox
600+ filter, batch processing, undo/redo history, tool search, favorite + recently used, searchable help/tips, Quick Settings tile, deep UI customization (switch/slider type, font, color scheme, AMOLED, dynamic color purano Android eo).
**Lesson:** tool onek hole search + favorite + recent lagbei; undo/redo chara editor hoy na; help app er vitore searchable.

### 7. Infinity for Reddit — https://github.com/Docile-Alligator/Infinity-For-Reddit
Clean UI, smooth browsing, lazy mode (auto scroll), custom feed, filter (keyword/flair/author), layout choice (compact/card/gallery), gesture customize, theme/font/tab customize, multiple account.
**Lesson:** feed app e filter + layout choice + gesture = user control; lazy mode er moto chhoto delight feature.

### 8. Summit for Lemmy — https://github.com/idunnololz/summit-for-lemmy
List e `MD3E`. Edge-to-edge, gesture navigation easy to learn, multi-account seamless, browse history, Material You theme, post look dozens configuration, swipe action, keyword/advanced filter, multi-community feed.
**Lesson:** gesture shikhano easy hote hobe; history/filter diye fire asha easy; configuration post-level e.

### 9. Now in Android — https://github.com/android/nowinandroid
Google er reference app: Kotlin + Compose, Material 3, dynamic color + default theme, dark mode, adaptive layout, official architecture, Hilt test double, baseline profile diye startup performance, benchmark variant.
**Lesson:** sundor UI er pichone architecture + test + baseline profile; startup speed o UX; adaptive layout phone/tablet duitay.

---

## 3. Keno tader ta perfect, amader ta na

| Jinish | Tara | Amra (ekhon) |
|---|---|---|
| Scope | Ek job, bad deya list clear | Ekbare sob feature chaowa |
| Design system | MD3/MDY token, sob screen same | Screen onujayi alada style, AI slop |
| State | Loading/empty/error/offline design kora | Happy path sudhu, baki phone test e dhora |
| Feedback | Animation, progress, undo, haptic | Log-type status, chupchap fail |
| Customization | Default sundor, option vitore | Option samne, default baje |
| Accessibility | Screen reader, contrast, animation off | Pray nai |
| Performance | Baseline profile, snappy, edge-to-edge | Slow, jank, boro APK |
| Test | Unit/UI test, CI, gate | Screenshot dekhe done bola |
| Iteration | Bochor, community issue/PR | Ek rate baniye phone test cycle |
| Honesty | "Ki parbe na" agei bola | Age banano, pore ceiling bola |

Sotti kotha: tara perfect na, tara **ekta jinish bochor dhore polish** korse. Amra prottek bar notun app e sob eksathe chai, tai konotai polish hoy na.

---

## 4. Alamin er app er jonno follow checklist

### Design
- [ ] Ekta design system lock: MD3 Expressive ba nijer token (color/shape/type/spacing) — screen e hardcoded color/size na
- [ ] Dynamic color / theme mode (light/dark/AMOLED) prothom thekei
- [ ] Real icon, symbol/emoji icon na; touch target 48dp+
- [ ] Edge-to-edge, predictive back, spring motion; animation off option

### UX flow
- [ ] App er ek line promise + "ki korbe na" list SPEC e
- [ ] Main kaj 1-2 tap e; power feature template/advanced er vitore
- [ ] Prottek screen: loading / empty / error / offline / permission denied state
- [ ] Undo, search, favorite/recent (tool beshi hole must)
- [ ] Import/export/backup easy (user asha-jaowa easy)
- [ ] Setup friction kom: QR/deep link/default valo

### Code / quality (android-app-builder skill must follow)
- [ ] Interview → SPEC.md + tasks.txt → user ok → ekta task kore
- [ ] Test age, code pore; ViewModel/Repository change hole test change must
- [ ] `gate.py check` pass chara done na; secret/`!!`/`GlobalScope` na
- [ ] Compose: state hoist, UiState sealed (Loading/Ready/Error), collectAsStateWithLifecycle
- [ ] Baseline profile / startup measure; recomposition komano
- [ ] Accessibility: contentDescription, contrast 4.5:1, boro font e test, TalkBack check

### Release
- [ ] Same signing, version barano, APK file delivery
- [ ] Phone test er age emulator/screenshot nije dekha; untested hole plain bola
- [ ] Changelog: ki change, ki fix, ki ekhono nai — honest

### Musenger / SwiftForge e direct apply
- Musenger: MonoGram er moto adaptive chat layout, scope sudhu communication, typing/seen honest state, gesture + long-press menu context onujayi
- SwiftForge: RikkaHub er moto provider configuration + rich Markdown rendering; Cosmic IDE er moto heavy tool on-demand plugin/pack, command palette, problems panel; Auxio er moto useless feature bad

---

## Sources
- https://github.com/asimawdah/awesome-material-apps
- https://github.com/Hamza417/Inure
- https://github.com/breezy-weather/breezy-weather?ref=makerparade
- https://github.com/junkfood02/Seal
- https://github.com/libre-tube/LibreTube
- https://github.com/metrolistgroup/metrolist
- https://github.com/T8RIN/ImageToolbox
- https://github.com/Docile-Alligator/Infinity-For-Reddit
- https://github.com/idunnololz/summit-for-lemmy
- https://github.com/android/nowinandroid
- https://github.com/monogram-android/monogram
- https://github.com/rikkahub/rikkahub
- https://github.com/Cosmic-Ide/Cosmic-IDE
- https://github.com/OxygenCobalt/Auxio
