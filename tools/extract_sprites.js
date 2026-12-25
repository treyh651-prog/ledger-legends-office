// Pulls the pixel maps out of the cast-sheet artboard (Main.dc.html) into sprites.json.
// Usage: node tools/extract_sprites.js <path to Main.dc.html> <out sprites.json>
const fs = require('fs');
const [src, out] = process.argv.slice(2);
const html = fs.readFileSync(src, 'utf8');
const m = html.match(/<script type="text\/x-dc" data-dc-script[^>]*>([\s\S]*?)<\/script>/);
if (!m) throw new Error('logic script not found');
class DCLogic { constructor() { this.props = {}; } }
const Component = new Function('DCLogic', m[1] + '\nreturn Component;')(DCLogic);
Component.prototype.build = (rows, pal, size) => ({ rows, pal, size: size || 16 });
const v = new Component().renderVals();
const base = { k: '#16121f', w: '#ffffff' };
const norm = (id, name, role, raw, extra) => {
  const n = raw.size;
  const rows = [];
  for (let r = 0; r < n; r++) rows.push(((raw.rows[r] || '') + '.'.repeat(n)).slice(0, n));
  return Object.assign({ id, name, role, size: n, palette: Object.assign({}, base, raw.pal), rows }, extra);
};
const slug = s => s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const sprites = [
  norm('the-fallen', 'The Fallen', 'boss', v.boss1.px, { note: 'Accountant boss (the owner)' }),
  norm('the-leviathan', 'The Leviathan', 'boss', v.boss2.px, { note: 'Accountant boss' }),
  ...v.cast.map(c => norm(slug(c.name), c.name, 'temp', c.px, { tag: c.tag, crashOut: c.crash }))
];
fs.writeFileSync(out, JSON.stringify({
  spec: { transparent: '.', outline: '#16121f', note: 'Each row string is one pixel row; each letter maps to palette. 16x16 temps, 20x20 bosses.' },
  sprites
}, null, 2));
console.log(`wrote ${sprites.length} sprites`);
