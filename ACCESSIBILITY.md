# Accessibility (WCAG 2.1 AA/AAA)

- **Mathematically Verified Color Contrast (`tests/test_a11y_contrast.py`):** Automated test parses `static/css/tokens.css` and asserts `>= 7.0:1` primary text contrast and `>= 4.5:1` muted/button contrast across all 3 themes (**Dark**, **Light**, **High-Contrast**).
- **Semantic Structure & Keyboard Navigation (`tests/test_a11y_html.py`):** `<header>`, `<nav>`, `<main id="main-content">`, `<footer>`, skip-to-content link, `:focus-visible` outlines, `aria-live="polite"` status announcements, and explicit `<label for=...>` bindings for every control.
- **Motion & Language Inclusivity:** `@media (prefers-reduced-motion: reduce)` support and instant **English / हिन्दी** bilingual switching.
