# Claude skills

The skills are kept as git submodules under `vendor/`, each pinned to a
reviewed commit. Nothing is rewritten or re-licensed: every skill keeps its
upstream licence, and `scripts/add-skills.sh` copies that licence into any
project that uses the skill.

| Skill | Upstream | Licence | Use it for | Pinned |
| --- | --- | --- | --- | --- |
| Impeccable (`/impeccable`) | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Apache-2.0 (see its `NOTICE.md`) | design critique, polish and anti-slop checks on UI | `bc91dce` |
| Taste (`design-taste-frontend`) | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | MIT | opinionated frontend building rules for company sites | `952435f` |
| Brag slim (`/brag-slim`) | [latent-spaces/brag](https://github.com/latent-spaces/brag) | MIT | short launch videos for finished projects | `0637943` |
| Brag full (`/brag`) | same repo | MIT, music CC BY 4.0 | the classic Hyperframes launch-video workflow | `0637943` |

## Notes per skill

- **Impeccable** runs a small engine binary that it downloads from its own
  GitHub releases (checksum-pinned). Its optional design hook is not copied by
  `add-skills.sh`. For the hook, run `npx impeccable install` in the project and
  accept the hook.
- **Taste** is about 40 MB, mostly bundled photographs. Its scripts need
  Node 22+ and Chrome, Edge or Chromium. Upstream's plugin also adds a Stop
  hook (`gate.mjs`); the copied skill does not.
- **Brag**: `/brag-slim` is a single file and is the default. The full `/brag`
  uses `npx hyperframes` and bundles music by Sascha Ende under CC BY 4.0.
  Any video that uses that music must credit:
  **"Music: Sascha Ende, ende.app (CC BY 4.0)"**.

## Update a skill

```bash
git -C skills/vendor/impeccable fetch --depth 1 origin main
git -C skills/vendor/impeccable checkout FETCH_HEAD
# read what changed, then commit the new pin
git add skills/vendor/impeccable && git commit -m "Update Impeccable"
```

Update the commit in the table above too. Projects that already copied a
skill keep their version until you delete `.claude/skills/<name>` there and
run `add-skills.sh` again.
