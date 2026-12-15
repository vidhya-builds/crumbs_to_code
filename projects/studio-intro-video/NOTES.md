# Studio intro video: running notes

Running log for the Crumbs to Code intro video, kept from day one (Puli's standing rule). It records each decision with its reason, what was discussed, and the journey from start to finish. Newest entries at the bottom.

## Brief

- Asked by Puli on Dec 11, 2026: an introduction video for the studio, made with the Brag skill. Professional and trendy, with attractive visual effects, and with the logo animated and built into it.
- Puli asked for the full plan and choreography first. Nothing gets built until Puli approves.

## Journey

### Dec 11, 2026: planning

- **Two plans became one.** The session on Puli's PC wrote v1 with brag-slim (saved at `Desktop\Crumbs_to_Code\brag-output\brag-plan.md`). This thread refined it into v2 ([brag-plan.md](brag-plan.md)) instead of writing a competing plan.
- **Name:** the studio was renamed from "Crumb & Code" to "Crumbs to Code" the same day. v1's bouncing "&" was dropped.
- **Logo source: the original JPGs only** (`brand/logo/logo-dark.jpg`, `logo-light.jpg`). Reason: Puli rejected the SVG traces as not accurate enough. So the animation uses masks over the real image and code-drawn crumbs that crossfade into it. The settled logo is always the original image.
- **Concept: crumbs → code → product.** Reason: the logo's tail already breaks into pixel squares, so the crumbs come straight from the logo and tell the studio's name as a story.
- **Palette sampled from the logo**, not invented: plum `#351522`, cream `#FFF2E1`, cocoa `#41190D`, orange `#EC8028`, cat orange `#F0A031`, coral `#F46346`, teal `#51A5B0`, blue `#2F4898`. Reason: nothing on screen should clash with the logo. v1's "golden crumbs" became crumbs in the logo's own colours.
- **Dark → light → dark.** Dark opens and closes (the more vivid variant); light carries the services. Reason: uses both variants, and the flip gives the middle a lift.
- **Fonts:** Fredoka 700 as a free stand-in for RL-Aqva (rounded, soft, from the reference board), plus Space Mono for the "code" layer. Reason: soft like the cat, with a code accent for the second half of the name.
- **Length: 20 s, 1920×1080, 30 fps.** Reason: Brag works in 15–25 s; 20 s fits six beats without rushing text.
- **Sparkles and tail ripple** replace the "&" bounce as the logo's signature moment. Reason: they're the logo's own moving parts.
- **Music:** brag-slim's own warm house bed at ~120 BPM, cuts on beats. If Brag's bundled tracks are used instead, credit "Music: Sascha Ende, ende.app (CC BY 4.0)" on the end card and post.
- **Skill:** Brag, which on Opus 5.5 runs as brag-slim. Puli's rule: say which skill is used before using it.

- **Showcase three real projects** (Puli's ask): portfolio in scene 3 (tilted laptop, scroll and click), thesis dashboard in scene 4 (code types while crumbs build the real screen), Artha v1 dashboard in scene 5 (its own cards lift out in 3D, numbers count up). Reason: each scene's existing motion fits the project type: a site you browse, a dashboard that gets built, a dashboard full of data cards. Each scene label pairs the project name with a service tag, so the services still read.
- **Placeholder data rule:** personal or private data in the dashboards is replaced with obvious placeholders. Reason: the video is public, and the people in that data didn't agree to be in it.

- **Timings synced with the PC plan:** portfolio 7–10 s, thesis 10–13 s, ARTHA 13–16 s, outro 16–20 s. Reason: one plan, not two; three equal 3 s slots give each project the same weight.
- **Sources found on Puli's PC:** HaloDigi dashboard HTML (runs alone on demo data), ARTHA web dashboard (live trading DB, so placeholders), portfolio images only.

### Dec 11, 2026, evening: Puli's answers → plan v3

- **Vertical first, 22 s.** Reason: it posts on Instagram, so Reels (1080×1920) leads; landscape is the secondary cut. 2 s added for a "what we do" line.
- **No contact card; ends on the logo animation settling.** Reason: Puli's call. Instagram is the contact, and there's no studio site yet.
- **Tagline "Ideas, baked into code."** Picked by Puli from the drafts.
- **"What we do" scene added** (16–18.4 s): "Websites, dashboards & portfolios / for small businesses and individuals." Reason: Puli's description of the studio; the projects show the work, this line says who it's for.
- **Thesis = vulnerability detection dashboard**, not HaloDigi. **ARTHA = latest version.** Labels: Curated portfolios / Dashboards / Web apps.
- **Whole video in the logo palette.** Project screens stay true to themselves but sit in palette-coloured frames and backgrounds.
- **Sources:** portfolio cloned from GitHub (nuthanpuli02/Puli-s-portfolio-) and confirmed rendering in headless Chromium. Vulnerability repo on GitHub is empty and ARTHA isn't on GitHub, so both are being copied from Puli's PC.

### Dec 11, 2026, evening: the build (Brag skill, brag-slim mode)

- **Sources.** The portfolio was cloned from GitHub and recorded live in a phone-sized headless browser, showing the hero, then the about section, then the "My work" thesis card. The thesis is **Argus** (`VulnSentinel/index.html` in nuthanpuli02/agentic-ai-code-vulnerability-detection, which Puli made public briefly). It was captured on its built-in prototype data, and its own fake file names stayed as they were. ARTHA (latest web dashboard, copied from the PC) runs on a mock `/api/state` with clearly fake numbers ($10k demo account, `db: demo`), because the real one reads a trading database. Nothing came from a real account.
- **Logo.** The 320 px crops in the hub were too small for a 1080-wide video, so the logo was re-cropped at 840 px from the original upload. Crumb targets were sampled on a 10 px grid (about 2,100 crumbs). The settled logo is always the original image, with a feathered round mask so its background never shows as a square. The sparkles are crops of the real image that pop in on their own.
- **Labels:** Curated portfolios / Dashboards (thesis · Argus) / Web apps (ARTHA v1). The ARTHA count-up was dropped, because the cards are real screenshots and the numbers in them can't animate.
- **Timing changes from the plan, for the beat grid** (120 BPM, 0.5 s beats): sparkles at 4.75 / 5.0 / 5.25 s, finale drop at 19.5 s, final wordmark at 20.25 s, last hit at 21.5 s.
- **Music:** an original warm house track synthesised in code (F major: Fmaj7, Dm9, Bbmaj7, C). Everything is on one grid: kick, clap, offbeat bass, chord stabs, risers into 4.0 and 19.5, and chimes in key for the sparkles. **No music credit is needed** because it isn't the bundled Brag track. Mastered to -14 LUFS for Instagram.
- **Deliverables:** `brag-vertical.mp4` (1080×1920, the main Reels cut), `brag-landscape.mp4` (1920×1080), `logo-sting.mp4` (1080×1080, 4 s), `brag.jpg` poster (also frame 0 of each video), `share-copy.txt`. The videos are in the project files, not in git.
- **Checks:** each cut has 660 frames and runs 22.0 s. The vertical cut was checked against the Reels safe zones (text between y 250 and 1536, nothing in the right 140 px of the lower half).

### Dec 15, 2026: Puli's feedback → concept v4, "The Recipe"

- **Feedback:** v3 "looks pretty generic". Puli wants a redesigned concept that draws on as many of the studio's skills, assets and inspo sites as possible (MotionSites named), and **uses the light logo, not the dark one**.
- **New concept: a recipe card.** Gather the crumbs → knead the design → bake the code → serve warm → the cat asleep on cream. Reason: it takes the tagline "Ideas, baked into code" literally, so the structure, props and sound belong only to this studio. Each step gets its own look from the board, which turns "use as many references as possible" into something with a reason, not a collage.
- **Light world:** cream paper, cocoa ink, latte dough, lavender, and orange only for sparkles. All sampled from the light logo (lavender `#7B77B5`, latte `#EDCDA6`/`#D8B59C`, mocha `#592D22`).
- **Four board fonts, one job each:** Robson for step titles, Agiven Vintage italic for recipe lines and the tagline, RL-Aqva for the wordmark, Duckie for the inflated "DESIGN". Free stand-ins until Puli supplies the real files.
- **Board references mapped to scenes** (full table in [brag-plan-v4.md](brag-plan-v4.md)). These include era.world (paper), Premotio (warp), Agrumea (warm craft, slow hero), Details.so (detail lenses), the parallax refs, cyanotype, inflatable type, op art, gouache, cartoon modern, grainy silhouette, and the molten / reeded-glass inspo. Tools: Anime.js / Motion springs, Lenis, ShaderGradient, ThreeUI / Aceternity, Bklit.
- **Limits, stated honestly:** MotionSites designs are paywalled (only its categories were used), 100yearswithoutmonet.com didn't load, X posts need sign-in, and Unicorn Studio is non-commercial on the free plan. **The inspo photos are not put in the video** because we don't own them; their looks are recreated in code.
- **Skills planned:** Brag (build), Anatomy (step 3 isometric oven showing Argus's three agents), Impeccable on the PC (critique stills), frontend-design (layout direction). Taste stays on hold.
- **Sound:** lo-fi house at 120 BPM with Rhodes and vinyl crackle, plus kitchen foley in key (paper, clip, dough, oven dial, ding, plate). Still original, so no credit is needed.
- **24 s** (Brag's maximum is 25), vertical first.

### Dec 15, 2026 (later): under 20 s, plus a second plan → v5 options

- **Puli:** make it under 20 s and give another plan. It's the studio's **first reel and launch introduction**, so it should be really trendy, with catchy, cool music and edits.
- **Plan A, "The Recipe", at 18 s:** v4 with the hook shortened and the steps tightened to 3 s each, with harder beat-driven edits. Lo-fi house at 120 BPM.
- **Plan B, "Crumb Drop", at 16 s (recommended):** a pure Reels edit. One crumb acts as the portal for zoom-through match cuts, with word-by-word captions ("ONE CRUMB IS ALL IT TAKES."), the three projects in under 5 s, a four-up split grid, and the light logo landing on the musical drop at 9.6 s. Jersey-club / UK-garage bounce at 150 BPM (beat = 12 frames exactly). It loops seamlessly. Reason: for a launch, the hook, the speed, the drop and the rewatchability matter most, and B is built around them.
- **Music honesty:** a code-synthesised track is free with no credit, but it won't be as catchy as a produced one. Offered alternatives: add a trending sound in Instagram (business accounts are limited to Meta's Sound Collection), or a royalty-free produced track that I cut to. The edit is built on a tempo grid either way.
- Both plans use the light logo only, keep text in the Reels safe area, and deliver a landscape version too.

### Dec 15, 2026 (midday): Plan B chosen, with two changes → v6 "Crumb Crew"

- **Puli picked Plan B** and asked for (1) the crumbs to be **agentic-AI bots working together** to build every component, and (2) **"Loser" by Tame Impala, the first 16 s**, as the music (it's trending).
- **Bots:** pixel crumbs with orange eyes and four roles (plan / design / code / test), linked by dotted lines like an agent graph, passing pixels hand to hand. Reason: it makes "crumbs" into characters, shows how the studio works (agentic AI), and echoes Argus's real three-agent loop. At the end each bot lands on a tail pixel of the light logo and closes its eyes, because the cat is asleep.
- **The song reshapes the edit:** "Loser" is downtempo psych-funk at about 83 BPM (tempo varies) in F minor, with 16th-note runs. Plan B's 150 BPM bounce becomes a groove edit: floaty motion, cuts on beats, snappy bursts on the 16th runs (ARTHA's candles). 16 s ≈ 22 beats.
- **Licensing decision:** the song can't go in our files (it's copyrighted, we have no licence, and Instagram would mute it). Deliver the reel cut to the beat **without music** plus a click-track check version; Puli adds "Loser" in Instagram's music picker at 0:00. Business accounts often lack popular songs, so the fix is a creator account. If Puli sends the audio, use it only to map beats. The landscape version gets the original track or no music.
- On-screen words: MEET THE CRUMBS. / 4 AGENTS. 1 CREW. / PORTFOLIOS / DASHBOARDS / WEB APPS / Crumbs to Code + "Ideas, baked into code." The "who it's for" line moves to the post caption, because 16 s has no time to read it.

### Dec 15, 2026 (afternoon): v6 "Crumb Crew" built

- **Audio:** Puli sent an instrumental of "Loser" and confirmed a **creator account**. Beat map of the first 16 s: 82.95 BPM, first hit at 0.85 s, phrases every 4 beats (0.85, 3.74, 6.68, 9.58, 12.46), 16th-note pickup runs at about 1.96, 4.84, 7.76, 10.99 and 13.51, the full band entering at about 11.0 s, and a gap at 15.75 s (the natural end). **Every action is placed on these exact times**: eyes open on the first hit, looking around on run 1, the bots popping on beats with dotted links on run 2, phone blocks on run 3, Argus cards on beats with the donut spin, ARTHA candles on the 16ths of run 4 (when the band enters), the swarm into the logo on beat 18, sparkles on run 5, the wordmark on 13.9 and the tagline on 14.6.
- **Bots:** cocoa pixel squares with orange eyes, a role tab and a Space Mono tag (plan lavender, design latte, code latte-tab, test orange). At the end, 36 tail bots land on the light logo's tail pixels and close their eyes, then dissolve into the real image.
- **Fixes after the stills check:** the ARTHA equity card lifted too far and covered the caption, so it was reduced. The phone's hero now holds longer before scrolling. The wordmark was shrunk from 118 to 100 px to keep it out of the Reels button column.
- **Deliverables** (project files, `studio-intro-video/crumb-crew/`): `reel-for-instagram.mp4` (silent; add "Loser" in Instagram), `click-check.mp4` (clicks on the beats, for checking sync), `preview-with-song-PRIVATE.mp4` (for Puli's eyes only, **not for posting**, because the song isn't licensed outside Instagram's picker), `logo-sting-light.mp4` (4 s square, silent), `poster.jpg`, `share-copy.txt`. 16.0 s, 480 frames each.
- **Posting note:** Instagram's "Loser" is the vocal version. The song's first hit is at 0.85 s of the clip, so choose the start in the picker so that hit lands as the bot opens its eyes.
- The landscape cut was skipped for this version, because the reel is Instagram-only.

### Open items

Puli's review of the Crumb Crew reel.
