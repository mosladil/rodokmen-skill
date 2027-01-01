import { bezpecnaAdresa } from './texty.js';

/** Jednoduchý převod markdownu zajímavostí, vyprávění a novinek (odstavce, odkazy, tučné, kurzíva, odrážky) na HTML. */
export function mdHtml(t) {
  const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  const inl = (s) => esc(s)
    .replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (_, popis, url) => (bezpecnaAdresa(url) ? `<a href="${url.replace(/"/g, '&quot;')}">${popis}</a>` : popis))
    .replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
    .replace(/(^|[\s(„])\*([^*\s][^*]*)\*/g, '$1<em>$2</em>');
  return t.trim().split(/\n\s*\n/).map((b) => {
    const lines = b.split('\n');
    if (lines.every((l) => /^\s*[-*]\s+/.test(l))) return `<ul>${lines.map((l) => `<li>${inl(l.replace(/^\s*[-*]\s+/, ''))}</li>`).join('')}</ul>`;
    return `<p>${inl(lines.join(' '))}</p>`;
  }).join('');
}
