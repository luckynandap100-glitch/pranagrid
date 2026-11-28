"""Automated HTML5 semantic and WCAG accessibility checks."""

from pathlib import Path

HTML_PATH = Path(__file__).resolve().parent.parent / "src" / "static" / "index.html"


def test_html_accessibility_landmarks_and_controls() -> None:
    html = HTML_PATH.read_text(encoding="utf-8")
    assert '<html lang="en"' in html
    assert 'class="skip-link"' in html
    assert 'role="banner"' in html
    assert 'role="main"' in html
    assert 'role="contentinfo"' in html
    assert 'aria-live="polite"' in html
    assert 'role="img"' in html
    assert 'scope="col"' in html
