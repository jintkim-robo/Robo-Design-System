# Presentation Layer

The presentation layer converts the Robo Design System into a repeatable, brand-aware slide-generation system.

## Workflow

1. Define audience, decision, evidence, and output.
2. Choose the correct Robo brand.
3. Write one conclusion-oriented title per slide.
4. Choose a semantic layout from the slide's question.
5. Choose that brand's Core or Expressive variant.
6. Generate editable PPTX.
7. Render and run structural + visual QA.

## Brand is not a skin

Robo Co-op, Robo Lab, Co-op Lab, and Robo University have different visual grammar, not only different colors.

See `../contracts/brands.json` and `../visual-systems/`.

## Storyline rule

Titles should express the conclusion rather than only naming a topic. Reading the slide titles alone should reveal the deck's argument.

## Layouts

See `layouts/catalog.md`.

Layouts are semantic structures shared across brands. The brand variant changes notation, motif, panel treatment, and visual emphasis while preserving the information structure.

## Robo Lab technical language

See `components/tech.md`.

Robo Lab Core is the normal system/AI mode. Robo Lab Cyber is the more expressive option: a measured cyberpunk treatment with grids, traces, corner brackets, and high-contrast system notation.

Robo Lab Light Blue (`robo-lab-light`) is the default for client-facing proposals, discussion papers and client reports: an ice-blue page, `<tag/>` header, hairline rules and numbered rings. See `../visual-systems/robo-lab.md` and the example `../generator/examples/robo-lab-light-proposal.json`.

## Taste

Taste axes remain useful for authoring, but the canonical output is a brand-owned variant from `../contracts/variants.json`.
