async function requestJson(url, options = {}) {
  const res = await fetch(url, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  if (!res.ok) {
    throw new Error(`HTTP ${res.status}`);
  }
  return res.json();
}

export function fetchAirQuality(city, microZone) {
  const q = new URLSearchParams({ city, micro_zone: microZone });
  return requestJson(`/api/air-quality?${q.toString()}`);
}

export function fetchActionPlan(payload) {
  return requestJson("/api/action-plan", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

export function fetchExposure(payload) {
  return requestJson("/api/exposure", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

export function fetchImpact(swaps) {
  return requestJson("/api/impact", {
    method: "POST",
    body: JSON.stringify({ swaps }),
  });
}
