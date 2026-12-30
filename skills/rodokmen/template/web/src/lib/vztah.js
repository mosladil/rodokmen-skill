// „předek v 9. generaci (praprapraprapraprapradědeček)“ → krátce bez závorky; do praprarodičů zůstává celé slovo.
/** { kratce, cele }: cele je jen u slova se třemi a víc „pra“, které se čte špatně. */
export function zkratVztah(rel) {
  const m = String(rel ?? '').match(/^(.*?)\s*\(((?:pra){3,}\p{L}+)\)(.*)$/u);
  return m ? { kratce: `${m[1]}${m[3]}`.trim(), cele: m[2] } : { kratce: rel ?? '', cele: '' };
}
