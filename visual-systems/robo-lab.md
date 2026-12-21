# Robo Lab Visual System

**Work Together — Pioneering Systemic Lab**

Robo Lab makes systems, experiments, and traces visible.

## Core
Dark navy, Electric Cyan, precise grids, module IDs, status notation, system diagrams.

## Cyber
Blacker surfaces, denser grid, corner brackets, trace cues, cyan signal, Tech Orange interruption.

## Light Blue (`robo-lab-light`)
The default for client-facing work: proposals, discussion papers, IT sales and partner decks, and monthly client reports. It is built from the light theme in `tokens/brands/robo-lab.json` and the layout grammar of recent Robo Lab client decks.

**Palette**

| Role | Hex | Use |
|---|---|---|
| Page | `#F6FAFE` | Ice Blue mixed with white. Every slide background. |
| Text | `#20305B` | Midnight Blue. Titles and body. |
| Muted | `#506783` | Subtitles, notes, footer label. |
| Primary | `#007DD1` | `<tag/>`, active step, first-column labels, key numbers. |
| Rule | `#B7CCDE` | Hairlines, inactive rings, table rules. |
| Sunken | `#EAF4FC` | The one panel that needs a fill (lead node, screen). |
| Emphasis | `#D15C34` | Tech Orange darkened for contrast on the light page. One emphasis per slide, or the internal-only footer label. |
| Context | `#A9BFD3` | Bars and series that are context, not the point (`visual.context`). |

Electric Cyan `#00C3FF` and Sky Blue `#65B2F5` are too light for text on this page; use them only as thin lines or chart fills next to a label.

**Slide frame**

- Top-left `<tag/>` in Roboto Mono, bold, Primary — a lowercase, underscore-joined name for the slide (`<phase_plan/>`, `<kpi/>`).
- Top-right `ROBO LAB` in bold Midnight Blue with the Robo Lab mark (`generator/assets/robo-lab-mark.png`, rendered from `assets/logos/robo-lab/robo-lab-mark.svg`).
- Hairline rules at the top (y 0.78 in) and bottom (y 7.04 in).
- Footer in three parts: `NN / SECTION` in Primary at the left, the deck label (`DISCUSSION PAPER — <client> / <date>`) at the right in Muted, then `NN / TOTAL` in mono.
- Title: one conclusion sentence, 28 pt bold, ending with 「。」 in Japanese. In hand-built decks, an optional 14 pt Muted line under it carries the supporting point (the generator draws the title only).

**Composition**

- Prefer hairline rules, numbered rings and whitespace to filled boxes. A panel is a rule with a short Primary lead, not a card.
- Steps are numbered rings on a line; the active step is Primary, the rest are Rule-coloured.
- Tables and charts come from the `table` and `chart` layouts in the generator:
- Tables have no fills: a Primary rule under a mono header, Rule-coloured hairlines between rows, the first column bold Primary.
- Charts: one Primary series for the point, Context grey-blue for the rest, Tech Orange only for the single bar or point the title talks about. Label values directly; hide the value axis.
- Internal-only decks set `meta.internal: true`; the footer label turns Tech Orange so they are not mistaken for client copies.

Cyberpunk is a spice, not a costume. No fake code, gratuitous neon, or borrowed Kakao styling.
