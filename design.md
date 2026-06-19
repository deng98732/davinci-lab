# DaVinci Lab Design System

> **Brutalist Editorial** — raw precision, magazine-grade typography, warm paper minimalism.
> Every new page in this project MUST follow this spec for visual consistency.

---

## 1. Color Palette

### Light Mode (default)

| Token | CSS Variable | Hex | Usage |
|-------|-------------|-----|-------|
| **Paper** | `--paper` | `#F5F0EB` | Page background |
| **Ink** | `--ink` | `#1A1A1A` | Primary text, headlines |
| **Ink Dim** | `--ink-dim` | `#6B6B6B` | Body text, secondary copy |
| **Ink Faint** | `--ink-faint` | `#B0B0B0` | Meta text, labels, placeholders |
| **Accent** | `--accent` | `#2563EB` | Hover states, links, active indicators |
| **Border** | `--border` | `#E5E0DA` | Dividers, card borders, grid lines |
| **Surface** | `--surface` | `#FFFFFF` | Card backgrounds, overlays |
| **Shadow** | `--shadow` | `0 1px 3px rgba(0,0,0,.04)` | Subtle elevation (use sparingly) |

### Dark Mode

| Token | Hex | Usage |
|-------|-----|-------|
| `--paper` | `#0D0D0D` | Page background |
| `--ink` | `#F0F0F0` | Primary text |
| `--ink-dim` | `#999` | Body text |
| `--ink-faint` | `#555` | Meta text |
| `--accent` | `#3B82F6` | Hover / active |
| `--border` | `#2A2A2A` | Dividers |
| `--surface` | `#1A1A1A` | Cards |
| `--shadow` | `0 1px 3px rgba(0,0,0,.3)` | Elevation |

```css
:root {
  --paper: #F5F0EB;
  --ink: #1A1A1A;
  --ink-dim: #6B6B6B;
  --ink-faint: #B0B0B0;
  --accent: #2563EB;
  --border: #E5E0DA;
  --surface: #FFFFFF;
  --shadow: 0 1px 3px rgba(0, 0, 0, 0.04);
}
[data-theme="dark"] {
  --paper: #0D0D0D;
  --ink: #F0F0F0;
  --ink-dim: #999;
  --ink-faint: #555;
  --accent: #3B82F6;
  --border: #2A2A2A;
  --surface: #1A1A1A;
  --shadow: 0 1px 3px rgba(0, 0, 0, 0.3);
}
```

---

## 2. Typography

### Font Family

```
font-family: 'Inter', system-ui, sans-serif;
```

Google Fonts import: `Inter:ital,wght@0,100..900;1,100..900`

**No other fonts.** Do NOT use Orbitron, Bebas Neue, Syne, DM Sans, or any display face. Inter only.

### Type Scale

| Level | Size | Weight | Line Height | Letter Spacing | Usage |
|-------|------|--------|-------------|----------------|-------|
| **Hero** | `clamp(4rem, 10vw, 9rem)` | 900 | 0.95 | `-0.03em` | Main headline |
| **H2** | `clamp(2rem, 5vw, 4rem)` | 900 | — | `-0.03em` | Section titles |
| **Category Letter** | `7rem` | 900 | 1 | `-0.04em` | Decorative drop cap |
| **Card Title** | 18px | 700 | 1.35 | — | Knowledge card heading |
| **Category Title** | 1.3rem | 700 | — | — | Category section heading |
| **Detail Name** | 18px | 700 | — | — | Pipeline detail title |
| **Pipeline Node** | 22px | 800 | — | `-0.02em` | Pipeline node name |
| **Body** | 14-16px | 400 | 1.7-1.9 | — | Card content, descriptions |
| **Caption / Label** | 11-13px | 500 | — | `0.02-0.3em` | Eyebrows, nav, footer |
| **Badge / Tag** | 10px | — | — | `0.03-0.06em` | Level badges, tags |
| **Small Button** | 10px | 500-600 | — | `0.06em` | Source links, action buttons |

### Key Rules

- **Hero headlines**: 40-50% viewport height, weight 900, tight line-height (0.95), negative letter-spacing
- **Section eyebrows**: 11px, `letter-spacing: 0.3em`, uppercase, `--ink-faint` color
- **All uppercase elements**: nav links, eyebrows, buttons, tags — `text-transform: uppercase`
- **No italic, no underline** — weight and size create hierarchy, not decoration

---

## 3. Spacing & Whitespace

### Section Spacing

