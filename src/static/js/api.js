/**
 * Typed HTTP client wrapper for PranaGrid FastAPI endpoints.
 */
async function requestJson(url, options = {}) {
  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort(), 15000);
  try {
    const response = await fetch(url, {
      ...options,
      signal: controller.signal,
      headers: {
        "Content-Type": "application/json",
        ...(options.headers || {}),
      },
    });
    if (!response.ok) {
      const errBody = await response.json().catch(() => ({}));
      throw new Error(errBody.detail || `Request failed with status ${response.status}`);
    }
    return await response.json();
  } finally {
    clearTimeout(timeoutId);
  }
}

export const apiClient = {
  getMetadata: () => requestJson("/api/metadata"),
  getSmogCurve: (city, zone) =>
    requestJson(`/api/smog-curve?city=${encodeURIComponent(city)}&zone=${encodeURIComponent(zone)}`),
  generateActionPlan: (payload) =>
    requestJson("/api/action-plan", { method: "POST", body: JSON.stringify(payload) }),
  simulateImpact: (payload) =>
    requestJson("/api/impact-simulate", { method: "POST", body: JSON.stringify(payload) }),
  compareCommute: (payload) =>
    requestJson("/api/commute-compare", { method: "POST", body: JSON.stringify(payload) }),
  calculateCadr: (payload) =>
    requestJson("/api/cadr-calculate", { method: "POST", body: JSON.stringify(payload) }),
};
