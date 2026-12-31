"""Test stavu ve stromu (template/web/src/lib/strom-stav.js): nejisté větve a stav spojnic. Potřebuje Node.
Spuštění z kořene repozitáře: python3 tests/strom/test_stav.py"""
import os, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LIB = os.path.join(ROOT, "skills", "rodokmen", "template", "web", "src", "lib", "strom-stav.js")
JS = r"""
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
const { nejisteVetve, spojnice, stav } = await import('data:text/javascript;base64,' + readFileSync(process.env.LIB).toString('base64'));
const os = (id, k, st, ...p) => ({ id, k, st, p });
const nodes = [os('ja', 1, 'fam', 'otec', 'matka'), os('otec', 2, 'doc', 'deda'), os('matka', 3, 'prob', 'deda', 'baba'),
  os('deda', 4, 'doc'), os('baba', 7, 'doc', 'praded'), os('praded', 14, 'doc'), { id: 'teta', st: 'doc', p: ['deda'] }];
// děda je dosažitelný i přes doloženého otce → jistý; babička a praděd jen přes pravděpodobnou matku → nejistí
assert.deepEqual([...nejisteVetve({ root: 'ja', nodes })], ['baba', 'praded']);
assert.equal(spojnice(nodes[2], nodes[0]), 's-prob');           // předek: rozhoduje rodič
assert.equal(spojnice(nodes[3], nodes[6]), 's-doc');            // příbuzný: rozhoduje on sám
assert.equal(stav({ st: 'mh' }).trida, 'prob'); assert.equal(stav({}).trida, 'unk');
console.log('stav: v pořádku');
"""
node = shutil.which("node")
if not node:
    sys.exit("Chybí Node – test nejde spustit.")
sys.exit(subprocess.run([node, "--input-type=module", "-e", JS], env={**os.environ, "LIB": LIB}).returncode)
