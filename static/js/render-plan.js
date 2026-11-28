import { clearAndAppend, qs, setText } from "./dom.js";

function makeListItem(title, body) {
  const li = document.createElement("li");
  const strong = document.createElement("strong");
  strong.textContent = `${title}: `;
  li.appendChild(strong);
  li.appendChild(document.createTextNode(body));
  return li;
}

export function renderActionPlan(plan) {
  setText("#plan-summary", plan.risk_summary || "");
  clearAndAppend(qs("#plan-routines"), plan.routines || [], (r) => makeListItem(r.slot, r.action));
  clearAndAppend(qs("#plan-iaq"), plan.iaq_hacks || [], (h) => makeListItem(h.tier, h.tip));
  clearAndAppend(qs("#plan-swaps"), plan.lifestyle_swaps || [], (s) => makeListItem(s.swap, s.benefit));
}
