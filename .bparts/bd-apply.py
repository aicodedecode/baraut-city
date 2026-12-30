p = 'index.html'
s = open(p, encoding='utf-8').read()
def rep1(old, new):
    global s
    n = s.count(old)
    assert n == 1, 'expected 1 of %r got %d' % (old[:60], n)
    s = s.replace(old, new)
def rep_slice(start_marker, end_tail, new):
    # replace from start_marker through end_tail (inclusive)
    global s
    a = s.index(start_marker)
    b = s.index(end_tail, a) + len(end_tail)
    s = s[:a] + new + s[b:]

rep1('KeyH: "horn", KeyC: "sneak" };', 'KeyH: "horn", KeyC: "sneak", CapsLock: "walk" };')
rep1('if (e.code === "KeyR" && G.running) restart();', 'if (e.code === "KeyR" && G.running && MODE === "foot") bdReload();')
rep1('addEventListener("keydown", (e) => { if (e.code === "KeyF" || e.code === "Enter" || e.code === "KeyE") { e.preventDefault(); toggleVehicle(); } if (e.code === "KeyN") { mapZoom = mapZoom > 0.5 ? 0.12 : 1.1; } });', 'addEventListener("keydown", (e) => { if (e.code === "KeyF" || e.code === "Enter") { e.preventDefault(); toggleVehicle(); } if (e.code === "KeyN") { mapZoom = mapZoom > 0.5 ? 0.12 : 1.1; } });')
rep_slice('function stepFoot(dt) {', 'C.x += Math.sin(C.h) * C.v * dt; C.z += Math.cos(C.h) * C.v * dt;', '''function stepFoot(dt) {
    if (C.mdx === undefined) { C.mdx = Math.sin(C.h); C.mdz = Math.cos(C.h); }
    const cy0 = Math.atan2(C.x - camera.position.x, C.z - camera.position.z);
    const fx0 = Math.sin(cy0), fz0 = Math.cos(cy0), rx0 = -fz0, rz0 = fx0;
    const ix = (K.right ? 1 : 0) - (K.left ? 1 : 0), iz = (K.gas ? 1 : 0) - (K.brake ? 1 : 0);
    let mx = fx0 * iz + rx0 * ix, mz = fz0 * iz + rz0 * ix;
    const ml = Math.hypot(mx, mz);
    if (ml > 0.01) {
      mx /= ml; mz /= ml;
      const s12 = 1 - Math.exp(-dt * 12);
      C.mdx += (mx - C.mdx) * s12; C.mdz += (mz - C.mdz) * s12;
      const want = (K.boost ? 5.6 : 2.0) * (K.sneak ? 0.45 : 1) * (K.walk ? 0.5 : 1);
      C.v += clamp(want - C.v, -14 * dt, 10 * dt);
      const wantH = Math.atan2(C.mdx, C.mdz);
      const dh = Math.atan2(Math.sin(wantH - C.h), Math.cos(wantH - C.h));
      C.h += clamp(dh, -9 * dt, 9 * dt);
    } else { C.v += clamp(-C.v, -14 * dt, 10 * dt); }
    C.x += C.mdx * C.v * dt; C.z += C.mdz * C.v * dt;''')
rep1('const BDCAM = { yaw: 0, pitch: 0, dist: 1, drag: null, preset: 0 };', 'const BDCAM = { yaw: 0, pitch: 0, dist: 1, drag: null, preset: 0, aim: false };')
rep_slice('function bdCamPost() {', 'camera.lookAt(camLook);\n  }', '''function bdCamPost() {
    if (MODE === "foot") {
      const r = 5.4 * BDCAM.dist * (BDCAM.aim ? 0.5 : 1), py = (C.y || 0) + 1.5, cp = Math.cos(BDCAM.pitch);
      camera.position.set(C.x - Math.sin(BDCAM.yaw) * r * cp, Math.max(0.5, py + Math.sin(BDCAM.pitch) * r * 0.85 + 1.1), C.z - Math.cos(BDCAM.yaw) * r * cp);
      camera.lookAt(C.x, py + 0.35, C.z);
      return;
    }
    if (!BDCAM.yaw && !BDCAM.pitch && BDCAM.dist === 1) return;
    const dx0 = camera.position.x - camLook.x, dy0 = camera.position.y - camLook.y, dz0 = camera.position.z - camLook.z;
    const r0 = Math.hypot(dx0, dz0) * BDCAM.dist, a0 = Math.atan2(dx0, dz0) + BDCAM.yaw;
    camera.position.set(camLook.x + Math.sin(a0) * r0, camLook.y + dy0 + r0 * BDCAM.pitch, camLook.z + Math.cos(a0) * r0);
    camera.lookAt(camLook);
  }''')
