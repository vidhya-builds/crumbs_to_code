# Crumbs to Code: intro video, concept v4, "The Recipe"

Status: **concept and plan for Puli's review. Nothing is built yet.**
Replaces v3 (the dark "crumbs → logo → three screens" cut), which Puli found too generic on Dec 15.

## The idea in one line

**A recipe for a website.** The video is a recipe card from the studio's kitchen: gather the crumbs, knead the design, bake the code, serve it warm. Each step is a different look from Puli's reference board. It ends with the cat asleep on the cream paper, curled up after a good bake.

## Why this is less generic than v3

- v3 had the right ingredients but used the standard launch-video grammar: dark background, particles, screens sliding past. Any studio could have made it.
- v4 takes the studio's own tagline literally ("Ideas, baked into code"). The structure, props, sound and type all come from that one idea, so the video could only belong to Crumbs to Code.
- A recipe gives every scene a reason to exist (a step) and a different texture, while staying one piece.
- It is tactile and warm (paper, ink, dough, oven glow) where most dev-studio reels are glossy and dark. That contrast is the "trendy" part, alongside current motion techniques: kinetic condensed type, squash and stretch, a heat-warp transition, scrapbook parallax and detail zooms.

## Format and length

- Vertical 1080×1920 for Reels first, then landscape 1920×1080, 30 fps, **24 s**. Brag's limit is 25 s.
- A new 4 s square logo sting in the light variant.

## Look: the light logo world

The light logo leads everywhere, and the dark logo isn't used.

| Role | Colour | From |
|---|---|---|
| Paper | `#FEF1E0` cream | light logo background |
| Ink | `#3D160D` cocoa | the cat |
| Crust | `#592D22` mocha | cat shading |
| Dough | `#EDCDA6` / `#D8B59C` latte | cat's chest and belly |
| Lavender | `#7B77B5` | the tail's shadow |
| Sparkle | `#EC8028` orange | the three sparkles (the one hot accent) |

- **Texture:** warm paper grain over everything, soft drop shadows like paper scraps on a table. *(From era.world: paper texture, scrapbook cards, paper clip.)*
- **Type:** four faces from the reference board, each given one job.
  - **Robson** (condensed all-caps grotesque) for the big kinetic step titles: GATHER, KNEAD, BAKE, SERVE. Free stand-in: Anton.
  - **Agiven Vintage** (high-contrast old-style serif) for recipe-card lines and the tagline, in italic. Free stand-in: Playfair Display.
  - **RL-Aqva** (soft rounded sans) for the wordmark "Crumbs to Code". Free stand-in: Fredoka.
  - **Duckie** (balloon lettering) for one playful moment, the inflated word in step 2. Free stand-in: Bagel Fat One.
  - Space Mono for the "code" layer and the small labels.
- The real fonts need licences (Adobe Fonts, MyFonts, befonts). The stand-ins are free Google Fonts. If Puli has the real files, I'll use them.

## What I'm drawing on from the board, and where

