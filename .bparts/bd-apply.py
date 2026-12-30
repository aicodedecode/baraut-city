p = 'index.html'
s = open(p, encoding='utf-8').read()
BLOCK = '''  // ================= BD WEAPONS + DAY/NIGHT (BayDay numbers) =================
  const BD_GUNS = {
    knife: { name: "Knife", melee: 1 },
    glock: { name: "Glock", dmg: 28, head: 4, fo: [15, 60, 0.7], range: 120, rate: 0.3, clip: 17, spread: 0.018 },
    deagle: { name: "Desert Eagle", dmg: 55, head: 4, fo: [20, 80, 0.75], range: 150, rate: 0.8, clip: 7, spread: 0.01 },
    uzi: { name: "Micro SMG", dmg: 16, head: 3.5, fo: [10, 45, 0.65], range: 100, rate: 0.085, clip: 50, spread: 0.04, auto: 1 },
    ak47: { name: "AK-47", dmg: 55, head: 4, fo: [25, 110, 0.75], range: 250, rate: 0.12, clip: 30, spread: 0.022, auto: 1 }
  };
  const BD_BUY = { deagle: 2800, uzi: 2400, ak47: 4500 };
  const BD_AMMO = { glock: 800, deagle: 1500, uzi: 1200, ak47: 2000 };
  const BD_AMMO_N = { glock: 100, deagle: 50, uzi: 200, ak47: 200 };
  let bdWpnCd = 0, bdFireHeld = false, bdReloading = 0, bdWpnTxt = "";
  function bdWpnList() { return ["fist", "knife", "glock", "deagle", "uzi", "ak47"].filter((k) => k === "fist" || BDS.wpn.own[k] !== undefined); }
  function bdWpnName(k) { return k === "fist" ? "Fists" : BD_GUNS[k].name; }
  function bdWpnCycle() {
    const l = bdWpnList(); if (l.length < 2) return;
    BDS.wpn.cur = l[(l.indexOf(BDS.wpn.cur) + 1) % l.length] || "fist";
    toast("Weapon: " + bdWpnName(BDS.wpn.cur), "Q next weapon · Tab list");
  }
  function bdShotSfx() {
    if (!AU.ctx) return;
    const t = AU.ctx.currentTime, src = AU.ctx.createBufferSource(), g = AU.ctx.createGain(), f = AU.ctx.createBiquadFilter();
    src.buffer = noiseBuf(AU.ctx, 0.15); src.loop = true;
    f.type = "lowpass"; f.frequency.setValueAtTime(2600, t); f.frequency.exponentialRampToValueAtTime(280, t + 0.13);
    g.gain.setValueAtTime(0.4, t); g.gain.exponentialRampToValueAtTime(0.001, t + 0.14);
    src.connect(f); f.connect(g); g.connect(AU.master); src.start(t); src.stop(t + 0.16);
  }
  const BD_TR = [];
  function bdTracer(ax, ay, az, bx, by, bz) {
    let t = null;
    for (const o of BD_TR) if (o.life <= 0) { t = o; break; }
    if (!t) { if (BD_TR.length >= 10) return; const geo = new THREE.BufferGeometry(); geo.setAttribute("position", new THREE.BufferAttribute(new Float32Array(6), 3)); t = { line: new THREE.Line(geo, new THREE.LineBasicMaterial({ color: 0xffd27a, transparent: true, opacity: 0.9 })), life: 0 }; t.line.frustumCulled = false; scene.add(t.line); BD_TR.push(t); }
    const pos = t.line.geometry.attributes.position; pos.setXYZ(0, ax, ay, az); pos.setXYZ(1, bx, by, bz); pos.needsUpdate = true;
    t.life = 0.09; t.line.visible = true;
  }
  function bdFire() {
    if (MODE !== "foot" || !G.running || bdWpnCd > 0) return;
    const g = BDS.wpn.cur;
    if (g === "fist") { bdMelee(); return; }
    if (g === "knife") { if (BDS.hitCool <= 0) { BDS.hitCool = 0.55; bdMelee(); } return; }
    const w = BD_GUNS[g];
    if (bdReloading > 0) return;
    if ((BDS.wpn.clip[g] || 0) <= 0) {
      const res = BDS.wpn.own[g] || 0;
      if (res > 0) bdReloading = 1.0; else { toast("Out of ammo", "Buy rounds in the phone Gun tab"); bdWpnCd = 0.6; }
      return;
    }
    BDS.wpn.clip[g]--;
    bdWpnCd = w.rate; bdShotSfx();
    const ox = C.x, oy = 1.35 + (C.y || 0), oz = C.z;
    const rc = new THREE.Raycaster(); rc.setFromCamera({ x: 0, y: 0 }, camera);
    const d = rc.ray.direction;
    const sx = d.x + (Math.random() - 0.5) * w.spread * 2, sy = d.y + (Math.random() - 0.5) * w.spread * 2, sz = d.z + (Math.random() - 0.5) * w.spread * 2;
    const dl = Math.hypot(sx, sy, sz) || 1; const dx = sx / dl, dy = sy / dl, dz = sz / dl;
    let hit = w.range;
    for (let dd = 2; dd < w.range; dd += 2) { if (collide(ox + dx * dd, oz + dz * dd, 0.25).hit) { hit = dd; break; } }
    let bestT = 1e9, bestKind = null, bestObj = null;
    const test = (px, pz, py, kind, obj) => {
      const rx = px - ox, ry = py - oy, rz = pz - oz; const t = rx * dx + ry * dy + rz * dz;
      if (t < 1.2 || t > hit) return;
      const qx = rx - dx * t, qy = ry - dy * t, qz = rz - dz * t;
      if (Math.hypot(qx, qy, qz) < 1.0 && t < bestT) { bestT = t; bestKind = kind; bestObj = obj; }
    };
    for (const pd of PEDS) { if (pd.knock > 0) continue; test(pd.mesh.position.x, pd.mesh.position.z, 1.0, "ped", pd); }
    for (const c of BDS.cops) { if (c.down > 0) continue; test(c.x, c.z, 1.1, "cop", c); }
    bdTracer(ox + dx * 0.6, oy - 0.1, oz + dz * 0.6, ox + dx * hit, oy + dy * hit, oz + dz * hit);
    if (bestKind === "ped") bdKnock(bestObj, false);
    else if (bestKind === "cop") { const c = bestObj; c.down = 4; c.m.rotation.z = 1.45; BDS.wanted = Math.min(6, BDS.wanted + 1); BDS.evadeT = 0; sfx("thud", 10); }
  }
  function bdWpnTick(dt) {
    bdWpnCd -= dt;
    if (bdReloading > 0) { bdReloading -= dt; if (bdReloading <= 0) { const g = BDS.wpn.cur, w = BD_GUNS[g]; if (w && w.clip) { const res = BDS.wpn.own[g] || 0, take = Math.min(w.clip, res); BDS.wpn.clip[g] = take; BDS.wpn.own[g] = res - take; } } }
    const g = BDS.wpn.cur, w = BD_GUNS[g];
    if (bdFireHeld && w && w.auto) bdFire();
    for (const t of BD_TR) { if (t.life > 0) { t.life -= dt; t.line.material.opacity = Math.max(0, t.life / 0.09) * 0.9; if (t.life <= 0) t.line.visible = false; } }
    const pill = $("x-wpn"), ch = $("x-xhair");
    const armed = G.running && MODE === "foot" && g !== "fist";
    if (ch) ch.style.display = armed && w && !w.melee ? "block" : "none";
    if (pill) { const txt = !armed ? "" : w && w.melee ? w.name : w ? w.name + " " + (BDS.wpn.clip[g] || 0) + "/" + (BDS.wpn.own[g] || 0) : ""; if (txt !== bdWpnTxt) { bdWpnTxt = txt; pill.textContent = txt; pill.classList.toggle("x-on", !!txt); } }
  }
  function bdGunBuy(k) {
    const price = BD_BUY[k]; if (!price) return;
    if (BDS.wpn.own[k] !== undefined) { bdAmmoBuy(k); return; }
    if (BDS.cash < price) { toast("Not enough cash", BD_GUNS[k].name + " costs ₹" + price.toLocaleString("en-IN")); return; }
    BDS.cash -= price; BDS.wpn.own[k] = BD_AMMO_N[k]; BDS.wpn.clip[k] = BD_GUNS[k].clip; BDS.wpn.cur = k;
    toast("Bought: " + BD_GUNS[k].name, "Loaded. Q cycles weapons."); sfx("cash"); bdSave(); bdRenderPhone();
  }
  function bdAmmoBuy(k) {
    const price = BD_AMMO[k], n = BD_AMMO_N[k]; if (!price) return;
    if (BDS.cash < price) { toast("Not enough cash", "₹" + price.toLocaleString("en-IN") + " for " + n + " rounds"); return; }
    BDS.cash -= price; BDS.wpn.own[k] = (BDS.wpn.own[k] || 0) + n;
    toast("+" + n + " rounds", BD_GUNS[k].name + " · spare " + BDS.wpn.own[k]); sfx("cash"); bdSave(); bdRenderPhone();
  }
  function bdRenderWheel() {
    const b = $("x-wheelbody"); if (!b) return;
    let h = "";
    bdWpnList().forEach((k) => {
      const w = k === "fist" ? null : BD_GUNS[k];
      const am = !w ? "" : w.melee ? "melee" : (BDS.wpn.clip[k] || 0) + " / " + (BDS.wpn.own[k] || 0);
      h += "<button class='x-wheel__row" + (BDS.wpn.cur === k ? " x-on" : "") + "' data-wpn='" + k + "'><b>" + bdWpnName(k) + "</b><span>" + am + "</span></button>";
    });
    b.innerHTML = h;
  }
  function bdWpnInit() {
    const wl = $("x-wheel");
    const wc = $("x-wheelclose"); if (wc) wc.addEventListener("click", () => { if (wl) wl.hidden = true; });
    if (wl) wl.addEventListener("pointerdown", (e) => { if (e.target === wl) { wl.hidden = true; return; } const b = e.target.closest("[data-wpn]"); if (b) { BDS.wpn.cur = b.dataset.wpn; wl.hidden = true; toast("Weapon: " + bdWpnName(BDS.wpn.cur), ""); } });
    const cv = $("x-canvas");
    if (cv) {
      cv.addEventListener("pointerdown", () => { const w = BD_GUNS[BDS.wpn.cur]; if (G.running && MODE === "foot" && w && !w.melee) bdFireHeld = true; });
      addEventListener("pointerup", () => { bdFireHeld = false; });
      addEventListener("pointercancel", () => { bdFireHeld = false; });
    }
    addEventListener("keydown", (e) => {
      if (e.repeat || !G.running) return;
      if (e.code === "KeyQ" && MODE === "foot") { e.preventDefault(); bdWpnCycle(); }
      if (e.code === "Tab") { e.preventDefault(); if (wl) { bdRenderWheel(); wl.hidden = !wl.hidden; } }
    });
  }
  const BD_DAY = { t: 100, dayC: new THREE.Color("#e8c49a"), nightC: new THREE.Color("#0a0e18"), duskC: new THREE.Color(0xff5a2a), dir: new THREE.Vector3(-0.78, 0.26, 0.42).normalize() };
  function bdDayStep(dt) {
    if (!G.running) return;
    BD_DAY.t += dt;
    const ang = (BD_DAY.t % 480) / 480 * Math.PI * 2, sinE = Math.sin(ang), cosE = Math.cos(ang);
    const hl = Math.hypot(SUNDIR.x, SUNDIR.z) || 1;
    BD_DAY.dir.set(SUNDIR.x / hl * cosE, sinE, SUNDIR.z / hl * cosE).normalize();
    const dayF = clamp(sinE * 3 + 0.28, 0, 1), nd = 1 - dayF;
    sun.position.set(P.x + BD_DAY.dir.x * 200, BD_DAY.dir.y * 200, P.z + BD_DAY.dir.z * 200);
    sun.target.position.set(P.x, 0, P.z);
    sun.intensity = 0.06 + 2.54 * dayF;
    sun.color.setHex(0xffc27a).lerp(BD_DAY.duskC, clamp(1 - sinE * 4, 0, 1));
    hemi.intensity = 1.25 * (0.18 + 0.82 * dayF);
    sky.material.uniforms.nf.value = nd;
    scene.fog.color.lerpColors(BD_DAY.dayC, BD_DAY.nightC, nd);
    scene.background = scene.fog.color;
  }
'''
GUNROWS = '''    } else if (BDS.tab === "gun") {
      h += "<p class='x-phone__sub'>Starter kit: knife + Glock with 102 rounds. Guns stay yours; ammo bought here. Aim with the camera drag, fire with left click.</p>";
      [["glock", "17-round clip"], ["deagle", "7-round clip, heavy"], ["uzi", "50-round clip, full-auto"], ["ak47", "30-round clip, full-auto"]].forEach(([k, d]) => {
        const owned = BDS.wpn.own[k] !== undefined;
        h += "<div class='x-phone__item'><b>" + BD_GUNS[k].name + "</b><span>" + d + (owned ? " · " + (BDS.wpn.clip[k] || 0) + " in clip, " + (BDS.wpn.own[k] || 0) + " spare" : "") + "</span>" + (owned ? "<button class='x-phone__btn' data-ammo='" + k + "'>Ammo ₹" + BD_AMMO[k].toLocaleString("en-IN") + " / " + BD_AMMO_N[k] + "</button>" : "<button class='x-phone__btn' data-gun='" + k + "'>Buy ₹" + BD_BUY[k].toLocaleString("en-IN") + "</button>") + "</div>";
      });
    } else if (BDS.tab === "stats") {
      let pn = 0, inc = 0; BD_PROPS.forEach((pp) => { if (pp.own) { pn++; inc += Math.round(pp.price / 75); } });
      h += "<div class='x-phone__item'><b>Cash</b><span>₹" + Math.round(BDS.cash).toLocaleString("en-IN") + "</span></div>";
      h += "<div class='x-phone__item'><b>Property</b><span>" + pn + " owned · ₹" + inc.toLocaleString("en-IN") + " / 90 s</span></div>";
      h += "<div class='x-phone__item'><b>Heists</b><span>" + BDS.heists + " bank jobs done</span></div>";
      h += "<div class='x-phone__item'><b>Wanted</b><span>" + BDS.wanted + " of 6 stars</span></div>";
    } else {
      h += "<p class='x-phone__sub'>Property pays about 1.3% of its price every 90 seconds. Buy near the building with B.</p>";'''
