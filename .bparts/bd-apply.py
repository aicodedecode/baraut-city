import hashlib

HUDOLD = '} else $("x-gear").textContent = MODE === "bike" ? "BIKE G" + (P.gear || "N") : "CAR G" + (P.gear || "N");\n  }'
DMOLD = 'if (TARGET) { let [x, y] = toM(TARGET.x, TARGET.z); const dx = x - 150'

def rep(src, old, new, name, last=False):
    if last:
        i = src.rfind(old)
        assert i >= 0, "anchor missing: " + name
        return src[:i] + new + src[i + len(old):]
    n = src.count(old)
    assert n == 1, "anchor count %d for %s" % (n, name)
    return src.replace(old, new)
