import os, hashlib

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

src = open("index.html", encoding="utf-8").read()
if "BD LAYER" in src or not (os.path.isfile(".bparts/bd.css") and os.path.isfile(".bparts/bd.js")):
    print("skip: already patched or fragments missing")
else:
    CSS = open(".bparts/bd.css", encoding="utf-8").read()
    JS = open(".bparts/bd.js", encoding="utf-8").read()
    PANEL = '''<div class="x-combo" id="x-combo">UP-17 COMBO x2</div>
          <div class="x-wanted" id="x-wanted"></div>
      <div class="x-phone" id="x-phone" hidden>
        <div class="x-phone__tabs">
          <button class="x-phone__tab x-on" data-t="jobs" type="button">Jobs</button>
          <button class="x-phone__tab" data-t="bank" type="button">Bank</button>
          <button class="x-phone__x" id="x-phoneclose" type="button" aria-label="Close">×</button>
        </div>
        <div id="x-phonebody"></div>
      </div>'''
    HUD = r'''} else $("x-gear").textContent = MODE === "bike" ? "BIKE G" + (P.gear || "N") : "CAR G" + (P.gear || "N");
    $("x-cash").textContent = "\u20b9" + Math.round(BDS.cash).toLocaleString("en-IN");
    const w = $("x-wanted"); w.textContent = "\u2605".repeat(BDS.wanted); w.classList.toggle("x-on", BDS.wanted > 0);
    if (BDS.job) { $("x-jobk").textContent = (BDS.job.type === "heist" ? "HEIST \u00b7 " : "DELIVERY \u00b7 ") + BDS.job.stage.toUpperCase(); $("x-jobt").textContent = BDS.jobTitle; }
  }'''
    MINI = '''for (const c of BDS.cops) { const [bx, by] = toM(c.x, c.z); if (bx < -12 || bx > 312 || by < -12 || by > 312) continue; g.fillStyle = "#4fa0ff"; g.beginPath(); g.arc(bx, by, 5, 0, TAU); g.fill(); }
    BD_PROPS.forEach((p) => { if (!p.own) return; const [ox2, oy2] = toM(p.x, p.z); if (ox2 < -12 || ox2 > 312 || oy2 < -12 || oy2 > 312) return; g.fillStyle = "#6fd38a"; g.beginPath(); g.arc(ox2, oy2, 4, 0, TAU); g.fill(); });
    if (TARGET) { const [rx, ry] = toM(TARGET.x, TARGET.z); g.strokeStyle = "#ff5aa8"; g.lineWidth = 3; g.setLineDash([7, 5]); g.beginPath(); g.moveTo(150, 150); g.lineTo(clamp(rx, 10, 290), clamp(ry, 10, 290)); g.stroke(); g.setLineDash([]); }
    if (TARGET) { let [x, y] = toM(TARGET.x, TARGET.z); const dx = x - 150'''
    SG = 'if (G.toastT > 0) { G.toastT -= dt; if (G.toastT <= 0) $("x-toast").classList.remove("x-on"); }'
    src = rep(src, 'font-weight: 600; }\n      }\n    </style>', 'font-weight: 600; }\n      }\n' + CSS + '    </style>', 'css')
    src = rep(src, '<button class="x-btn" id="x-restart" type="button">Restart</button>', '<button class="x-btn" id="x-restart" type="button">Restart</button>\n        <button class="x-btn" id="x-phonebtn" type="button">Phone · P</button>', 'phonebtn')
    src = rep(src, '<div class="x-combo" id="x-combo">UP-17 COMBO x2</div>', PANEL, 'panel')
    src = rep(src, '<div class="x-score">Score<b id="x-score">0</b></div>', '<div class="x-score">Score<b id="x-score">0</b></div>\n        <div class="x-score">Cash<b id="x-cash">₹0</b></div>', 'cashhtml')
    src = rep(src, 'WASD / arrows move · F get on / off bike or car · Shift run / boost · Space brake · H horn · R respawn · N map zoom · M mute', 'WASD / arrows move · F get on / off · P phone · B buy at property · X punch · Shift run / boost · Space brake · H horn · R respawn · N map zoom · M mute', 'help')
    src = rep(src, '<div class="x-key x-sm" data-key="enter" style="background:rgba(255,170,40,0.55)">F</div>', '<div class="x-key x-sm" data-key="enter" style="background:rgba(255,170,40,0.55)">F</div>\n            <div class="x-key x-sm" data-key="hit" style="background:rgba(255,90,60,0.45)">HIT</div>', 'hitkey')
    src = rep(src, '\n  // @@END', '\n\n' + JS + '\n\n  // @@END', 'jsblock')
    src = rep(src, SG + '\n  }', SG + '\n    bdStep(dt);\n  }', 'stepgame', last=True)
    src = rep(src, HUDOLD, HUD, 'stephud')
    src = rep(src, DMOLD, MINI, 'drawmini', last=True)
    src = rep(src, 'toast("Baraut City \U0001f3d9\ufe0f", "Walk to the bike or car and press F");\n  }', 'toast("Baraut City \U0001f3d9\ufe0f", "Walk to the bike or car and press F");\n    bdInit();\n  }', 'startgame')
    open("index.html", "w", encoding="utf-8").write(src)
    open(".bparts/APPLIED", "w").write("ok\n")
    print("patched index.html sha256", hashlib.sha256(open("index.html", "rb").read()).hexdigest())
