import { fetchActionPlan, fetchAirQuality } from "./api.js";
import { drawSmogCurve } from "./chart.js";
import { announce, qs, setText } from "./dom.js";
import { refreshExposure } from "./exposure.js";
import { applyLanguage, STRINGS } from "./i18n.js";
import { renderActionPlan } from "./render-plan.js";
import { initSimulator } from "./simulator.js";
import { initTheme } from "./theme.js";

let currentLang = "en";

async function loadAirQuality() {
  const city = qs("#city").value;
  const zone = qs("#micro-zone").value;
  const data = await fetchAirQuality(city, zone);
  const band = currentLang === "hi" ? data.band_hi : data.band_en;
  setText("#kpi-aqi", `${data.adjusted_aqi} (${band})`);
  setText("#kpi-pm25", `${data.baseline_pm25} µg/m³`);
  setText("#kpi-window", data.ventilation_window);
  drawSmogCurve(qs("#smog-canvas"), data.curve_24h);
  await refreshExposure(city, zone, currentLang);
}

async function handleGenerate(event) {
  event.preventDefault();
  announce(STRINGS[currentLang].statusLoading);
  const payload = {
    city: qs("#city").value,
    micro_zone: qs("#micro-zone").value,
    household: qs("#household").value,
    commute: qs("#commute").value,
    home_setup: qs("#home-setup").value,
    language: currentLang,
    custom_note: qs("#custom-note").value,
  };
  const plan = await fetchActionPlan(payload);
  renderActionPlan(plan);
  announce(STRINGS[currentLang].statusReady);
}

document.addEventListener("DOMContentLoaded", () => {
  initTheme("#theme-toggle");
  initSimulator();
  qs("#lang-toggle").addEventListener("click", async () => {
    currentLang = currentLang === "en" ? "hi" : "en";
    applyLanguage(currentLang);
    await loadAirQuality();
  });
  qs("#city").addEventListener("change", loadAirQuality);
  qs("#micro-zone").addEventListener("change", loadAirQuality);
  qs("#recalc-btn").addEventListener("click", loadAirQuality);
  qs("#plan-form").addEventListener("submit", handleGenerate);
  loadAirQuality();
});
