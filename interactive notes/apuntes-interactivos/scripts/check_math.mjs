// Checks that every formula in the notes compiles with KaTeX.
// Usage:  node check_math.mjs <notes_folder>/datos_combinados.json
// Needs katex:  npm install --prefix <dir> katex   and   NODE_PATH=<dir>/node_modules
import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import path from 'node:path';

const file = process.argv[2];
if (!file) { console.error('Usage: node check_math.mjs datos_combinados.json'); process.exit(2); }
let katex;
const tries = [process.cwd(), path.dirname(path.resolve(file)), ...(process.env.NODE_PATH || '').split(path.delimiter).filter(Boolean).map(p => path.dirname(p))];
for (const base of tries) {
  try { katex = createRequire(path.join(base, 'x.js'))('katex'); break; } catch (e) {}
}
if (!katex) { console.error('katex not found. Install it with: npm install --prefix /tmp/kx katex  and run with NODE_PATH=/tmp/kx/node_modules'); process.exit(2); }

const data = JSON.parse(readFileSync(file, 'utf8'));
const RE = /\$\$([\s\S]+?)\$\$|\\\[([\s\S]+?)\\\]|\\\(([\s\S]+?)\\\)|\$(?!\s)((?:\\\$|[^$\n])+?)\$/g;
const SKIP = new Set(['svg', 'html', 'js', 'codigo', 'pseudocodigo', 'traza', 'defs', 'params', 'paneles', 'curvas', 'parametricas', 'campo', 'nivel', 'puntos', 'areas', 'riemann', 'segmentos', 'tangentes', 'marcas', 'textos', 'cond', 'expr', 'valores', 'vista', 'x', 'y', 'f', 'g', 'x0', 'desde', 'hasta', 'cursor']);
let n = 0, bad = 0;
function walk(o, where) {
  if (typeof o === 'string') {
    const s = o.replace(/```[\s\S]*?```/g, '').replace(/`[^`]*`/g, '');
    for (const m of s.matchAll(RE)) {
      const tex = m[1] ?? m[2] ?? m[3] ?? m[4];
      const display = m[1] !== undefined || m[2] !== undefined;
      n++;
      try { katex.renderToString(tex, { displayMode: display, throwOnError: true, strict: 'ignore' }); }
      catch (e) { bad++; console.log(`ERROR ${where}: ${e.message.split('\n')[0]}\n   ${tex.slice(0, 160)}`); }
    }
  } else if (Array.isArray(o)) o.forEach((x, i) => walk(x, `${where}[${i}]`));
  else if (o && typeof o === 'object') for (const [k, v] of Object.entries(o)) { if (!SKIP.has(k)) walk(v, `${where}.${k}`); }
}
walk(data, 'datos');
console.log(`${n} formulas checked, ${bad} with errors`);
process.exit(bad ? 1 : 0);
