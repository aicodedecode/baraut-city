p = 'index.html'
s = open(p, encoding='utf-8').read()
BLOCK = '''  // ================= BD FEEL: skins, orbit camera, jump, sneak, help (BayDay-style) =================
  const BD_SKINS = ["Worker", "Suit", "Adventurer"];
  let bdSkinI = 0;
  function bdSetSkin(i) {
    if (!HAS_GLB || !PLAYER) return;
    i = ((i % BD_SKINS.length) + BD_SKINS.length) % BD_SKINS.length;
    if (bdSkinI === i) return;
    bdSkinI = i;
    const vis = PLAYER.root.visible;
    scene.remove(PLAYER.root);
    PLAYER = makeHuman(BD_SKINS[i]);
    scene.add(PLAYER.root);
    PLAYER.root.visible = vis;
    playAnim(PLAYER, "Idle", 0);
    BDS.skin = BD_SKINS[i];
    toast("Character: " + BD_SKINS[i], "Keys 1-3 switch. Saved.");
    bdSave();
  }
  const BDCAM = { yaw: 0, pitch: 0, dist: 1, drag: null, preset: 0 };
  const BD_CAM_PRESETS = [1, 0.6, 1.7];
  function bdCamPost() {
    if (!BDCAM.yaw && !BDCAM.pitch && BDCAM.dist === 1) return;
    const dx0 = camera.position.x - camLook.x, dy0 = camera.position.y - camLook.y, dz0 = camera.position.z - camLook.z;
    const r0 = Math.hypot(dx0, dz0) * BDCAM.dist, a0 = Math.atan2(dx0, dz0) + BDCAM.yaw;
    camera.position.set(camLook.x + Math.sin(a0) * r0, camLook.y + dy0 + r0 * BDCAM.pitch, camLook.z + Math.cos(a0) * r0);
    camera.lookAt(camLook);
  }
  function bdCamEase(dt) {
    if (BDCAM.drag) return;
    const k = Math.exp(-dt * 2.2);
    BDCAM.yaw *= k; BDCAM.pitch *= k;
  }
  function bdFeelInit() {
    const si = BD_SKINS.indexOf(BDS.skin || "Worker");
    if (si > 0) bdSetSkin(si);
    const cv = $("x-canvas");
    if (cv) {
      cv.addEventListener("pointerdown", (e) => { if (e.button !== 0 || !G.running) return; BDCAM.drag = { x: e.clientX, y: e.clientY, id: e.pointerId, moved: false }; try { cv.setPointerCapture(e.pointerId); } catch (_) {} });
      cv.addEventListener("pointermove", (e) => { if (!BDCAM.drag || BDCAM.drag.id !== e.pointerId) return; const dx = e.clientX - BDCAM.drag.x, dy = e.clientY - BDCAM.drag.y; BDCAM.drag.x = e.clientX; BDCAM.drag.y = e.clientY; if (Math.abs(dx) + Math.abs(dy) > 3) BDCAM.drag.moved = true; BDCAM.yaw -= dx * 0.008; BDCAM.pitch = clamp(BDCAM.pitch + dy * 0.006, -0.12, 1.1); });
      const end = (e) => { if (!BDCAM.drag || BDCAM.drag.id !== e.pointerId) return; if (!BDCAM.drag.moved && G.running && MODE === "foot") K.hit = true; BDCAM.drag = null; };
      cv.addEventListener("pointerup", end); cv.addEventListener("pointercancel", end);
      cv.addEventListener("wheel", (e) => { if (!G.running) return; e.preventDefault(); BDCAM.dist = clamp(BDCAM.dist * Math.exp(clamp(e.deltaY, -240, 240) * 0.0025), 0.5, 2.4); }, { passive: false });
      cv.addEventListener("contextmenu", (e) => e.preventDefault());
    }
    const openHelp = (v) => { const el = $("x-howto"); if (el) el.hidden = !v; };
    const hb = $("x-helpbtn"); if (hb) hb.addEventListener("click", () => openHelp($("x-howto").hidden));
    const hs = $("x-howtostart"); if (hs) hs.addEventListener("click", () => openHelp(true));
    const hc = $("x-howtoclose"); if (hc) hc.addEventListener("click", () => openHelp(false));
    const hel = $("x-howto"); if (hel) hel.addEventListener("pointerdown", (e) => { if (e.target === hel) openHelp(false); });
    addEventListener("keydown", (e) => {
      if (e.code === "Escape") { openHelp(false); return; }
      if (e.repeat || !G.running) return;
      if (e.code === "Digit1" || e.code === "Digit2" || e.code === "Digit3") { if (MODE === "foot") bdSetSkin(+e.code.slice(5) - 1); else toast("Get off first", "Skins switch on foot"); }
      if (e.code === "Space" && MODE === "foot" && C.y <= 0.01) C.vy = 5.4;
      if (e.code === "KeyV") { BDCAM.preset = (BDCAM.preset + 1) % 3; BDCAM.dist = BD_CAM_PRESETS[BDCAM.preset]; toast("Camera: " + ["chase", "near", "far"][BDCAM.preset], "Drag to orbit, wheel to zoom"); }
      if (e.code === "F1") { e.preventDefault(); openHelp($("x-howto").hidden); }
    });
  }
'''
PANEL = '''<div class="x-howto" id="x-howto" hidden>
          <div class="x-howto__box">
            <div class="x-howto__top"><b>How to play</b><button class="x-howto__x" id="x-howtoclose" type="button" aria-label="Close">×</button></div>
            <div class="x-howto__scroll">
              <section><h3>On foot</h3>
                <div class="x-howto__row"><span>WASD / arrows</span><span>move</span></div>
                <div class="x-howto__row"><span>Shift</span><span>sprint</span></div>
                <div class="x-howto__row"><span>Space</span><span>jump</span></div>
                <div class="x-howto__row"><span>C (hold)</span><span>sneak</span></div>
                <div class="x-howto__row"><span>X / left click</span><span>punch. Near a register or ATM: smash it</span></div>
                <div class="x-howto__row"><span>F</span><span>get on or off the bike or car</span></div>
                <div class="x-howto__row"><span>B</span><span>buy the property you stand at</span></div>
                <div class="x-howto__row"><span>1 / 2 / 3</span><span>switch character</span></div>
              </section>
              <section><h3>Driving</h3>
                <div class="x-howto__row"><span>W / S</span><span>accelerate / brake, reverse</span></div>
                <div class="x-howto__row"><span>A / D</span><span>steer</span></div>
                <div class="x-howto__row"><span>Space</span><span>brake and drift</span></div>
                <div class="x-howto__row"><span>Shift</span><span>boost</span></div>
                <div class="x-howto__row"><span>H</span><span>horn</span></div>
                <div class="x-howto__row"><span>F</span><span>get off (stop first)</span></div>
              </section>
              <section><h3>Anywhere</h3>
                <div class="x-howto__row"><span>Drag</span><span>orbit the camera</span></div>
                <div class="x-howto__row"><span>Wheel</span><span>zoom</span></div>
                <div class="x-howto__row"><span>V</span><span>camera distance: chase, near, far</span></div>
                <div class="x-howto__row"><span>P</span><span>phone: jobs, bank, heat</span></div>
                <div class="x-howto__row"><span>N</span><span>map zoom</span></div>
                <div class="x-howto__row"><span>R</span><span>respawn</span></div>
                <div class="x-howto__row"><span>M</span><span>mute</span></div>
                <div class="x-howto__row"><span>F1</span><span>this panel</span></div>
              </section>
            </div>
          </div>
        </div>
        '''
