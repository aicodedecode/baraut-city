# -*- coding: utf-8 -*-
# Chunk 5: pause map (M/Esc, destination select) + cover (Q) — BayDay control-sheet parity
import io
p = 'index.html'
s = io.open(p, encoding='utf-8').read()
orig_len = len(s)
ops = []
def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, 'count %d for %r' % (c, old[:70])
    s = s.replace(old, new)
    ops.append(old[:50])

CSS = '''      .x-map { position: absolute; inset: 0; z-index: 70; display: flex; flex-direction: column; background: rgba(12,9,6,0.86); backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px); }
      .x-map__bar { display: flex; align-items: center; gap: 12px; padding: 12px 16px; color: #fff; }
      .x-map__bar b { font: var(--type-label); font-weight: 700; }
      .x-map__bar span { font: var(--type-caption); opacity: 0.72; flex: 1; }
      .x-map__btn, .x-map__x { font: 600 13px "Geist", sans-serif; color: #fff; background: rgba(255,255,255,0.08); border: 1px solid rgba(255,230,200,0.25); border-radius: 999px; padding: 8px 14px; cursor: pointer; }
      .x-map__x { width: 34px; height: 34px; padding: 0; border-radius: 50%; font-size: 16px; flex: none; }
      #x-mapcv { flex: 1; width: 100%; touch-action: none; cursor: crosshair; }
    </style>'''
rep('    </style>', CSS)

MAPHTML = '''        <div class="x-map" id="x-bdmap" hidden>
          <div class="x-map__bar"><b>Baraut City</b><span>tap a marker to set a destination · drag to pan · wheel to zoom</span><button class="x-map__btn" id="x-mapclear" type="button">Clear route</button><button class="x-map__x" id="x-mapclose" type="button" aria-label="Close">×</button></div>
          <canvas id="x-mapcv"></canvas>
        </div>
        <div class="x-toast" id="x-toast">'''
rep('<div class="x-toast" id="x-toast">', MAPHTML)

rep('<div class="x-rob" id="x-rob"></div>', '<div class="x-rob" id="x-rob"></div>       <div class="x-rob" id="x-dest" style="bottom: 84px"></div>')

rep('<div class="x-howto__row"><span>R</span><span>reload</span></div>',
    '<div class="x-howto__row"><span>R</span><span>reload</span></div>\n                <div class="x-howto__row"><span>Q</span><span>take cover (A / D along it; aim to pop out; Q again to leave)</span></div>')
rep('<div class="x-howto__row"><span>M</span><span>mute</span></div>',
    '<div class="x-howto__row"><span>M / Esc</span><span>pause map: set a destination</span></div>')
rep('P phone · B buy', 'P phone · M / Esc map · Q cover · B buy')

STATE = '''  var BDPMAP = { open: false, zoom: 1, px: 0, pz: 0, drag: null, dest: null };
  var BDCOV = null;
  addEventListener("keydown", (e) => { if (BDPMAP.open) { if (e.code === "KeyM" || e.code === "Escape") bdMapClose(); return; } const k = keymap[e.code]; if (k) { if (k === "horn" && !K.horn) hornPress(); K[k] = true; e.preventDefault(); } if (e.code === "KeyR" && G.running && MODE === "foot") bdReload(); if (e.code === "KeyM") { if (G.running) bdMapOpen(); } else if (e.code === "Escape") { if (G.running && $("x-howto").hidden && $("x-phone").hidden) bdMapOpen(); } else if (e.code === "KeyQ" && G.running && MODE === "foot") { if (BDCOV) BDCOV = null; else bdCoverEnter(); } initAudio(); });'''
rep('  addEventListener("keydown", (e) => { const k = keymap[e.code]; if (k) { if (k === "horn" && !K.horn) hornPress(); K[k] = true; e.preventDefault(); } if (e.code === "KeyR" && G.running && MODE === "foot") bdReload(); if (e.code === "KeyM") toggleMute(); initAudio(); });', STATE)

