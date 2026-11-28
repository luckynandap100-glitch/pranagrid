export function qs(selector) {
  return document.querySelector(selector);
}

export function setText(selector, text) {
  const el = qs(selector);
  if (el) el.textContent = text;
}

export function clearAndAppend(container, items, renderFn) {
  if (!container) return;
  container.textContent = "";
  items.forEach((item) => container.appendChild(renderFn(item)));
}

export function announce(message) {
  setText("#live-status", message);
}
