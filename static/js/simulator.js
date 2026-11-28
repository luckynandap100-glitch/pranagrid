import { fetchImpact } from "./api.js";
import { setText } from "./dom.js";

export function initSimulator() {
  const boxes = Array.from(document.querySelectorAll("input[name='swap']"));
  const update = async () => {
    const selected = boxes.filter((b) => b.checked).map((b) => b.value);
    const data = await fetchImpact(selected);
    setText("#sim-co2-week", `${data.weekly_co2_kg} kg/wk`);
    setText("#sim-co2-year", `${data.annual_co2_kg} kg/yr`);
    setText("#sim-pm25", `${data.pm25_reduction_pct}%`);
  };
  boxes.forEach((b) => b.addEventListener("change", update));
  update();
}