rep('if (e.code === "KeyQ" && MODE === "foot") { e.preventDefault(); bdWpnCycle(); }\n    ', '')

rep('      if (G.running) { if (MODE === "foot") { stepFoot(DT);',
    '      if (BDPMAP.open) { } else if (G.running) { if (MODE === "foot") { stepFoot(DT);')
rep('stepTraffic(DT); stepPeds(DT, time); stepGame(DT); acc -= DT; n++;',
    'if (!BDPMAP.open) { stepTraffic(DT); stepPeds(DT, time); stepGame(DT); } acc -= DT; n++;')
rep('animTick(dt); syncBike(); stepCamera(dt, time); bdCamPost(); bdDayStep(dt); stepMarkers(dt, time); if (G.running) stepHud(dt); stepAudio();',
    'animTick(dt); syncBike(); stepCamera(dt, time); bdCamPost(); if (!BDPMAP.open) bdDayStep(dt); stepMarkers(dt, time); if (G.running && !BDPMAP.open) stepHud(dt); stepAudio(); bdMapDraw();')

rep('    if (C.mdx === undefined) { C.mdx = Math.sin(C.h); C.mdz = Math.cos(C.h); }',
    '    if (C.mdx === undefined) { C.mdx = Math.sin(C.h); C.mdz = Math.cos(C.h); }\n    if (BDCOV) { bdCoverStep(dt); return; }')

rep('stateTo(VEH[MODE]);', 'BDCOV = null; stateTo(VEH[MODE]);')

rep('if (e.button !== 0 || !G.running) return; BDCAM.drag', 'if (e.button !== 0 || !G.running || BDPMAP.open) return; BDCAM.drag')
rep('if (!BDCAM.drag.moved && G.running && MODE === "foot")', 'if (!BDCAM.drag.moved && G.running && MODE === "foot" && !BDPMAP.open)')
rep('cv.addEventListener("wheel", (e) => { if (!G.running) return;', 'cv.addEventListener("wheel", (e) => { if (!G.running || BDPMAP.open) return;')
rep('cv.addEventListener("pointerdown", () => { if (G.running && document.pointerLockElement !== cv)',
    'cv.addEventListener("pointerdown", () => { if (G.running && !BDPMAP.open && document.pointerLockElement !== cv)')
rep('addEventListener("pointerdown", (e) => { if (e.button === 2 && G.running && MODE === "foot") BDCAM.aim = true; });',
    'addEventListener("pointerdown", (e) => { if (e.button === 2 && G.running && MODE === "foot" && !BDPMAP.open) BDCAM.aim = true; });')

rep('    const sx = d.x + (Math.random() - 0.5) * w.spread * 2, sy = d.y + (Math.random() - 0.5) * w.spread * 2, sz = d.z + (Math.random() - 0.5) * w.spread * 2;',
    '    const sp2 = BDCOV && !BDCAM.aim ? w.spread * 2.4 : w.spread;\n    const sx = d.x + (Math.random() - 0.5) * sp2 * 2, sy = d.y + (Math.random() - 0.5) * sp2 * 2, sz = d.z + (Math.random() - 0.5) * sp2 * 2;')

rep('    if (BDS.inited) bdMini(g, toM);',
    '''    if (BDS.inited) bdMini(g, toM);
    if (BDPMAP.dest) { const [ax2, ay2] = toM(P.x, P.z), [bx2, by2] = toM(BDPMAP.dest.x, BDPMAP.dest.z); g.lineCap = "round"; g.strokeStyle = "rgba(255,47,158,0.35)"; g.lineWidth = 9; g.beginPath(); g.moveTo(ax2, ay2); g.lineTo(bx2, by2); g.stroke(); g.strokeStyle = "#ff2f9e"; g.lineWidth = 3; g.stroke(); g.fillStyle = "#ff2f9e"; g.beginPath(); g.arc(bx2, by2, 6, 0, TAU); g.fill(); g.strokeStyle = "#fff"; g.lineWidth = 2; g.stroke(); }''')