WHEEL = '''<div class="x-howto" id="x-wheel" hidden>
          <div class="x-wheel__box">
            <div class="x-howto__top"><b>Weapons</b><button class="x-howto__x" id="x-wheelclose" type="button" aria-label="Close">×</button></div>
            <div id="x-wheelbody"></div>
          </div>
        </div>
        '''
CSS = '''.x-wpn { position: absolute; left: 50%; bottom: 172px; transform: translateX(-50%); font: 600 14px "Geist Mono", monospace; color: #ffe9c4; background: rgba(24,16,9,0.72); backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px); border: 1px solid rgba(255,230,200,0.22); border-radius: 999px; padding: 7px 14px; opacity: 0; transition: opacity 0.2s; pointer-events: none; white-space: nowrap; }
       .x-wpn.x-on { opacity: 1; }
       .x-xhair { position: fixed; left: 50%; top: 50%; width: 7px; height: 7px; margin: -4px 0 0 -4px; border-radius: 50%; background: #ffd27a; box-shadow: 0 0 0 2px rgba(20,10,4,0.55), 0 0 10px rgba(255,180,80,0.6); display: none; z-index: 6; pointer-events: none; }
       .x-wheel__box { width: min(92vw, 340px); max-height: 80vh; overflow: hidden; background: rgba(24,16,9,0.92); backdrop-filter: blur(18px); -webkit-backdrop-filter: blur(18px); border: 1px solid rgba(255,230,200,0.22); border-radius: 18px; box-shadow: 0 18px 60px rgba(0,0,0,0.5); color: #fff; padding: 12px; }
       #x-wheelbody { overflow-y: auto; max-height: 64vh; padding: 6px 2px 2px; }
       .x-wheel__row { display: flex; justify-content: space-between; align-items: center; width: 100%; padding: 10px 14px; margin: 0 0 6px; border-radius: 10px; border: 0; background: rgba(255,255,255,0.06); color: #fff; cursor: pointer; font: 600 14px "Geist", sans-serif; }
       .x-wheel__row.x-on { background: linear-gradient(90deg, #ffb238, #ff7a1a); color: #1b1208; }
       .x-wheel__row span { font: 500 12px "Geist Mono", monospace; color: rgba(255,255,255,0.6); }
       .x-wheel__row.x-on span { color: rgba(27,18,8,0.7); }'''
