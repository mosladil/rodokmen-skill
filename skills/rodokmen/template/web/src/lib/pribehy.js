// Další příběhy (web.json → dalsi_pribehy: [{soubor, slug, menu, tlacitko, rod}], text generated/pribehy/<slug>.md).
// Každý má vlastní stránku /pribehy/<slug>/. Hlavní příběh (data/pribeh.md) má stránku /pribehy/<rod>/ (lib/stories.js);
// příběh s „rod“ se ukáže v kartě svého rodu na rozcestníku /pribehy/, ostatní pod kartami jako další příběhy.
import { config } from './data.js';

const dalsi = import.meta.glob('../generated/pribehy/*.md', { eager: true });

export const pribehy = (config.dalsi_pribehy ?? [])
  .filter((d) => dalsi[`../generated/pribehy/${d.slug}.md`])
  .map((d) => ({ ...d, hlavni: false, mod: dalsi[`../generated/pribehy/${d.slug}.md`] }))
  .map((p) => ({ ...p, title: p.mod.frontmatter.title, lead: p.mod.frontmatter.lead, url: `/pribehy/${p.slug}/` }));