CSS = '''.x-howto { position: fixed; inset: 0; z-index: 40; display: grid; place-items: center; background: rgba(12,7,3,0.55); }
       .x-howto[hidden] { display: none; }
       .x-howto__box { width: min(92vw, 860px); max-height: 84vh; overflow: hidden; background: rgba(24,16,9,0.9); backdrop-filter: blur(18px); -webkit-backdrop-filter: blur(18px); border: 1px solid rgba(255,230,200,0.22); border-radius: 18px; box-shadow: 0 18px 60px rgba(0,0,0,0.5); color: #fff; }
       .x-howto__top { display: flex; align-items: center; justify-content: space-between; padding: 14px 18px; border-bottom: 1px solid rgba(255,230,200,0.16); font: 600 17px "Geist", sans-serif; }
       .x-howto__x { background: rgba(255,255,255,0.08); color: #fff; border: 0; border-radius: 999px; width: 30px; height: 30px; font-size: 16px; cursor: pointer; }
       .x-howto__scroll { overflow-y: auto; max-height: calc(84vh - 62px); display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 12px; padding: 14px 18px 18px; }
       .x-howto__scroll h3 { margin: 0 0 8px; font: var(--type-caption); letter-spacing: 0.08em; text-transform: uppercase; color: #ffd27a; }
       .x-howto__row { display: flex; justify-content: space-between; gap: 12px; padding: 5px 0; border-top: 1px solid rgba(255,255,255,0.07); font: var(--type-label); }
       .x-howto__row span:first-child { font-family: "Geist Mono", monospace; font-weight: 600; color: #ffd9a0; white-space: nowrap; }
       .x-howto__row span:last-child { color: rgba(255,255,255,0.78); text-align: right; }'''
