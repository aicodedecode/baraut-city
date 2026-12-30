import sys
p = 'index.html'
s = open(p, encoding='utf-8').read()
ops = [
    ('let best = null, bdd = 2.0;', 'let best = null, bdd = 1.35;'),
    ('BDS.hitCool = 0.8; bdKnock(best, false);', 'BDS.hitCool = 0.42; bdKnock(best, false);'),
    ('if (BDS.wanted < 3) BDS.wanted++;', 'if (BDS.wanted < 6) BDS.wanted++;'),
    ('bdSetCops(Math.min(BDS.wanted, 3));', 'bdSetCops(Math.min(BDS.wanted, 4));'),
]
for old, new in ops:
    n = s.count(old)
    assert n == 1, 'expected exactly 1 occurrence of %r, found %d' % (old, n)
    s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
for old, new in ops:
    assert old not in s and s.count(new) == 1
print('BD tune applied:', len(ops), 'replacements, size', len(s))
