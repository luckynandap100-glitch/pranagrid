/**
 * Accessible 24-hour thermal inversion PM2.5 curve renderer on HTML5 Canvas.
 */
export function renderSmogCurve(canvas, curveData) {
  if (!canvas || !curveData || !Array.isArray(curveData.hourly)) {
    return;
  }
  const ctx = canvas.getContext("2d");
  const dpr = window.devicePixelRatio || 1;
  const width = canvas.clientWidth || 720;
  const height = 240;
  canvas.width = width * dpr;
  canvas.height = height * dpr;
  ctx.scale(dpr, dpr);

  const styles = getComputedStyle(document.documentElement);
  const accent = styles.getPropertyValue("--accent").trim() || "#5e2b6b";
  const textColor = styles.getPropertyValue("--text-muted").trim() || "#524560";
  const borderColor = styles.getPropertyValue("--border").trim() || "#d9cfe3";

  ctx.clearRect(0, 0, width, height);

  const pad = { top: 24, right: 20, bottom: 32, left: 46 };
  const plotW = width - pad.left - pad.right;
  const plotH = height - pad.top - pad.bottom;
  const points = curveData.hourly;
  const maxVal = Math.max(100, ...points.map((p) => p.pm25)) * 1.12;

  // Gridlines
  ctx.strokeStyle = borderColor;
  ctx.lineWidth = 1;
  for (let i = 0; i <= 4; i += 1) {
    const y = pad.top + (plotH / 4) * i;
    ctx.beginPath();
    ctx.moveTo(pad.left, y);
    ctx.lineTo(width - pad.right, y);
    ctx.stroke();
  }

  // Line path
  ctx.strokeStyle = accent;
  ctx.lineWidth = 3;
  ctx.beginPath();
  points.forEach((pt, idx) => {
    const x = pad.left + (idx / (points.length - 1)) * plotW;
    const y = pad.top + plotH - (pt.pm25 / maxVal) * plotH;
    if (idx === 0) ctx.moveTo(x, y);
    else ctx.lineTo(x, y);
  });
  ctx.stroke();

  // X-axis hour labels
  ctx.fillStyle = textColor;
  ctx.font = "11px system-ui, sans-serif";
  [0, 4, 8, 12, 16, 20, 23].forEach((hr) => {
    const x = pad.left + (hr / 23) * plotW;
    ctx.fillText(`${String(hr).padStart(2, "0")}:00`, x - 14, height - 10);
  });

  // Y-axis max & mid labels
  ctx.fillText(`${Math.round(maxVal)}`, 6, pad.top + 6);
  ctx.fillText(`${Math.round(maxVal / 2)}`, 6, pad.top + plotH / 2 + 4);
  ctx.fillText("0", 14, pad.top + plotH + 4);
}