ops = [
 ('rob: {}, drops: [], smash: null };',
  'rob: {}, drops: [], smash: null, skin: "Worker" };'),
 ('  function bdCopMesh() {',
  BLOCK + '  function bdCopMesh() {'),
 ('ShiftRight: "boost", KeyH: "horn" };',
  'ShiftRight: "boost", KeyH: "horn", KeyC: "sneak" };'),
 ('const want = fwd > 0 ? (K.boost ? 5.6 : 2.0) : fwd < 0 ? -1.4 : 0;',
  'const want = fwd > 0 ? (K.boost ? 5.6 : 2.0) * (K.sneak ? 0.45 : 1) : fwd < 0 ? -1.4 : 0;'),
 ('C.x = clamp(C.x, BND[0], BND[1]); C.z = clamp(C.z, BND[2], BND[3]);',
  'C.x = clamp(C.x, BND[0], BND[1]); C.z = clamp(C.z, BND[2], BND[3]);\n    if (C.y > 0 || C.vy) { C.vy -= 15 * dt; C.y += C.vy * dt; if (C.y <= 0) { C.y = 0; C.vy = 0; } }'),
 ('const C = { x: 0, z: 0, h: 0, v: 0 };',
  'const C = { x: 0, z: 0, h: 0, v: 0, y: 0, vy: 0 };'),
 ('PLAYER.root.position.set(C.x, 0, C.z)',
  'PLAYER.root.position.set(C.x, C.y || 0, C.z)'),
 ('P.h = C.h; P.v = 0; P.u = 0; }',
  'P.h = C.h; P.v = 0; P.u = 0; P.y = C.y || 0; }'),
 ('stepCamera(dt, time); stepMarkers(dt, time);',
  'stepCamera(dt, time); bdCamPost(); stepMarkers(dt, time);'),
 ('    bdRobTick(dt);',
  '    bdRobTick(dt);\n    bdCamEase(dt);'),
 ('heists: BDS.heists, rob: bdRobSave() }));',
  'heists: BDS.heists, rob: bdRobSave(), skin: BDS.skin }));'),
 ('if (d.rob) BDS.rob = d.rob;',
  'if (d.rob) BDS.rob = d.rob; if (d.skin) BDS.skin = d.skin;'),
 ('    bdRobMeshes();\n',
  '    bdRobMeshes();\n    bdFeelInit();\n'),
 ('<button class="x-btn" id="x-mute" type="button">Mute</button>',
  '<button class="x-btn" id="x-helpbtn" type="button">Help</button>         <button class="x-btn" id="x-mute" type="button">Mute</button>'),
 ('<button class="x-btn x-go" id="x-go" type="button" style="background:#ffb238">Start exploring</button>',
  '<button class="x-btn x-go" id="x-go" type="button" style="background:#ffb238">Start exploring</button>\n         <button class="x-btn" id="x-howtostart" type="button">How to play</button>'),
 ('WASD / arrows move · F get on / off · P phone · B buy at property · X punch · Shift run / boost · Space brake · H horn · R respawn · N map zoom · M mute',
  'WASD / arrows move · F get on / off · P phone · B buy at property · X punch · Space jump · C sneak · Shift run / boost · H horn · R respawn · 1-3 character · drag orbit · wheel zoom · F1 help'),
 ('<div class="x-toast" id="x-toast"></div>',
  PANEL + '<div class="x-toast" id="x-toast"></div>'),
 ('.x-rob.x-on { opacity: 1; }',
  '.x-rob.x-on { opacity: 1; }       ' + CSS.replace('\n', '\n       ')),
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
print('BD feel patch applied:', len(ops), 'ops, chars', len(s))
