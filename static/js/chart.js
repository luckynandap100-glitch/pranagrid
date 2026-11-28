export function drawSmogCurve(canvas, points) {
  if (!canvas || !points.length) return;
  const ctx = canvas.getContext("2d");
  const w = (canvas.width = canvas.clientWidth || 640);
  const h = (canvas.height = 220);
  const pad = 32;
  const maxVal = Math.max(...points.map((p) => p.pm25), 50);

  ctx.clearRect(0, 0, w, h);
  ctx.strokeStyle = getComputedStyle(document.documentElement).getPropertyValue("--accent").trim() || "#e09ca8";
  ctx.lineWidth = 3;
  ctx.beginPath();

  points.forEach((pt, i) => {
    const x = pad + (i / (points.length - 1)) * (w - pad * 2);
    const y = h - pad - (pt.pm25 / maxVal) * (h - pad * 2);
    if (i === 0) ctx.moveTo(x, y);
    else ctx.lineTo(x, y);
  });
  ctx.stroke();
}
