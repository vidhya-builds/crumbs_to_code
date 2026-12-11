# Crumbs to Code

The studio hub for **Crumbs to Code**, Puli's freelance design and build studio.

This repo holds everything a new project draws from: the brand, the design
reference board and inspiration, and the Claude skills we build with.
Client projects are **not** built here. Each one gets its own repo and pulls
what it needs from this hub.

<p align="center">
  <img src="brand/logo/logo-original.jpg" alt="Crumbs to Code logo, light and dark variants: a sleeping cat curled in a circle, its tail breaking into pixel squares" width="560">
</p>

## What's inside

```
brand/
  logo/              logo-original.jpg (both variants), logo-light.jpg, logo-dark.jpg
    svg/             vector versions of the logo
reference-board/     the design reference board (open index.html in a browser)
  inspo/             Puli's inspiration images used on the board
skills/
  vendor/            Claude skills, pinned as git submodules (Impeccable, Taste, Brag)
  README.md          what each skill is for, its licence, how to update it
.claude/skills/      links so the skills work when you open Claude Code in this repo
scripts/
  add-skills.sh      copies the skills into a new project
CREDITS.md           third-party licences and required credits
```

## Clone the hub

```bash
git clone --recurse-submodules --shallow-submodules https://github.com/vidhya-builds/crumbs_to_code.git
```

Already cloned without submodules? Run `git submodule update --init --depth 1`.

## Start a new project from the hub

1. Create the project's own repo and clone it next to the hub.
2. Copy in the Claude skills:
   ```bash
   ../crumbs_to_code/scripts/add-skills.sh .            # impeccable, taste, brag-slim
   ../crumbs_to_code/scripts/add-skills.sh . brag       # add the full /brag too, if needed
   ```
   Each skill lands in `.claude/skills/<name>/` with its licence and a
   `SOURCE.txt` that records the exact upstream commit. Commit them to the project.
3. Copy the brand or reference assets you need (logo, inspo images) from
   `brand/` and `reference-board/`. Copy rather than link, so the project
   repo stands on its own.
4. Keep project-specific design notes in the project repo. Anything reusable
   across clients (a new style, font or reference) comes back here.

## Reference board

`reference-board/index.html` is a single page with no build step. Open it in
a browser, or publish the folder as-is. It keeps its own copies of
`logo-light.jpg` and `logo-dark.jpg` so it works on its own; the masters live
in `brand/logo/`. To add inspiration, put the image in `reference-board/inspo/`
as the next `inspo-N.jpg` and add an entry to the `gal` array in `index.html`.

## Skills

See [skills/README.md](skills/README.md). The rule for working with Claude:
say which skill you're about to use before using it.
