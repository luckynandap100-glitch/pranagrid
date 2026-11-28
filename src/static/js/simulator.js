/**
 * Live Direct Impact Simulator and Commute/CADR widgets.
 */
import { apiClient } from "./api.js";

export function renderSwapCheckboxes(container, swaps, lang, selectedIds, onChange) {
  container.innerHTML = "";
  swaps.forEach((swap) => {
    const label = document.createElement("label");
    label.className = "swap-option";

    const checkbox = document.createElement("input");
    checkbox.type = "checkbox";
    checkbox.value = swap.id;
    checkbox.checked = selectedIds.has(swap.id);
    checkbox.addEventListener("change", () => {
      if (checkbox.checked) selectedIds.add(swap.id);
      else selectedIds.delete(swap.id);
      onChange();
    });

    const textWrap = document.createElement("div");
    const title = document.createElement("strong");
    title.textContent = lang === "hi" ? swap.label_hi : swap.label_en;
    const desc = document.createElement("div");
    desc.style.fontSize = "0.84rem";
    desc.style.color = "var(--text-muted)";
    desc.textContent = lang === "hi" ? swap.summary_hi : swap.summary_en;

    textWrap.append(title, desc);
    label.append(checkbox, textWrap);
    container.appendChild(label);
  });
}

export async function refreshImpactMetrics(city, zone, selectedIds, outputNodes) {
  const result = await apiClient.simulateImpact({
    city,
    zone,
    selected_swap_ids: Array.from(selectedIds),
  });
  outputNodes.co2.textContent = `${result.weekly_co2_saved_kg} kg`;
  outputNodes.pm25Pct.textContent = `${result.pm25_reduction_pct}%`;
  outputNodes.projected.textContent = `${result.projected_pm25} µg/m³`;
}

export async function refreshCommuteAndCadr(city, zone, distanceKm, areaSqft, tableBody, cadrNode) {
  const [commuteData, cadrData] = await Promise.all([
    apiClient.compareCommute({ city, zone, distance_km: Number(distanceKm) || 10 }),
    apiClient.calculateCadr({ room_area_sqft: Number(areaSqft) || 180, ceiling_height_ft: 10 }),
  ]);

  tableBody.innerHTML = "";
  commuteData.modes.forEach((mode) => {
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td>${mode.label}</td>
      <td>${mode.inhaled_pm25_ug} µg</td>
      <td>${mode.weekly_co2_kg} kg</td>
    `;
    tableBody.appendChild(tr);
  });

  cadrNode.textContent = `${cadrData.required_cadr_m3h} m³/h (${cadrData.diy_corsi_rosenthal_units} DIY unit)`;
}