BLOCK = r'''
  // ================= BD COVER (BayDay: Q take cover) =================
  function bdCoverFind() {
    let best = null, bd0 = 2.6;
    for (const b of COLL) {
      if (Math.max(b.hx, b.hz) < 0.9) continue;
      if (Math.abs(b.x - C.x) > 12 || Math.abs(b.z - C.z) > 12) continue;
      const dx = C.x - b.x, dz = C.z - b.z;
      const lx = dx * b.c - dz * b.s, lz = dx * b.s + dz * b.c;
      let px2, pz2, lnxx, lnzz, ext;
      if (Math.abs(lx) / (b.hx || 1e-6) > Math.abs(lz) / (b.hz || 1e-6)) { const sg = Math.sign(lx) || 1; px2 = b.hx * sg; pz2 = clamp(lz, -(b.hz - 0.7), b.hz - 0.7); lnxx = sg; lnzz = 0; ext = Math.max(0, b.hz - 0.7); }
      else { const sg = Math.sign(lz) || 1; pz2 = b.hz * sg; px2 = clamp(lx, -(b.hx - 0.7), b.hx - 0.7); lnxx = 0; lnzz = sg; ext = Math.max(0, b.hx - 0.7); }
      const fcx = b.x + px2 * b.c + pz2 * b.s, fcz = b.z - px2 * b.s + pz2 * b.c;
      const d = Math.hypot(fcx - C.x, fcz - C.z);
      if (d < bd0) { bd0 = d; const nx = lnxx * b.c + lnzz * b.s, nz = -lnxx * b.s + lnzz * b.c; best = { fcx, fcz, nx, nz, tx: -nz, tz: nx, ext }; }
    }
    return best;
  }
  function bdCoverEnter() {
    const f = bdCoverFind();
    if (!f) { toast("No cover", "Stand beside a wall or building and press Q"); return; }
    BDCOV = { ...f, along: 0, peek: 0 };
    C.v = 0; toast("In cover", "A / D slide along it · aim to pop out · Q to leave");
  }
  function bdCoverStep(dt) {
    const s = (K.right ? 1 : 0) - (K.left ? 1 : 0);
    BDCOV.along = clamp(BDCOV.along + s * 1.9 * dt, -BDCOV.ext, BDCOV.ext);
    BDCOV.peek += ((BDCAM.aim ? 1 : 0) - BDCOV.peek) * Math.min(1, dt * 9);
    const tCam = (camera.position.x - BDCOV.fcx) * BDCOV.tx + (camera.position.z - BDCOV.fcz) * BDCOV.tz;
    const side = Math.sign(tCam) || 1;
    const a2 = clamp(BDCOV.along + BDCOV.peek * side * Math.min(1.2, Math.max(0.3, BDCOV.ext)), -BDCOV.ext - 0.4, BDCOV.ext + 0.4);
    C.x = BDCOV.fcx + BDCOV.tx * a2 + BDCOV.nx * (0.55 - BDCOV.peek * 0.3);
    C.z = BDCOV.fcz + BDCOV.tz * a2 + BDCOV.nz * (0.55 - BDCOV.peek * 0.3);
    C.h = Math.atan2(-BDCOV.nx, -BDCOV.nz); C.v = 0;
    const ps = collide(C.x, C.z, 0.35); if (ps.hit) { C.x += ps.x; C.z += ps.z; }
    C.x = clamp(C.x, BND[0], BND[1]); C.z = clamp(C.z, BND[2], BND[3]);
    if (C.y > 0 || C.vy) { C.vy -= 15 * dt; C.y += C.vy * dt; if (C.y <= 0) { C.y = 0; C.vy = 0; } }
    if (PLAYER) playAnim(PLAYER, "Idle");
  }

  // ================= BD PAUSE MAP (BayDay: M / Esc, select a destination) =================
  function bdMapPois() {
    const out = [];
    LMS.forEach((l) => out.push({ name: l.name.replace(/ \(.*\)/, ""), x: l.x, z: l.z, col: "#8b6cd9" }));
    BD_PROPS.forEach((p) => out.push({ name: p.name + (p.own ? " · owned" : ""), x: p.x, z: p.z, col: p.own ? "#6fd38a" : "#ffb238" }));
    BD_ROB.forEach((t) => out.push({ name: t.name, x: t.x, z: t.z, col: t.kind === "atm" ? "#4fd0ff" : "#ff9d2e" }));
    if (TARGET) out.push({ name: (G.jobState === "pickup" ? "Pickup: " : "Drop-off: ") + TARGET.name, x: TARGET.x, z: TARGET.z, col: G.jobState === "pickup" ? "#4fd0ff" : "#ffb238" });
    return out;
  }
  function bdMapDraw() {
    const cv = $("x-mapcv"); if (!cv || !BDPMAP.open) return;
    const dpr = Math.min(2, window.devicePixelRatio || 1), w = cv.clientWidth || 300, h = cv.clientHeight || 300;
    if (cv.width !== Math.round(w * dpr) || cv.height !== Math.round(h * dpr)) { cv.width = Math.round(w * dpr); cv.height = Math.round(h * dpr); }
    const g = cv.getContext("2d"); g.setTransform(dpr, 0, 0, dpr, 0, 0);
    const s = Math.min(w, h) / 1500 * BDPMAP.zoom;
    g.fillStyle = "#d9d3dc"; g.fillRect(0, 0, w, h);
    g.save(); g.translate(w / 2 - BDPMAP.px * s, h / 2 - BDPMAP.pz * s); g.scale(s, s);
    g.drawImage(MM.c, -MM.ext, -MM.ext, MM.ext * 2, MM.ext * 2);
    g.fillStyle = "#c3b8cc"; g.strokeStyle = "rgba(90,80,100,0.5)"; g.lineWidth = 1 / s;
    for (const b of COLL) { if (b.hx < 0.9 || b.hz < 0.9) continue; g.save(); g.translate(b.x, b.z); g.transform(b.c, -b.s, b.s, b.c, 0, 0); g.fillRect(-b.hx, -b.hz, b.hx * 2, b.hz * 2); g.strokeRect(-b.hx, -b.hz, b.hx * 2, b.hz * 2); g.restore(); }
    if (BDPMAP.dest) { g.lineCap = "round"; g.strokeStyle = "rgba(255,47,158,0.35)"; g.lineWidth = 8; g.beginPath(); g.moveTo(P.x, P.z); g.lineTo(BDPMAP.dest.x, BDPMAP.dest.z); g.stroke(); g.strokeStyle = "#ff2f9e"; g.lineWidth = 3; g.stroke(); }
    for (const d2 of BDS.drops || []) { g.fillStyle = "#4caf50"; g.beginPath(); g.arc(d2.x, d2.z, 4, 0, TAU); g.fill(); }
    for (const c of BDS.cops) { g.fillStyle = "#ff3b4f"; g.beginPath(); g.arc(c.x, c.z, 5, 0, TAU); g.fill(); }
    g.restore();
    const toP = (x, z) => [w / 2 + (x - BDPMAP.px) * s, h / 2 + (z - BDPMAP.pz) * s];
    g.font = "600 12px Geist, sans-serif"; g.textAlign = "center";
    for (const p of bdMapPois()) { const [x, y] = toP(p.x, p.z); if (x < -60 || x > w + 60 || y < -60 || y > h + 60) continue; g.fillStyle = p.col; g.beginPath(); g.arc(x, y, 7, 0, TAU); g.fill(); g.strokeStyle = "#fff"; g.lineWidth = 2; g.stroke(); g.lineWidth = 3; g.strokeStyle = "rgba(255,255,255,0.85)"; g.strokeText(p.name, x, y - 12); g.fillStyle = "#3a3340"; g.fillText(p.name, x, y - 12); }
    const [axp, ayp] = toP(P.x, P.z); g.save(); g.translate(axp, ayp); g.rotate(Math.PI - P.h); g.fillStyle = "#ff4a3a"; g.beginPath(); g.moveTo(0, -12); g.lineTo(8, 9); g.lineTo(0, 4); g.lineTo(-8, 9); g.closePath(); g.fill(); g.strokeStyle = "#fff"; g.lineWidth = 2; g.stroke(); g.restore();
  }
  function bdMapOpen() { if (!G.running || BDPMAP.open) return; BDPMAP.open = true; BDPMAP.px = P.x; BDPMAP.pz = P.z; BDPMAP.zoom = 1; $("x-bdmap").hidden = false; try { document.exitPointerLock(); } catch (e2) {} }
  function bdMapClose() { if (!BDPMAP.open) return; BDPMAP.open = false; BDPMAP.drag = null; $("x-bdmap").hidden = true; }
  {
    const mc = $("x-mapcv");
    mc.addEventListener("pointerdown", (e) => { BDPMAP.drag = { x: e.clientX, y: e.clientY, id: e.pointerId, moved: false }; try { mc.setPointerCapture(e.pointerId); } catch (e2) {} });
    mc.addEventListener("pointermove", (e) => { if (!BDPMAP.drag || BDPMAP.drag.id !== e.pointerId) return; const dx = e.clientX - BDPMAP.drag.x, dy = e.clientY - BDPMAP.drag.y; BDPMAP.drag.x = e.clientX; BDPMAP.drag.y = e.clientY; if (Math.abs(dx) + Math.abs(dy) > 4) BDPMAP.drag.moved = true; const s = Math.min(mc.clientWidth, mc.clientHeight) / 1500 * BDPMAP.zoom; BDPMAP.px -= dx / s; BDPMAP.pz -= dy / s; });
    mc.addEventListener("pointerup", (e) => { if (!BDPMAP.drag || BDPMAP.drag.id !== e.pointerId) return; const wasDrag = BDPMAP.drag.moved; BDPMAP.drag = null; if (wasDrag) return;
      const r = mc.getBoundingClientRect(), s = Math.min(r.width, r.height) / 1500 * BDPMAP.zoom;
      const wx = BDPMAP.px + (e.clientX - r.left - r.width / 2) / s, wz = BDPMAP.pz + (e.clientY - r.top - r.height / 2) / s;
      let best = null, bd0 = 26 / s;
      for (const p of bdMapPois()) { const d = Math.hypot(p.x - wx, p.z - wz); if (d < bd0) { bd0 = d; best = p; } }
      BDPMAP.dest = best ? { name: best.name, x: best.x, z: best.z } : { name: "Waypoint", x: wx, z: wz };
      toast("Destination set", BDPMAP.dest.name + " · " + Math.round(Math.hypot(BDPMAP.dest.x - P.x, BDPMAP.dest.z - P.z)) + " m away");
    });
    mc.addEventListener("wheel", (e) => { e.preventDefault(); e.stopPropagation(); BDPMAP.zoom = clamp(BDPMAP.zoom * Math.exp(clamp(e.deltaY, -240, 240) * -0.0022), 0.6, 6); }, { passive: false });
    $("x-mapclose").addEventListener("click", bdMapClose);
    $("x-mapclear").addEventListener("click", () => { BDPMAP.dest = null; });
  }
'''
rep('  let hudT = 0;', BLOCK + '  let hudT = 0;\n  let bdDestTxt = "";')

rep('    if (TARGET) {\n      $("x-jobk").textContent',
    '''    const dp = $("x-dest"); if (dp) { const t = BDPMAP.dest ? "→ " + BDPMAP.dest.name + " · " + Math.round(Math.hypot(BDPMAP.dest.x - P.x, BDPMAP.dest.z - P.z)) + " m" : ""; if (t !== bdDestTxt) { bdDestTxt = t; dp.textContent = t; dp.classList.toggle("x-on", !!t); } }
    if (TARGET) {
      $("x-jobk").textContent''')

io.open(p, 'w', encoding='utf-8').write(s)
print('BD chunk5 patch applied:', len(ops), 'ops,', orig_len, '->', len(s), 'chars')
