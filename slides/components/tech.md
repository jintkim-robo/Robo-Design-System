# Robo Lab System Components

These components define Robo Lab's technical presentation language.

## Core principle

Technical treatment must reveal system structure. It must never exist only to make a slide look “tech”.

## System header

Format:
`// ROBO_LAB · <SECTION> · <NN>`

Use for experiment, architecture, AI, automation, and system decks. Keep it small and subordinate to the title.

## Terminal window

Use for real agent activity, API behavior, prompt/output, commands, or operational status.

- concise lines
- real content only
- one highlighted line maximum
- no fictional decorative code

## System grid

Robo Lab Core uses a restrained grid. Robo Lab Cyber may use a denser grid and trace/corner cues.

The grid is infrastructure, not wallpaper.

## Metric card

- metric dominates
- label is short
- interpretation is one sentence maximum
- Electric Cyan is the active signal, not a fill for every object

## System diagram

- left-to-right by default
- no crossing connectors unless unavoidable
- group by semantic layer
- label relationships only when needed
- distinguish humans, AI, data, and systems through role and structure, not color alone

## Cyber mode

Cyber mode is intentionally a little cyberpunk:

- blacker base surface
- sharper system framing
- grid / trace cues
- Electric Cyan signal
- Tech Orange interruption

Avoid neon overload, hacker-green clichés, fake code, gratuitous glow, and borrowed visual identity from other brands.

## Light Blue mode (`robo-lab-light`)

The client-facing variant swaps the `// ROBO_LAB · SECTION · NN` header for a frame:

- `<tag/>` top-left (mono, bold, Primary) — set per slide with `slide.tag`, defaults to the section
- `ROBO LAB` + mark top-right
- hairline rules top and bottom
- footer `NN / SECTION` · `meta.footer / meta.date` · `NN / TOTAL`

No grid, no terminal styling. Structure is shown with rules, numbered rings and alignment rather than boxes. Full spec: `../../visual-systems/robo-lab.md`.
