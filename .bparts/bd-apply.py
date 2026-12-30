p = 'index.html'
s = open(p, encoding='utf-8').read()
ops = [
 ('const fine = Math.min(Math.round(BDS.cash), 150 * Math.max(1, BDS.wanted));',
  'const fine = Math.min(Math.round(BDS.cash), Math.min(5000, Math.round(300 + BDS.cash * 0.02)));'),
 ('const a = Math.random() * Math.PI * 2, d = rr(90, 150);',
  'const a = Math.random() * Math.PI * 2, d = rr(95, 150);'),
 ('let n = 0; BD_PROPS.forEach((p) => { if (p.own) n++; }); if (n) { BDS.cash += 120 * n; bdSave(); }',
  'let n = 0, inc = 0; BD_PROPS.forEach((p) => { if (p.own) { n++; inc += Math.round(p.price / 75); } }); if (n) { BDS.cash += inc; bdSave(); }'),
 ('Pays \u20b9120 every 90 seconds', 'Pays \u20b9" + Math.round(p.price / 75) + " every 90 seconds'),
]
for old, new in ops:
    n = s.count(old)
    assert n == 1, 'expected exactly 1 occurrence of %r, found %d' % (old[:60], n)
    s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
for old, new in ops:
    assert old not in s and s.count(new) == 1
print('BD tune 2 applied:', len(ops), 'replacements, chars', len(s))
