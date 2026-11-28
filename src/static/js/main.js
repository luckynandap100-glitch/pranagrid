/**
 * Main UI orchestrator for PranaGrid.
 */
import { apiClient } from "./api.js";
import { renderSmogCurve } from "./chart.js";
import { applyTranslations, TRANSLATIONS } from "./i18n.js";
import {
  refreshCommuteAndCadr,
  refreshImpactMetrics,
  renderSwapCheckboxes,
} from "./simulator.js";

const state = {
  lang: "en",
  swaps: [],
  selectedSwaps: new Set(["transit_shift", "diy_merv13"]),
  lastCurve: null,
};

function announce(message) {
  const region = document.getElementById("liveStatus");
  if (region) region.textContent = message;
}

function renderPlan(planData) {
  const summaryEl = document.getElementById("riskSummary");
  const routinesEl = document.getElementById("routinesList");
  const hacksEl = document.getElementById("iaqHacksList");
  const swapsEl = document.getElementById("sustainableSwapsList");
  const engineBadge = document.getElementById("engineBadge");

  summaryEl.textContent = planData.risk_summary;
  engineBadge.textContent = planData.engine;

  routinesEl.innerHTML = "";
  planData.daily_routines.forEach((item) => {
    const card = document.createElement("article");
    card.className = "plan-item";
    card.innerHTML = `
      <span class="badge">${item.time_slot}</span>
      <h4>${item.action}</h4>
      <p>${item.benefit}</p>
    `;
    routinesEl.appendChild(card);
  });

  hacksEl.innerHTML = "";
  planData.iaq_hacks.forEach((hack) => {
    const card = document.createElement("article");
    card.className = "plan-item";
    card.innerHTML = `
      <span class="badge">${hack.tier}</span>
      <h4>${hack.title}</h4>
      <p>${hack.steps}</p>
    `;
    hacksEl.appendChild(card);
  });

  swapsEl.innerHTML = "";
  planData.sustainable_swaps.forEach((item) => {
    const card = document.createElement("article");
    card.className = "plan-item";
    card.innerHTML = `
      <h4>${item.swap}</h4>
      <p>${item.direct_impact}</p>
    `;
    swapsEl.appendChild(card);
  });
}

function updateCurveDisplay(curve) {
  state.lastCurve = curve;
  document.getElementById("kpiAqi").textContent = `${curve.baseline_aqi} (${curve.category})`;
  document.getElementById("kpiPm25").textContent = `${curve.baseline_pm25} µg/m³`;
  document.getElementById("kpiSafeWindow").textContent = curve.safer_window;
  renderSmogCurve(document.getElementById("smogCanvas"), curve);
}

async function handleGeneratePlan(event) {
  if (event) event.preventDefault();
  const btn = document.getElementById("generateBtn");
  const dict = TRANSLATIONS[state.lang];
  btn.disabled = true;
  btn.textContent = dict.generatingBtn;

  const payload = {
    city: document.getElementById("cityInput").value.trim() || "Kolkata",
    zone: document.getElementById("zoneSelect").value,
    household_profile: document.getElementById("householdSelect").value,
    commute_mode: document.getElementById("commuteSelect").value,
    home_setup: document.getElementById("homeSelect").value,
    language: state.lang,
  };

  try {
    const data = await apiClient.generateActionPlan(payload);
    updateCurveDisplay(data.profile);
    renderPlan(data.plan);
    document.getElementById("planOutput").hidden = false;
    await refreshAllTools();
    announce(`Action plan updated for ${data.profile.city}.`);
  } catch (err) {
    announce(`Error: ${err.message}`);
  } finally {
    btn.disabled = false;
    btn.textContent = dict.generateBtn;
  }
}

async function refreshAllTools() {
  const city = document.getElementById("cityInput").value.trim() || "Kolkata";
  const zone = document.getElementById("zoneSelect").value;
  await refreshImpactMetrics(city, zone, state.selectedSwaps, {
    co2: document.getElementById("simCo2"),
    pm25Pct: document.getElementById("simPm25Pct"),
    projected: document.getElementById("simProjectedPm25"),
  });
  await refreshCommuteAndCadr(
    city,
    zone,
    document.getElementById("distanceInput").value,
    document.getElementById("roomAreaInput").value,
    document.getElementById("commuteTableBody"),
    document.getElementById("cadrResult"),
  );
}

async function init() {
  applyTranslations(state.lang);

  document.getElementById("langToggle").addEventListener("click", () => {
    state.lang = state.lang === "en" ? "hi" : "en";
    applyTranslations(state.lang);
    renderSwapCheckboxes(
      document.getElementById("swapContainer"),
      state.swaps,
      state.lang,
      state.selectedSwaps,
      refreshAllTools,
    );
    handleGeneratePlan();
  });

  document.getElementById("themeToggle").addEventListener("click", () => {
    const next = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
    document.documentElement.setAttribute("data-theme", next);
    if (state.lastCurve) renderSmogCurve(document.getElementById("smogCanvas"), state.lastCurve);
  });

  document.getElementById("contrastToggle").addEventListener("click", () => {
    const isHigh = document.documentElement.getAttribute("data-contrast") === "high";
    if (isHigh) document.documentElement.removeAttribute("data-contrast");
    else document.documentElement.setAttribute("data-contrast", "high");
  });

  document.getElementById("plannerForm").addEventListener("submit", handleGeneratePlan);
  document.getElementById("recalcToolsBtn").addEventListener("click", refreshAllTools);

  const meta = await apiClient.getMetadata();
  state.swaps = meta.swaps;
  renderSwapCheckboxes(
    document.getElementById("swapContainer"),
    state.swaps,
    state.lang,
    state.selectedSwaps,
    refreshAllTools,
  );
  await handleGeneratePlan();
}

window.addEventListener("DOMContentLoaded", init);
