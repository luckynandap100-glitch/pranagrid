import { fetchExposure } from "./api.js";
import { clearAndAppend, qs, setText } from "./dom.js";

export async function refreshExposure(city, microZone, lang) {
  const commuteKm = Number(qs("#commute-km")?.value || 10);
  const roomSqft = Number(qs("#room-sqft")?.value || 180);
  const data = await fetchExposure({
    city,
    micro_zone: microZone,
    commute_km: commuteKm,
    room_sqft: roomSqft,
  });

  const c = data.cadr;
  setText(
    "#cadr-output",
    `${c.recommended_cadr_m3h} m³/h (${c.diy_box_fan_units} DIY unit)`
  );

  clearAndAppend(qs("#commute-tbody"), data.commute_modes, (row) => {
    const tr = document.createElement("tr");
    const name = lang === "hi" ? row.label_hi : row.label_en;
    [name, `${row.duration_min} min`, `${row.inhaled_pm25_ug} µg`].forEach((val) => {
      const td = document.createElement("td");
      td.textContent = val;
      tr.appendChild(td);
    });
    return tr;
  });
}
