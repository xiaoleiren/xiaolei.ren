# Validation and acceptance (V4)

## Completed checks

- The owner selected the MUST-inspired palette. The original V3 blue #145BBB is unchanged, along with the V3 dark-mode blue. Gold has been replaced with vivid yellow #FFDD00 for both modes. The selected palette is now the only one in the site and the preview; comparison controls are removed.
- Blue text on white has a 6.47:1 contrast ratio. Dark-mode blue, blue text on a pale yellow award panel, and bright yellow text on a dark award panel each exceed 4.5:1. Yellow on white is a decorative accent only; it is not used for small body text.
- All V3 academic content and existing images were compared byte-for-byte and are unchanged. The two provided lab room photos informed the palette only and are not included.
- Source YAML/TOML/front matter parse. 13 production routes including 404, 12 preview pages, seven main navigation links, five course pages, five students, ten bibliography records, seven DOI links, five homepage selected publications. All site-owned links and required experience anchor resolve; CV page remains removed.
- Offline preview JS syntax and mock-DOM logic tests pass for navigation across all 12 pages, anchor routing, publication search, and dark mode. No duplicate HTML IDs; source gate Python compiles, shell syntax passes.

## Remaining acceptance gate

The local environment lacks a working Ruby/Jekyll runtime and a local browser executable. The cloud browser cannot access local file URLs. Therefore actual Jekyll build, browser-rendered desktop/mobile visual inspection, and Netlify Deploy Preview remain required before production.

The ZIP includes the full project, Github verification workflow, Netlify config and build gate. The separate HTML is an offline design preview using the same content and CSS; the actual upstream al-folio page shell may differ. No production changes have been made.
