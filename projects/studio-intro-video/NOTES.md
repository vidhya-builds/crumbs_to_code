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

### Open items

Get the vulnerability detection and ARTHA dashboard files from the PC, then build.