rep_slice('function bdCamEase(dt) {', 'BDCAM.yaw *= k; BDCAM.pitch *= k;\n  }', '''function bdCamEase(dt) {
    if (MODE === "foot") return;
    const k = Math.exp(-dt * 2.2);
    BDCAM.yaw *= k; BDCAM.pitch *= k;
  }''')
rep1('glock: { name: "Glock", dmg: 28, head: 4, fo: [15, 60, 0.7], range: 120, rate: 0.3, clip: 17, spread: 0.018 },', 'glock: { name: "Glock", dmg: 28, head: 4, fo: [15, 60, 0.7], range: 120, rate: 0.3, clip: 17, spread: 0.018, reload: 1.0 },')
rep1('deagle: { name: "Desert Eagle", dmg: 55, head: 4, fo: [20, 80, 0.75], range: 150, rate: 0.8, clip: 7, spread: 0.01 },', 'deagle: { name: "Desert Eagle", dmg: 55, head: 4, fo: [20, 80, 0.75], range: 150, rate: 0.8, clip: 7, spread: 0.01, reload: 1.1 },')
rep1('uzi: { name: "Micro SMG", dmg: 16, head: 3.5, fo: [10, 45, 0.65], range: 100, rate: 0.085, clip: 50, spread: 0.04, auto: 1 },', 'uzi: { name: "Micro SMG", dmg: 16, head: 3.5, fo: [10, 45, 0.65], range: 100, rate: 0.085, clip: 50, spread: 0.04, auto: 1, reload: 1.0 },')
rep1('ak47: { name: "AK-47", dmg: 55, head: 4, fo: [25, 110, 0.75], range: 250, rate: 0.12, clip: 30, spread: 0.022, auto: 1 }', 'ak47: { name: "AK-47", dmg: 55, head: 4, fo: [25, 110, 0.75], range: 250, rate: 0.12, clip: 30, spread: 0.022, auto: 1, reload: 1.3 }')
BD2 = '''  let bdWheelMode = "wpn";
  function bdWpnSel(n) { const l = bdWpnList(); const k = l[n - 1]; if (!k || k === BDS.wpn.cur) return; BDS.wpn.cur = k; toast("Weapon: " + bdWpnName(k), ""); }
  function bdReload() { const g = BDS.wpn.cur, w = BD_GUNS[g]; if (!w || w.melee || bdReloading > 0) return; if ((BDS.wpn.clip[g] || 0) >= w.clip || (BDS.wpn.own[g] || 0) <= 0) return; bdReloading = w.reload || 1; }
  function bdRenderChars() { const t = $("x-wheeltitle"); if (t) t.textContent = "Characters"; const b = $("x-wheelbody"); if (!b) return; let h = ""; BD_SKINS.forEach((nm, i) => { h += "<button class='x-wheel__row" + (BDS.skin === nm ? " x-on" : "") + "' data-char='" + i + "'><b>" + nm + "</b><span>" + (i + 1) + "</span></button>"; }); b.innerHTML = h; }
  function bdCharsInit() { const host = $("x-chars"); if (!host) return; host.innerHTML = BD_SKINS.map((nm) => "<button type='button' data-skin='" + nm + "'>" + nm + "</button>").join(""); const mark = () => host.querySelectorAll("button").forEach((b) => b.classList.toggle("x-on", b.dataset.skin === BDS.skin)); mark(); host.addEventListener("click", (e) => { const b = e.target.closest("[data-skin]"); if (!b) return; bdSetSkin(BD_SKINS.indexOf(b.dataset.skin)); mark(); }); }
  bdCharsInit();
'''
rep1('  const BD_DAY = {', BD2 + '  const BD_DAY = {')
rep1('const ox = C.x, oy = 1.35 + (C.y || 0), oz = C.z;\n    const rc = new THREE.Raycaster(); rc.setFromCamera({ x: 0, y: 0 }, camera);', 'const ox = camera.position.x, oy = camera.position.y, oz = camera.position.z;\n    const o0 = Math.max(2, Math.hypot(ox - C.x, oy - 1.3 - (C.y || 0), oz - C.z) + 0.6);\n    const rc = new THREE.Raycaster(); rc.setFromCamera({ x: 0, y: 0 }, camera);')
rep1('for (let dd = 2; dd < w.range; dd += 2) { if (collide(ox + dx * dd, oz + dz * dd, 0.25).hit) { hit = dd; break; } }', 'for (let dd = o0; dd < w.range; dd += 2) { if (collide(ox + dx * dd, oz + dz * dd, 0.25).hit) { hit = dd; break; } }')
rep1('bdTracer(ox + dx * 0.6, oy - 0.1, oz + dz * 0.6, ox + dx * hit, oy + dy * hit, oz + dz * hit);', 'bdTracer(C.x, 1.25 + (C.y || 0), C.z, ox + dx * hit, oy + dy * hit, oz + dz * hit);')
rep1('BDS.wpn.clip[g]--;\n    bdWpnCd = w.rate; bdShotSfx();', 'BDS.wpn.clip[g]--;\n    if (BDS.wpn.clip[g] <= 0 && (BDS.wpn.own[g] || 0) > 0) bdReloading = w.reload || 1;\n    bdWpnCd = w.rate; bdShotSfx();')
rep1('if (bdReloading > 0) { bdReloading -= dt; if (bdReloading <= 0) { const g = BDS.wpn.cur, w = BD_GUNS[g]; if (w && w.clip) { const res = BDS.wpn.own[g] || 0, take = Math.min(w.clip, res); BDS.wpn.clip[g] = take; BDS.wpn.own[g] = res - take; } } }', 'if (bdReloading > 0) { bdReloading -= dt; if (bdReloading <= 0) { bdReloading = 0; const g = BDS.wpn.cur, w = BD_GUNS[g]; if (w && w.clip) { const res = BDS.wpn.own[g] || 0, take = Math.min(w.clip - (BDS.wpn.clip[g] || 0), res); if (take > 0) { BDS.wpn.clip[g] = (BDS.wpn.clip[g] || 0) + take; BDS.wpn.own[g] = res - take; } } } }')
rep1('if (ch) ch.style.display = armed && w && !w.melee ? "block" : "none";', 'if (ch) ch.style.display = armed && (BDCAM.aim || (w && !w.melee)) ? "block" : "none";')
rep1('if (e.code === "Digit1" || e.code === "Digit2" || e.code === "Digit3") { if (MODE === "foot") bdSetSkin(+e.code.slice(5) - 1); else toast("Get off first", "Skins switch on foot"); }', '')
rep1('toast("Character: " + BD_SKINS[i], "Keys 1-3 switch. Saved.");', 'toast("Character: " + BD_SKINS[i], "Hold Alt to switch. Saved.");')
rep1('C.h = P.h; C.v = 0; MODE = "foot"; if (PLAYER) PLAYER.root.visible = true; P.v = 0; }', 'C.h = P.h; C.v = 0; MODE = "foot"; BDCAM.yaw = P.h; BDCAM.pitch = 0; if (PLAYER) PLAYER.root.visible = true; P.v = 0; }')
rep1('if (wl) wl.addEventListener("pointerdown", (e) => { if (e.target === wl) { wl.hidden = true; return; } const b = e.target.closest("[data-wpn]"); if (b) { BDS.wpn.cur = b.dataset.wpn; wl.hidden = true; toast("Weapon: " + bdWpnName(BDS.wpn.cur), ""); } });', 'if (wl) wl.addEventListener("pointerdown", (e) => { if (e.target === wl) { wl.hidden = true; return; } const cb = e.target.closest("[data-char]"); if (cb) { bdSetSkin(+cb.dataset.char); wl.hidden = true; bdWheelMode = "wpn"; return; } const b = e.target.closest("[data-wpn]"); if (b) { BDS.wpn.cur = b.dataset.wpn; wl.hidden = true; toast("Weapon: " + bdWpnName(BDS.wpn.cur), ""); } });')
rep1('''    addEventListener("keydown", (e) => {
      if (e.repeat || !G.running) return;
      if (e.code === "KeyQ" && MODE === "foot") { e.preventDefault(); bdWpnCycle(); }
      if (e.code === "Tab") { e.preventDefault(); if (wl) { bdRenderWheel(); wl.hidden = !wl.hidden; } }
    });''', '''    addEventListener("keydown", (e) => {
      if (e.repeat) return;
      if (e.code === "AltLeft" || e.code === "AltRight") { e.preventDefault(); if (!G.running) return; bdWheelMode = "char"; if (wl) { bdRenderChars(); wl.hidden = false; } return; }
      if (e.code === "KeyE" && G.running) { BDCAM.aim = true; return; }
      if (!G.running) return;
      if (e.code === "KeyQ" && MODE === "foot") { e.preventDefault(); bdWpnCycle(); }
      if (e.code === "Tab") { e.preventDefault(); if (wl) { bdWheelMode = "wpn"; const tt = $("x-wheeltitle"); if (tt) tt.textContent = "Weapons"; bdRenderWheel(); wl.hidden = !wl.hidden; } }
      if (e.code.startsWith("Digit")) { const n = +e.code.slice(5); if (!n) return; if (bdWheelMode === "char" || e.altKey) { if (MODE === "foot") bdSetSkin(n - 1); } else bdWpnSel(n); }
    });
    addEventListener("keyup", (e) => {
      if (e.code === "AltLeft" || e.code === "AltRight") { bdWheelMode = "wpn"; if (wl) wl.hidden = true; }
      if (e.code === "KeyE") BDCAM.aim = false;
    });
    if (cv && !matchMedia("(pointer: coarse)").matches) {
      cv.addEventListener("pointerdown", () => { if (G.running && document.pointerLockElement !== cv) { try { cv.requestPointerLock(); } catch (e2) {} } });
      addEventListener("mousemove", (e) => { if (document.pointerLockElement !== cv) return; BDCAM.yaw -= e.movementX * 0.0026; BDCAM.pitch = clamp(BDCAM.pitch + e.movementY * 0.0022, -0.25, 1.15); });
    }
    addEventListener("pointerdown", (e) => { if (e.button === 2 && G.running && MODE === "foot") BDCAM.aim = true; });
    addEventListener("pointerup", (e) => { if (e.button === 2) BDCAM.aim = false; });''')