| From the board | Used for |
|---|---|
| **Animation styles:** Geometric gouache | Step 1's moodboard scraps: hand-painted circles and arcs with matte, uneven edges |
| **Animation styles:** Cartoon modern | Step 2: flat colour fields with offset line, for the dough blocks becoming UI |
| **Animation styles:** Grainy silhouette | Step 3: the oven glow behind the code, with heavy grain |
| **Design style:** Botanical cyanotype | Step 1's "blueprint" scraps: deep-blue prints for the planning stage, reworked in lavender and cocoa |
| **Design style:** Inflatable type | Step 2: the word "DESIGN" inflates like a balloon (Duckie) |
| **Design style:** Op art | The transitions: concentric rings and stripe moiré that ripple out from the cat's circle |
| **Inspo gallery:** Molten gradient, Reeded glass | Step 3's oven heat: molten cream-to-orange glow, seen through ribbed glass |
| **Inspo gallery:** Green grid (as paper) | The recipe card's faint graph-paper grid |
| **Website refs:** era.world | Paper, scrapbook cards, paper clip, journal feel |
| **Website refs:** Premotio (Awwwards SOTD) | The WebGL-style warp transition as ARTHA "rises" out of the oven |
| **Website refs:** Agrumea Farm (Awwwards SOTD) | Warm earthy craft energy, and a big slow hero reveal for the final logo |
| **Website refs:** Artistic Parallax Slider, Heliotrope / Scrolltide | Layered parallax on the moodboard scraps |
| **Website refs:** Details.so | Step 4's round "detail lens" zooms on small portfolio details |
| **Website refs:** Emblematica, Santal Architecture, Casa Momo | Generous margins, editorial grid, calm holds between busy beats |
| **Tools:** Anime.js / Motion | Staggered timelines and spring easing (the squash and stretch) |
| **Tools:** Lenis | Smooth scroll feel inside the phone |
| **Tools:** ShaderGradient | The moving molten glow (recreated in code) |
| **Tools:** ThreeUI / Aceternity | 3D card tilt and a soft spotlight sweep on the dashboards |
| **Tools:** Bklit UI | Chart lines drawing in on ARTHA |
| **Tools:** MotionSites, DesignPrompts | Category conventions for agency and portfolio intros (bold kinetic hero, one hot accent, 3D product moment). See the note below. |

**What I couldn't use, and why.** MotionSites' individual designs and prompts are behind an account and a paywall, so I used its categories and conventions, not a specific design. 100yearswithoutmonet.com didn't load. The X links (patch, ASO Runway, Krithi) can't be read without signing in. Unicorn Studio's free plan doesn't allow commercial work. **The inspo gallery photos won't appear in the video.** We don't own them, and the video is public, so their looks are recreated in code instead, the same way the reference board does it.

## Skills, named before use

- **Brag** (brag-slim mode): builds the video, the music and the render, as before.
- **Anatomy**: draws step 3's oven as a crafted isometric machine, showing Argus's three agents (train, test, debate) as the oven's racks. Anatomy is made for "explain a technical idea as a physical machine", which is exactly this.
- **Impeccable** (installed on your PC): a design critique of key stills before the final render.
- **frontend-design**: aesthetic direction while I build the scene layouts.
- Taste stays unused while its install is on hold.

## Shot-by-shot choreography (vertical; 120 BPM lo-fi house, beat = 0.5 s, every cut on a beat)

### 1. Hook: the recipe card (0.0 to 3.0)
- **0.0** Cream paper fills the frame, with a faint graph-paper grid and grain. A paper recipe card slides up from the bottom with a slight tilt, and a paper clip snaps onto its corner. Soft paper slide, then a clip "tick".
- **0.4** Space Mono label types on: `RECIPE Nº 01 · CRUMBS TO CODE`.
- **0.8** Agiven italic: *"How to bake"*
- **1.2** Robson, edge to edge, letters dropping in one by one with a little squash on landing: **A WEBSITE**
- **1.6** A pinch of cocoa pixel crumbs sprinkles across the card, each bouncing once. Tiny ticks on the 16ths.
- Hold to 2.9. The headline sits fully settled for 1.3 s.

### 2. Step 1, GATHER the crumbs (3.0 to 6.5)
- **3.0** Op-art ring transition: concentric cocoa and cream rings ripple out from the centre and land on step 1.
- **3.2** Robson **01 GATHER**. Agiven italic below: *"your ideas, your references."*
- **3.6 to 5.6** Five scrapbook scraps fly in one per beat and pin themselves down with layered parallax: a gouache circle-and-arc painting, a lavender cyanotype leaf print, a molten-gradient swatch, a type specimen ("Aa" in the four board fonts) and a sticky note reading "small business site?". Each lands with a paper-tap SFX.
- **6.0** The scraps tilt and slide together into one neat stack.

