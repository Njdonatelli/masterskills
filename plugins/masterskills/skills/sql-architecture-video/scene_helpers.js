// Paste these helpers at the top of scenes.js, above `export default`.
// On-screen text is data, code and labels, never the narration's own
// sentences: the captions already carry those.

// With the 16:9 caption band, u is about 7.7 px. TXT and CODE keep every
// glyph at or above explainroo's 24 px readability floor.
const TXT = 3.2;
const CODE = 3.15;

function F(s) {
  const { left, top, w, h } = s.safe;
  return { L: left, T: top, W: w, H: h, R: left + w, B: top + h, X: left + w / 2, u: Math.min(w, h) / 100 };
}

// The scene's name, top left. `out` clears it for a full-frame recording.
function heading(s, str, out) {
  const f = F(s);
  s.text(str, { x: f.L, y: f.T, align: 'left', valign: 'top', size: f.u * 5.2, font: 'display', bold: true, at: 0, out, sfx: false, camera: false });
}

function note(s, str, o) {
  const f = F(s);
  return s.text(str, { size: f.u * TXT, font: 'mono', color: 'muted', sfx: false, ...o });
}

function code(s, src, o) {
  const f = F(s);
  return s.code(src, { lang: 'sql', size: f.u * CODE, reveal: 'lines', ...o });
}

// Query-output style table: name, a proportional bar, count. Reads as data
// from the database, not as a decorative chart.
function tally(s, title, rows, { x, y, w, at, out, step = 0.14 }) {
  const f = F(s);
  const size = f.u * TXT;
  const lh = size * 1.6;
  const cw = size * 0.6;
  const t0 = s.time(at);
  const labelW = cw * Math.max(...rows.map((r) => r[0].length)) + cw * 2;
  const countW = cw * 6;
  const barMax = w - labelW - countW;
  const max = Math.max(...rows.map((r) => r[1]));
  const y0 = y + size * 2;
  s.text(title, { x, y, align: 'left', valign: 'top', size, font: 'mono', color: 'accent', bold: true, at: t0, out, sfx: false });
  rows.forEach(([k, v], i) => {
    const yy = y0 + i * lh;
    const at2 = t0 + 0.3 + i * step;
    s.text(k, { x, y: yy, align: 'left', valign: 'top', size, font: 'mono', at: at2, out, sfx: false });
    s.text(v.toLocaleString('en-US'), { x: x + w, y: yy, align: 'right', valign: 'top', size, font: 'mono', color: 'muted', at: at2, out, sfx: false });
  });
  const colors = rows.map((r) => s.color(r[2] || 'accent'));
  const bh = size * 0.5;
  s.draw({ x: x + labelW, y: y0, at: t0 + 0.3, out, box: { x: barMax / 2, y: (rows.length * lh) / 2, w: barMax, h: rows.length * lh } }, (ctx, life) => {
    rows.forEach(([, v], i) => {
      const p = s.ease.out(s.clamp((life.local - i * step) / 0.6, 0, 1));
      const len = Math.max(3, (barMax * v) / max) * p;
      ctx.fillStyle = colors[i];
      ctx.globalAlpha = 0.85;
      ctx.beginPath();
      ctx.roundRect(0, i * lh + (size - bh) / 2 + size * 0.1, len, bh, bh / 2);
      ctx.fill();
    });
    ctx.globalAlpha = 1;
  });
  return { bottom: y0 + rows.length * lh };
}