rep1('<div class="x-howto__top"><b>Weapons</b><button class="x-howto__x" id="x-wheelclose"', '<div class="x-howto__top"><b id="x-wheeltitle">Weapons</b><button class="x-howto__x" id="x-wheelclose"')
rep1('<button class="x-btn x-go" id="x-go" type="button" style="background:#ffb238">Start exploring</button>', '<div class="x-chars" id="x-chars"></div>\n         <button class="x-btn x-go" id="x-go" type="button" style="background:#ffb238">Start exploring</button>')
rep1('.x-rob.x-on { opacity: 1; }', '.x-rob.x-on { opacity: 1; }       .x-chars { display: flex; gap: 8px; justify-content: center; margin: 0 0 16px; }       .x-chars button { font: 600 14px "Geist", sans-serif; color: #fff; background: rgba(255,255,255,0.08); border: 1px solid rgba(255,230,200,0.25); border-radius: 999px; padding: 9px 18px; cursor: pointer; }       .x-chars button.x-on { background: linear-gradient(90deg, #ffb238, #ff7a1a); color: #1b1208; border-color: transparent; }')
rep1('<p class="x-help" id="x-help">WASD / arrows move · F get on / off · P phone · B buy at property · X punch · Space jump · C sneak · Shift run / boost · H horn · R respawn · 1-3 character · drag orbit · wheel zoom · F1 help</p>', '<p class="x-help" id="x-help">WASD move (mouse look) · Shift sprint · Caps Lock walk · Space jump · C sneak · F get on / off · Left click fire / punch · Right click or E (hold) aim · R reload · Tab / 1-9 weapons · hold Alt character · P phone · B buy · H horn · wheel zoom · F1 help</p>')
a = s.index('<div class="x-howto__row"><span>WASD / arrows</span>')
b = s.index('</div>', s.index('<span>fire when a gun is equipped</span>')) + 6
ROWS = '''<div class="x-howto__row"><span>WASD / arrows</span><span>move, relative to the camera</span></div>
                <div class="x-howto__row"><span>Shift</span><span>sprint</span></div>
                <div class="x-howto__row"><span>Caps Lock (hold)</span><span>walk</span></div>
                <div class="x-howto__row"><span>Space</span><span>jump</span></div>
                <div class="x-howto__row"><span>C</span><span>sneak</span></div>
                <div class="x-howto__row"><span>F</span><span>interact, get on or off a vehicle</span></div>
                <div class="x-howto__row"><span>Right mouse / E (hold)</span><span>aim</span></div>
                <div class="x-howto__row"><span>Left mouse</span><span>shoot or punch. Near a register or ATM: smash it</span></div>
                <div class="x-howto__row"><span>R</span><span>reload</span></div>
                <div class="x-howto__row"><span>Tab / 1-9</span><span>weapons</span></div>
                <div class="x-howto__row"><span>Alt (hold)</span><span>switch character (1-3 or click)</span></div>'''
s = s[:a] + ROWS + s[b:]
rep1('Starter kit: knife + Glock with 102 rounds. Guns stay yours; ammo bought here. Aim with the camera drag, fire with left click.', 'Starter kit: knife + Glock with 102 rounds. Guns stay yours; ammo bought here. Aim with the right mouse or E, fire with left click.')
open(p, 'w', encoding='utf-8').write(s)
print('BD ctrl patch applied, chars', len(s))