### 3. Step 2, KNEAD the design (6.5 to 10.0)
- **6.5** The stack squashes into a ball of latte-coloured dough with a springy squash and stretch.
- **6.8** Robson **02 KNEAD**. Next to it, the word **DESIGN** inflates in glossy balloon lettering (Duckie), cocoa with an orange highlight.
- **7.3 to 9.0** The dough splits into blocks that stretch and settle into a layout, one per beat, in flat Cartoon-modern colour with offset outlines. The blocks become the real **Argus** dashboard: its chunky outlined cards ("128 files scanned", "47 vulnerabilities", the severity donut) drop in with squash on landing. That fits, since Argus already has a soft neo-brutal look.
- Label (Space Mono): `thesis · argus, vulnerability detection`.

### 4. Step 3, BAKE the code (10.0 to 13.5)
- **10.0** The layout slides into a mocha oven door, an **Anatomy**-style isometric oven drawn as a crafted machine. Its three racks are labelled train / test / debate (Argus's agents), and a dial turns to "ship".
- **10.4** Robson **03 BAKE**. Code types on a dark mocha panel in Space Mono: `ideas.bake({ heat: "just right" })`.
- **10.8** Molten glow rises inside the oven, cream to orange, seen through reeded glass and heavily grained.
- **11.5** On a beat, the **ARTHA** dashboard rises out of the glow like bread, with a Premotio-style warp as it lifts. Its equity line and candles draw in from left to right (Bklit-style). Placeholder data as before.
- Label: `artha v1 · trading dashboard`.

### 5. Step 4, SERVE warm (13.5 to 17.0)
- **13.5** The heat-warp clears to cream. Robson **04 SERVE**.
- **13.8** A phone slides onto a paper doily like a plate, with three pixel-steam squiggles rising. Puli's live **portfolio** plays inside it with a smooth scroll: hero, then about, then "My work".
- **14.8 to 16.4** Three round "detail lenses" (Details.so) pop out of the phone one per beat, each with a tiny Space Mono caption: `3D hero`, `day / night`, `smooth scroll`.
- Label: `nuthan puli · curated portfolio`.

### 6. Who it's for (17.0 to 20.0)
- **17.0** Two kinetic ribbons of Robson type cross the frame diagonally, one cocoa and one lavender, like tape across the recipe card:
  - **SIMPLE, AFFORDABLE SITES FOR SMALL BUSINESSES**
  - **CAREFULLY CURATED PORTFOLIOS FOR INDIVIDUALS**
- **17.4 to 19.6** Each ribbon slows to a full stop for its read (about 2 s), then drifts on. The two ribbons are offset by a beat.

### 7. The logo, light (20.0 to 24.0)
- **20.0** Every crumb in the video gets swept together across the paper, as if by a brush, and gathers into the **light logo** (dark brown cat on cream). The crumbs land on the logo's own pixels and dissolve into the real image, as before but on cream.
- **20.8** The tail's pixel squares flutter once. The three orange sparkles pop: small, large, small.
- **21.3** **Crumbs to Code** in RL-Aqva/Fredoka cocoa, with "to" in orange. Under it, Agiven italic: *"Ideas, baked into code."*
- **21.8 to 24.0** A slow Agrumea-style settle. The paper drifts very slightly and the cat breathes. A final warm Rhodes chord, then the last frame is the settled logo.

## Sound

- **Music:** an original lo-fi house track at 120 BPM: warm Rhodes chords, a soft kick, swung hats, a round bass and vinyl crackle. It's cosier than v3's house. It's made in code as before, so no credit is needed.
- **Foley-style SFX, all in key and on the grid:** paper slides, a paper-clip snap, crumb ticks, a dough squish, an oven-dial click and a low "whoomp" of heat, a ding when the oven's done (on ARTHA's rise), a ceramic plate tap when the phone lands, and a soft chime for each sparkle.

## Open questions for Puli

1. Do you like "The Recipe" as the concept? Or do you want me to push one look (for example all cyanotype, or all inflatable type) instead of a tour of the board?
2. Do you have the real font files (RL-Aqva, Robson, Agiven Vintage, Duckie)? Otherwise I'll use the free stand-ins.
3. Are you happy with 24 s? Or tighter at about 20 s, by merging steps 1 and 2?
