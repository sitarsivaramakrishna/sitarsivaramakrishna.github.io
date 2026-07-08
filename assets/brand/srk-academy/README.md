# SRK Music Academy — Brand Kit

Official logo kit (2026) for SRK Music Academy. Source of truth for all SRK Academy logo usage on the site — always pull variants from here, not from external folders.

## Brand colors
- Maroon `#47121d`
- Gold `#c39a2d`
- Cream `#fcf6ed`
- Forest Green `#1e4030`
- Charcoal `#222`

## Variants (each in svg/, png/, jpg/, eps/ at 500px and 1000px)
| Name | Logo color | Background |
|------|-----------|------------|
| `gold-on-maroon` | gold | solid maroon (Primary brand variant) |
| `maroon-on-cream` | maroon | solid cream |
| `gold-on-green` | gold | solid forest green |
| `cream-on-charcoal` | cream | solid charcoal (Reversed White variant) |
| `maroon-transparent` | maroon | transparent (JPG: `maroon-on-white`) |
| `gold-transparent` | gold | transparent (JPG: `gold-on-white`) |

Missing from the original kit: `eps/maroon-transparent-1000.eps`.

Files were renamed from the delivered kit by verified content, because the kit's own names were unreliable ("Aletrnate - Reversed White 1000px" actually contained gold-on-green; "Maroon 500px_1" was 1000px artwork).

## Other files
- `brand-guidelines.pdf` — full brand guidelines
- `all-logos-preview.pdf` — one-page preview of all variants
- `all-logos-source.ai` — Adobe Illustrator source

## Gotcha when embedding the SVGs
These SVGs have only a `viewBox`, no `width`/`height` attributes — inside flex layouts with `max-height` + `width: auto` they can render at zero size. Add explicit `width`/`height` attributes to the `<svg>` tag on any copy used in the site (this was done for `assets/images/srk-academy-logo-2026.svg` and `-gold.svg`).

## Current site usage (derived from this kit)
- `favicon.svg`, `favicon-32.png` — gold "SRK" monogram (Georgia Bold) on maroon; the full logo is illegible at tab size, so tab icons use the monogram
- `favicon-192.png` — the sitar cropped from gold-transparent-1000.png (rotated upright, wordmark/crescent fragments erased, lines thickened) on maroon
- `assets/images/srk-academy-logo-2026.svg` — maroon-transparent-500 + width/height fix (guru page header)
- `assets/images/srk-academy-logo-2026-gold.svg` — gold-transparent-1000 + width/height fix (homepage explore card)