SKY_OLD = 'if (h < 0.0) c = mix(hor, vec3(0.85,0.70,0.52), smoothstep(0.0,-0.2,h)); float s = max(dot(d, normalize(sun)), 0.0); c += vec3(1.0,0.55,0.2) * pow(s, 8.0) * 0.45 + vec3(1.0,0.85,0.6) * pow(s, 400.0) * 3.0; gl_FragColor = vec4(c,1.0); }",'
SKY_NEW = 'if (h < 0.0) c = mix(hor, vec3(0.85,0.70,0.52), smoothstep(0.0,-0.2,h)); vec3 nt = vec3(0.02,0.03,0.09); vec3 nh2 = vec3(0.07,0.08,0.16); c = mix(c, mix(nh2, nt, smoothstep(-0.05,0.45,h)), nf); float st = step(0.9985, fract(sin(dot(floor(d*320.0), vec3(12.9898,78.233,37.719))) * 43758.5453)); c += vec3(0.9) * st * nf * 0.7; float s = max(dot(d, normalize(sun)), 0.0); c += (vec3(1.0,0.55,0.2) * pow(s, 8.0) * 0.45 + vec3(1.0,0.85,0.6) * pow(s, 400.0) * 3.0) * (1.0 - nf * 0.92); c += vec3(0.75,0.8,1.0) * pow(s, 400.0) * 1.4 * nf; gl_FragColor = vec4(c,1.0); }",'
ops = [
 ('rob: {}, drops: [], smash: null, skin: "Worker" };',
  'rob: {}, drops: [], smash: null, skin: "Worker", wpn: { cur: "fist", own: { knife: 1, glock: 102 }, clip: { glock: 17 } } };'),
 ('  function bdCopMesh() {',
  BLOCK + '  function bdCopMesh() {'),
 ('let best = null, bdd = 1.35;',
  'let best = null, bdd = BDS.wpn && BDS.wpn.cur === "knife" ? 1.5 : 1.35;'),
 ('BDS.hitCool = 0.42; bdKnock(best, false);',
  'BDS.hitCool = BDS.wpn && BDS.wpn.cur === "knife" ? 0.55 : 0.42; bdKnock(best, false);'),
 ('if (!BDCAM.drag.moved && G.running && MODE === "foot") K.hit = true;',
  'if (!BDCAM.drag.moved && G.running && MODE === "foot") { if (BDS.wpn && BDS.wpn.cur !== "fist" && BDS.wpn.cur !== "knife") bdFire(); else K.hit = true; }'),
 ('stepCamera(dt, time); bdCamPost(); stepMarkers(dt, time);',
  'stepCamera(dt, time); bdCamPost(); bdDayStep(dt); stepMarkers(dt, time);'),
 ('    bdRobTick(dt);\n    bdCamEase(dt);',
  '    bdRobTick(dt);\n    bdCamEase(dt);\n    bdWpnTick(dt);'),
 ('for (const c of BDS.cops) {\n        const dx = S.x - c.x, dz = S.z - c.z, d = Math.hypot(dx, dz) || 0.01;',
  'for (const c of BDS.cops) {\n        if (c.down > 0) { c.down -= dt; if (c.down <= 0) { c.m.rotation.z = 0; c.down = 0; } continue; }\n        const dx = S.x - c.x, dz = S.z - c.z, d = Math.hypot(dx, dz) || 0.01;'),
 ('uniforms: { sun: { value: SUNDIR } },',
  'uniforms: { sun: { value: SUNDIR }, nf: { value: 0 } },'),
 ('fragmentShader: "uniform vec3 sun; varying vec3 vP;',
  'fragmentShader: "uniform vec3 sun; uniform float nf; varying vec3 vP;'),
 (SKY_OLD, SKY_NEW),
 ('<button class="x-phone__tab" data-t="heat" type="button">Heat</button>',
  '<button class="x-phone__tab" data-t="heat" type="button">Heat</button>\n          <button class="x-phone__tab" data-t="gun" type="button">Gun</button>\n          <button class="x-phone__tab" data-t="stats" type="button">Tally</button>'),
 ('    } else {\n      h += "<p class=\'x-phone__sub\'>Property pays about 1.3% of its price every 90 seconds. Buy near the building with B.</p>";',
  GUNROWS),
 ('body.querySelectorAll("[data-buy]").forEach((b) => b.addEventListener("click", () => bdBuy(+b.dataset.buy)));',
  'body.querySelectorAll("[data-buy]").forEach((b) => b.addEventListener("click", () => bdBuy(+b.dataset.buy)));\n    body.querySelectorAll("[data-gun]").forEach((b) => b.addEventListener("click", () => bdGunBuy(b.dataset.gun)));\n    body.querySelectorAll("[data-ammo]").forEach((b) => b.addEventListener("click", () => bdAmmoBuy(b.dataset.ammo)));'),
 (', skin: BDS.skin }));',
  ', skin: BDS.skin, wpn: { cur: BDS.wpn.cur, own: BDS.wpn.own, clip: BDS.wpn.clip } }));'),
 ('if (d.skin) BDS.skin = d.skin;',
  'if (d.skin) BDS.skin = d.skin; if (d.wpn) BDS.wpn = { cur: d.wpn.cur || "fist", own: d.wpn.own || {}, clip: d.wpn.clip || {} };'),
 ('    bdFeelInit();\n',
  '    bdFeelInit();\n    bdWpnInit();\n'),
 ('<div class="x-rob" id="x-rob"></div>',
  '<div class="x-rob" id="x-rob"></div>       <div class="x-wpn" id="x-wpn"></div>       <div class="x-xhair" id="x-xhair"></div>'),
 ('<div class="x-toast" id="x-toast"></div>',
  WHEEL + '<div class="x-toast" id="x-toast"></div>'),
 ('.x-rob.x-on { opacity: 1; }',
  '.x-rob.x-on { opacity: 1; }       ' + CSS.replace('\n', '\n       ')),
 ('<div class="x-howto__row"><span>X / left click</span><span>punch. Near a register or ATM: smash it</span></div>',
  '<div class="x-howto__row"><span>X / left click</span><span>punch. Near a register or ATM: smash it</span></div>\n                <div class="x-howto__row"><span>Q / Tab</span><span>next weapon / weapon list</span></div>\n                <div class="x-howto__row"><span>Left click</span><span>fire when a gun is equipped</span></div>'),
]
for old, new in ops:
    n = s.count(old)
    assert n == 1, 'expected exactly 1 occurrence of %r, found %d' % (old[:70], n)
    s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
import subprocess, re as _re, os as _os
m = _re.search(r'<script type="module">(.*?)</script>', s, _re.S)
if m:
    open('app_check.mjs', 'w', encoding='utf-8').write(m.group(1))
    try:
        r = subprocess.run(['node', '--check', 'app_check.mjs'])
        assert r.returncode == 0, 'JS syntax check failed'
    except FileNotFoundError:
        pass
    _os.remove('app_check.mjs')
print('BD guns patch applied:', len(ops), 'ops, chars', len(s))
