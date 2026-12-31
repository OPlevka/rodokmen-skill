// Jak jistý je člověk ve stromu a jeho napojení. Bez závislosti na stránce, ať jde testovat (tests/strom/test_stav.py).

export const STAVY = {
  doc: { trida: 'doc', znak: '✓', popis: 'matrika' },
  prob: { trida: 'prob', znak: '?', popis: 'pravděpodobné' },
  mh: { trida: 'prob', znak: '?', popis: 'neověřeno' },
  fam: { trida: 'fam', znak: '⌂', popis: 'od rodiny' },
  unk: { trida: 'unk', znak: '', popis: 'neznámé' },
};
export const stav = (n) => STAVY[n.st] ?? STAVY.unk;
const jisty = (n) => stav(n).trida === 'doc' || stav(n).trida === 'fam';

/** Id doložených předků, ke kterým z výchozí osoby nevede žádná cesta jen přes doložené (nebo rodině známé) předky. */
export function nejisteVetve({ root, nodes }) {
  const podleId = new Map(nodes.map((n) => [n.id, n]));
  const jiste = new Set();
  const fronta = [root];
  while (fronta.length) {
    const n = podleId.get(fronta.pop());
    if (!n || jiste.has(n.id) || (n.id !== root && !jisty(n))) continue;
    jiste.add(n.id);
    fronta.push(...(n.p ?? []));
  }
  return new Set(nodes.filter((n) => n.k && stav(n).trida === 'doc' && !jiste.has(n.id)).map((n) => n.id));
}

/** Třída spojnice rodič–dítě: u předků říká, jak jistý je rodič; u příbuzného, jak jistý je on sám. */
export const spojnice = (rodic, dite) => `s-${stav(dite.k ? rodic : dite).trida}`;
