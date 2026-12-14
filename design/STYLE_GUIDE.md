# RCD Sellers Portal Visual Style Guide

## Approved direction

Use the approved **v3 - Open House** direction. It is green-led, warm, mobile-first and intentionally free of decorative shadows. The visual preview is [preview-v3.html](./preview-v3.html).

The reference source values are:

- Logo: `#FCE800` and `#B89830` (sampled estimates because the logo is a rendered mark).
- Website: `#FEC600` and `#15A34A` (sampled from the public website).
- Status map: `#11221A`, `#26372F` and `#FFFFFF` (sampled; this is a source reference, not a lot-status palette).
- Mobile concept: used for spacing, rounded cards and a floating navigation direction only.

The approved UI palette is:

| Token | Value | Use |
| --- | --- | --- |
| `--rcd-color-ink` | `#17211B` | Primary text, sidebar, selected state |
| `--rcd-color-muted` | `#56615A` | Secondary text and inactive icon labels |
| `--rcd-color-line` | `#DCE1DD` | Borders and dividers |
| `--rcd-color-wash` | `#F4F6F4` | Page and neutral surfaces |
| `--rcd-color-paper` | `#FFFFFF` | Cards and controls |
| `--rcd-color-green` | `#12663A` | Primary actions and brand emphasis |
| `--rcd-color-yellow` | `#FFC600` | Warm accent and selected indicator |

## Typography

Figtree is the self-hosted UI typeface. Use the two local WOFF2 files under [design/](./) and load them through [tokens.css](./tokens.css). Do not link Google Fonts or another third-party font service.

- Display: 34 px / 1.05, weight 850
- H1: 28 px / 1.05, weight 800
- H2: 22 px / 1.20, weight 750
- H3: 19 px / 1.20, weight 750
- Body: 15 px / 1.50, weight 400
- Small: 13 px / 1.50, weight 600
- Caption: 12 px / 1.50, weight 600

Use negative tracking only for short display headings. Preserve normal spacing for dense controls and tables.

## Contrast

All palette combinations used for text have been checked:

| Pair | Ratio |
| --- | --- |
| Ink `#17211B` on white `#FFFFFF` | 16.54:1 |
| Green `#12663A` with white text | 7.03:1 |
| Ink `#17211B` on yellow `#FFC600` | 10.50:1 |
| Muted `#56615A` on white | 6.46:1 |
| Muted `#56615A` on wash `#F4F6F4` | 5.94:1 |

Never place white text on brand yellow. Never use the sampled website green `#15A34A` for small text on white; it is 3.30:1 and is decorative only.

## Components

### Buttons

- Minimum height: 44 px; primary mobile actions: 52 px.
- Primary: green background, white text.
- Secondary: white background, ink text, medium/ink border.
- Accent: yellow background, ink text only.
- Keep one strong primary action per screen or decision step.
- Use pill-shaped buttons for mobile navigation and primary actions.

### Filter chips

- Minimum height: 44 px.
- Unselected: white, line border, ink text.
- Selected: ink background, white text.
- On a white surface, selected chips need no shadow.
- Do not use pills for dense data-table actions.

### Inputs

- Minimum height: 44 px.
- 8 px radius for regular fields.
- 999 px radius for mobile search fields.
- Border: `#AEB8B1` or `#C5CCC7`, as approved in the component context.
- Error, focus and disabled states must have a visible border and text or icon; do not rely on red or gray alone.

### Cards

- Mobile cards: 24 px radius, white surface.
- Property photos: 18 px radius inside cards.
- Generous 16 px to 24 px page padding.
- No default card shadow. Use the floating navigation only when elevation is needed.
- Keep no more than one primary action in a card.

### Floating bottom bar

The icon-only bottom bar is based on v3. Each icon control must have:

- A 52 px target, with at least 44 px of interaction area.
- A visible 12 px text label or an accessible text label if the icon-only presentation is selected.
- `aria-label` or an associated text label that names the destination.
- `aria-current="page"` on the active item.
- A visible active state: dark circular surface plus yellow icon/text in v3.
- A fixed or sticky implementation only after checking the page's keyboard focus and viewport behavior.

Do not use font-size-zero text as a substitute for accessible labels.

## Lot statuses

Lot statuses are separate from the status-map legend. Use every status label with a letter/icon/pattern and text. No status may be represented by color alone.

| Status | Background / pattern | Border | Text / ratio |
| --- | --- | --- | --- |
| Available | `#D5EFDD` | `#2C7A48` | Ink / 13.56:1 |
| On-Hold | Diagonal amber pattern `#FFE0B0` to `#F6C675` | `#94590A` | Ink / 13.03:1 |
| Reserved | Blue dot pattern on `#DBE6FF` | `#2B539F` | Ink / 13.21:1 |
| Sold | `#4D5650` | `#343B36` | White / 7.60:1 |
| Unavailable | Diagonal gray pattern `#E8EAE9` to `#C9CECA` | `#6D766F` | Ink / 13.68:1 |

Recommended non-color symbols:

- Available: `A` plus a filled circle.
- On-Hold: `H` plus a clock or striped pattern.
- Reserved: `R` plus a diamond or dotted pattern.
- Sold: `S` plus a solid square.
- Unavailable: `U` plus a diagonal stripe.

Keep a text label such as “Available” next to or below the badge on every screen. Polygons on maps need the text and pattern at an adequate zoom level.

Do not mix these lot statuses with the internal status map set: Completed, Ongoing and For Award are not lot statuses.

## Spacing and radius

- 390 px is the primary mobile layout width.
- Base spacing scale: 4, 8, 12, 16, 20, 24, 32 and 40 px.
- Small controls: 8 px radius.
- Cards and sheets: 24 px radius.
- Pills and bottom navigation: 999 px.
- Table density and card density may differ, but touch targets remain at least 44 px.

## Accessibility

- Target WCAG 2.2 AA.
- Minimum interactive target: 44 px in both dimensions.
- Visible keyboard focus is required on all controls and map drawers.
- HTMX swaps must announce changed content and move focus appropriately.
- Status never appears only as color.
- Navigation items must have accessible names independent of icon graphics.
- Do not include invented policy, quotas or fees as final data.
- Never label inventory or delivery data “Live”; use an as-of time for NOAH-imported values.
- Use the HTML `lang` attribute and avoid inline scripts in Django templates.

## Layout do and don't

Do:

- Lead with large, clear property imagery.
- Use generous white space and bold headings.
- Show one strong primary action in the mobile viewport.
- Use pill chips for quick filters.
- Keep tables dense and scannable on desktop.

Do not:

- Use React, Vue or native app scaffolding.
- Copy buy/sell tabs or favorites from the mobile concept.
- Put yellow text or white text on a yellow surface.
- Turn the brand green into all text and borders; it is strongest in primary actions.
- Use shadows on standard cards.
- Use inline `<script>` blocks or inline `style` attributes.
- Add “Live” inventory labels.