| Context | Value |
|---------|-------|
| Section top padding | `160px` |
| Section bottom padding | `80px` |
| Section horizontal padding | `80px` |
| Navbar height | `64px` (CSS variable `--nav-h`) |
| Card padding | `40px` |
| Pipeline node padding | `48px 36px` |
| Material card padding | `24px` |
| Content top border gap | `20px` padding-top + `1px` border |

### Grid Gaps

| Context | Gap |
|---------|-----|
| Category grid (left rail + cards) | `80px` |
| Cards grid (2-col) | `1px` (border-as-gap pattern) |
| Pipeline nodes (3-col) | `1px` (border-as-gap pattern) |
| Material cards (auto-fill) | `1px` |
| Pipeline visuals (wheel + tree) | `48px` |
| Tag / button clusters | `6-8px` |

### Whitespace Rules

- **Massive whitespace is the design.** 160px top padding on every section. Do NOT reduce it.
- **Mobile (≤768px)**: section padding drops to `80px top, 60px bottom`, horizontal `24px`
- **Tablet (≤1024px)**: category grid collapses to single column
- Navbar lives in its own 64px zone — all content starts below it (`calc(var(--nav-h) + Npx)`)

---

## 4. Component Styles

### 4.1 Cards

```css
.card {
  background: var(--surface);
  padding: 40px;
  cursor: pointer;
  border: 2px solid transparent;
  border-radius: 0;           /* SHARP CORNERS — no rounding */
  transition: border-color 0.2s;
}
.card:hover {
  border-color: var(--accent); /* ONLY border changes, no transform/scale/shadow */
}
```

| Property | Value |
|----------|-------|
| `background` | `var(--surface)` |
| `border` | `2px solid transparent` (normal), `2px solid var(--accent)` (hover) |
| `border-radius` | **0** (sharp corners, brutalist) |
| `padding` | `40px` |
| `box-shadow` | **none** |
| `transform` on hover | **none** — no lift, no scale |
| Expand animation | `max-height 0→2000px`, `0.5s cubic-bezier(.25, .1, .25, 1)` |

### 4.2 Navbar

```css
.topnav {
  position: fixed; top: 0; left: 0; right: 0;
  height: var(--nav-h);     /* 64px */
  background: var(--paper);
  border-bottom: 1px solid var(--border);
  display: flex; align-items: center;
  padding: 0 40px;
  z-index: 100;
}
```

| Property | Value |
|----------|-------|
| Height | `64px` |
| Background | `var(--paper)` |
| Border | `1px solid var(--border)` bottom only |
| Logo | `15px / 700` weight, no icon, just text |
| Nav links | `11px / 500`, `letter-spacing: 0.1em`, uppercase |
| Nav link padding | `8px 12px` |
| Logo right margin | `48px` |
| Action buttons | `34×34px`, `1px solid var(--border)`, no background |
| Border radius | **0** on all nav elements |

### 4.3 Buttons

```css
.nav-btn, .src-btn, .mat-btn {
  border: 1px solid var(--border);
  background: transparent;
  border-radius: 0;          /* NO rounded buttons */
  font-family: inherit;
  transition: color 0.2s, border-color 0.2s;
}
:hover {
  color: var(--ink);
  border-color: var(--ink-faint);
}
```

| Property | Value |
|----------|-------|
| `background` | `transparent` (never filled) |
| `border` | `1px solid var(--border)` |
| `border-radius` | **0** (sharp) |
| Hover | border darkens + text darkens, no background fill |

**Size variants:**

| Variant | Font | Padding | Letter Spacing |
|---------|------|---------|----------------|
| Nav link | 11px/500 | 8px 12px | 0.1em |
| Source btn | 10px/500 | 5px 10px | 0.06em |
| Material btn | 10px/600 | 8px 4px | 0.06em |
| Nav icon btn | 15px | 34×34px fixed | — |

### 4.4 Tags & Badges

```css
.tag, .lvl, .mat-tag {
  font-size: 10px;
  padding: 2px 8px;
  border: 1px solid var(--border);
  border-radius: 0;          /* SHARP */
  letter-spacing: 0.03-0.06em;
  text-transform: uppercase;
}
```

**No filled background tags.** All tags are outlined (1px border, transparent background). The accent color only appears on the "NEW" badge's border.

### 4.5 Dividers & Rules

| Element | Style |
|---------|-------|
| Section divider | `1px solid var(--border)` on top/bottom of pipeline section |
| Card content divider | `1px solid var(--border)` as `border-top` with `padding-top: 20px` |
| Source links divider | Same as card content — `border-top: 1px solid var(--border)` |
| Hero rule | `width: 40%`, `height: 1px`, `background: var(--border)` |
| Footer divider | `border-top: 1px solid var(--border)` |
| Search results | `border-bottom: 1px solid var(--border)` per item |

