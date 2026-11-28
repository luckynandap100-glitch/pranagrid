const THEMES = ["dark", "light", "high-contrast"];

export function initTheme(buttonSelector) {
  const btn = document.querySelector(buttonSelector);
  let idx = 0;
  if (!btn) return;
  btn.addEventListener("click", () => {
    idx = (idx + 1) % THEMES.length;
    const next = THEMES[idx];
    document.documentElement.setAttribute("data-theme", next);
    btn.textContent = `Theme: ${next}`;
  });
}
