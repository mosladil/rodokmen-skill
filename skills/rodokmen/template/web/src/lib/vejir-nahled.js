/** Celý vějíř (tools/fan_chart.py) jako obrázek: se jmény, bez odkazů; výřez je podle krajních bodů výsečí. */
export function nahledVejire(svg) {
  const obrazek = svg.replace(/<g class="fan-links">.*?<\/g>/s, '');
  const tvary = obrazek.replace(/<defs>.*?<\/defs>/s, '').match(/<(?:path|circle)\b[^>]*\/>/g) ?? [];
  const xs = [], ys = [];
  for (const t of tvary) {
    const c = t.match(/cx="([\d.]+)" cy="([\d.]+)" r="([\d.]+)"/)?.slice(1).map(Number);
    if (c) { xs.push(c[0] - c[2], c[0] + c[2]); ys.push(c[1] - c[2], c[1] + c[2]); }
    for (const [, x, y] of (t.match(/ d="([^"]*)"/)?.[1] ?? '').matchAll(/(-?[\d.]+),(-?[\d.]+)(?=\s*(?:[LAZM]|$))/g)) { xs.push(+x); ys.push(+y); }
  }
  if (!xs.length) return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1 1"/>';
  const x = Math.min(...xs) - 20, y = Math.min(...ys) - 20;
  const box = [x, y, Math.max(...xs) + 20 - x, Math.max(...ys) + 20 - y].map(Math.round).join(' ');
  return obrazek.replace(/viewBox="[^"]*"/, `viewBox="${box}"`);
}