---

## 5. Motion & Interaction

### Transitions

```css
/* Theme switch */
transition: background 0.3s, color 0.3s;

/* Border / color hover */
transition: color 0.2s, border-color 0.2s;

/* Card expand */
transition: max-height 0.5s cubic-bezier(.25, .1, .25, 1);

/* Scroll reveal */
transition: opacity 0.6s ease, transform 0.6s ease;
```

### Interaction Rules

| Interaction | Behavior |
|-------------|----------|
| Card hover | Border changes from `transparent` → `var(--accent)`. **No lift, no shadow.** |
| Button hover | Text `--ink-dim` → `--ink`, border `--border` → `--ink-faint` |
| Nav link active | Bold color change: `--ink-dim` → `--ink` |
| Pipeline node active | Bottom border `3px solid transparent` → `var(--accent)`. Background `surface` → `paper`. |
| Scroll reveal | `opacity: 0` + `translateY(24px)` → visible via IntersectionObserver |
| Search overlay | Slides in below navbar with `box-shadow: 0 8px 24px rgba(0,0,0,.06)` |
| No scale transforms | Scale / translateY on hover is **forbidden**. Flat. |

---

## 6. Layout Principles

### Grid System

- **12-column implied** — realized as 2-col (260px + 1fr) for category layout
- **Border-as-gap** pattern: set `background: var(--border)` on grid container, `gap: 1px` to create 1px grid lines
- Material cards: `repeat(auto-fill, minmax(280px, 1fr))`

### Responsive Breakpoints

```css
/* Tablet (≤1024px) */
@media (max-width: 1024px) {
  .cat-grid { grid-template-columns: 1fr; }
  .cat-sticky { position: static; }
  .pipeline-nodes { grid-template-columns: 1fr; }
  .pipeline-visuals { grid-template-columns: 1fr; }
}

/* Mobile (≤768px) */
@media (max-width: 768px) {
  .hero { padding: calc(var(--nav-h) + 20px) 24px 60px; }
  .hero-h1 { font-size: 3.5rem; }
  .cat-section, .practice-section, .pipeline-section { padding: 80px 24px 60px; }
  .cards-grid { grid-template-columns: 1fr; }
  .nav-links { display: none; }
  .footer { padding: 24px; flex-direction: column; gap: 8px; text-align: center; }
}
```

### What We Never Use

| ❌ Forbidden | ✅ Use Instead |
|-------------|---------------|
| `border-radius` (rounded corners) | `border-radius: 0` (sharp) |
| `box-shadow` on cards | Flat, border-only |
| `backdrop-filter` / glassmorphism | Solid `var(--surface)` backgrounds |
| Gradients (`linear-gradient`, `radial-gradient`) | Solid colors |
| Neon / glow (`text-shadow`, `box-shadow` glow) | Nothing. Shadows are structural only. |
| Colored backgrounds on tags | 1px outline only |
| `transform: scale()` or `translateY()` on hover | No lift. Border color change only. |
| Display fonts (Orbitron, Bebas) | Inter only |
| Ornamental dividers | 1px solid `var(--border)` |

---

## 7. Background Canvas

The page uses a subtle `<canvas id="bg-canvas">` with organic flowing lines:

- **12 particles** drifting + responding to mouse position (300px radius)
- **Opacity**: `0.03` (light), `0.04` (dark) — barely visible
- **Stroke color**: `rgb(100,90,75)` light / `rgb(220,215,205)` dark
- **Line width**: 1px
- **No neon, no glow, no saturated colors**

---

## 8. Quick Reference Card

```
┌─────────────────────────────────────────────────────────┐
│  BRUTALIST EDITORIAL DESIGN SYSTEM                       │
├─────────────────────────────────────────────────────────┤
│  Font:        Inter (100-900), system-ui fallback        │
│  Background:  #F5F0EB (light) / #0D0D0D (dark)          │
│  Text:        #1A1A1A → #6B6B6B → #B0B0B0               │
│  Accent:      #2563EB — borders ONLY, never backgrounds  │
│  Corners:     0px — sharp, always                        │
│  Borders:     1px solid #E5E0DA                          │
│  Shadows:     almost never. If needed, 0 1px 3px         │
│  Padding:     40px cards, 160px sections, 80px horizontal│
│  Gap:         1px grid, 80px layout, 6-8px inline        │
│  Hover:       border-color change. NO lift, NO scale.    │
│  Motion:      0.2-0.6s ease                              │
└─────────────────────────────────────────────────────────┘
```
