# Anti-Slop Design Stack

One job, one pick. AI interfaces fail in predictable ways — purple gradients,
identical card grids, generic copy, motion for its own sake. This bundle maps
each design job to the single skill that does it best, instead of loading ten
overlapping design skills and hoping they agree.

Guide: https://www.museaicodes.com/agent-skills/anti-slop-design-stack

## The stack

| Job | Pick | Where it lives | Label |
|---|---|---|---|
| Official baseline | `frontend-design` | [`skills-imported/frontend-design`](../../skills-imported/frontend-design/SKILL.md) | Curated import, licence in folder |
| Landing-page art direction | `design-taste-frontend` | [`skills-imported/design-taste-frontend`](../../skills-imported/design-taste-frontend/SKILL.md) | Curated import |
| Self-review: shape, critique, audit, polish | `impeccable` | [`skills-imported/impeccable`](../../skills-imported/impeccable/SKILL.md) | Curated import |
| UX rules, palettes, styles database | `ui-ux-pro-max` | [`skills-imported/ui-ux-pro-max`](../../skills-imported/ui-ux-pro-max/SKILL.md) | Curated import |
| Motion and invisible polish | `emil-design-eng` | [`skills-imported/emil-design-eng`](../../skills-imported/emil-design-eng/SKILL.md) | Curated import |
| Always-on slop filter | `antislop` + `antislop-ui` | [`skills-imported/antislop`](../../skills-imported/antislop/SKILL.md) | Curated import |
| Brand pages, dealt themes, finish gates | `hallmark` | https://github.com/Nutlope/hallmark | Upstream, not yet imported |
| Dashboards, forms, tables | `no-slop-ui` | https://github.com/LeoStehlik/no-slop-ui | Upstream, not yet imported |
| Moodboard-first workflow | `no-slop-design` | https://github.com/agshinrajabov/no-slop-design | Upstream, not yet imported |
| Slop taxonomy, quick workflows | `design-anti-slop` | https://github.com/prathameshagrawal/design-anti-slop | Upstream, not yet imported |
| Agent-UI components (trees, traces, approvals) | `affectui` | https://github.com/flohoeller/affectui | **Resource, vendor-promoted** — component library with a Pro tier, not a skill; link only, nothing vendored |

## How to use it

1. **Start with direction, not components.** Pick one art-direction skill for
   the surface you are building (landing, dashboard, brand page) and let it set
   type, colour and layout before any code.
2. **Keep the filter on.** `antislop` is the cheap always-loaded check that
   catches generic defaults early.
3. **Review with a different skill than you built with.** Build with taste,
   critique with impeccable — same-skill review rubber-stamps its own choices.
4. **Motion last.** Add `emil-design-eng` polish only after layout and copy
   survive review; animation cannot rescue a generic page.
5. **Read before you install.** Imports here are pinned snapshots with
   attribution; upstream skills are their authors' work under their own
   licences. Scripts in any skill should be read before running — see
   [`SECURITY.md`](../../SECURITY.md).

## Honest labels

- **Curated import** = pinned snapshot in this repo, attributed, not ours.
- **Upstream, not yet imported** = evaluated and recommended, but the files are
  not republished here; install from the author's repo.
- **Resource, vendor-promoted** = a product/library with a paid tier. Listed
  because it is useful, labelled because it is commercial. No payment was
  received for this listing.

♥ [Sponsor the project](https://github.com/sponsors/aicodedecode) · Built by
[Abhit Tomar](https://www.museaicodes.com) · Catalog: 950 originals + 2,535
curated imports = 3,485 skills.
