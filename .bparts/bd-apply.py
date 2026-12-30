# -*- coding: utf-8 -*-
# Chunk 6: building interiors (cutaway walls, door markers, F enter/leave)
p = 'index.html'
s = open(p, encoding='utf-8').read()
len0 = len(s)
ops = []
def op(find, repl): ops.append((find, repl))

op('<div class="x-rob" id="x-dest" style="bottom: 84px"></div>',
   '<div class="x-rob" id="x-dest" style="bottom: 84px"></div>       <div class="x-rob" id="x-door" style="bottom: 40px"></div>')

op('<span>interact, get on or off a vehicle</span>',
   '<span>interact, enter a building, get on or off a vehicle</span>')

op('''    if (bl2) { const f = frontOf(bl2, 8); BD_ROB.push({ id: "atm:bank", kind: "atm", name: "Baraut Bank ATM", x: f.x, z: f.z }); }
  }
''',
'''    if (bl2) { const f = frontOf(bl2, 8); BD_ROB.push({ id: "atm:bank", kind: "atm", name: "Baraut Bank ATM", x: f.x, z: f.z }); }
  }
  // ================= BD INT: enterable building interiors (cutaway walls) =================
  var BDINT = null;
  const BD_ROOMS = [];
  { const ik = ["hospital", "college", "market", "station"];
    ik.forEach((k, i) => { const l = LMS.find((x) => x.kind === k); if (!l) return; const f = frontOf(l, 2); BD_ROOMS.push({ kind: k, name: l.name.replace(/ \\(.*\\)/, ""), dx: f.x, dz: f.z, rx: 3300 + i * 46, rz: 260, walls: [], built: false, marked: false }); });
  }
''')

op('''      g.position.set(t.x, 0, t.z); scene.add(g); t.m = g;
    }
  }
  let bdRobTxt = "";''',
'''      g.position.set(t.x, 0, t.z); scene.add(g); t.m = g;
    }
  }
  function bdIntBuild(r) {
    const g = new THREE.Group(); g.position.set(r.rx, 0, r.rz); scene.add(g); r.g = g;
    const wallC = "#cfc3ae";
    g.add(bdBox(20, 0.2, 14, "#b8a888", 0, -0.1, 0, true));
    const mkWall = (w, d, x, z, nx, nz) => { const m = bdBox(w, 3, d, wallC, x, 1.5, z, true); m.userData.n = [nx, nz]; g.add(m); r.walls.push(m); };
    mkWall(20, 0.35, 0, -6.825, 0, -1);
    mkWall(9.1, 0.35, -5.45, 6.825, 0, 1); mkWall(9.1, 0.35, 5.45, 6.825, 0, 1);
    mkWall(0.35, 13.3, 9.825, 0, 1, 0); mkWall(0.35, 13.3, -9.825, 0, -1, 0);
    g.add(bdBox(2.6, 0.9, 0.35, wallC, 0, 2.55, 6.825, true));
    g.add(bdBox(1.9, 0.06, 1.3, "#ffd27a", 0, 0.03, 6, false));
    g.add(bdBox(1.6, 0.08, 0.2, "#fff7d6", -5, 2.85, 0, false)); g.add(bdBox(1.6, 0.08, 0.2, "#fff7d6", 5, 2.85, 0, false));
    const solid = (m, hx, hz) => { g.add(m); addColl(r.rx + m.position.x, r.rz + m.position.z, 0, hx, hz); };
    if (r.kind === "hospital") {
      const d1 = bdBox(3, 1.05, 0.8, "#7a5c3e", -4, 0.525, -1.5, true); solid(d1, 1.5, 0.4);
      g.add(bdBox(0.9, 0.35, 0.06, "#fff", -4, 1.25, -1.1, false));
      for (const pair of [[-6, 0], [0, 1], [6, 2]]) {
        const bx = pair[0], k = pair[1];
        const bed = bdBox(1.1, 0.5, 2.4, "#e8e2d4", bx, 0.25, -4.4, true); solid(bed, 0.55, 1.2);
        g.add(bdBox(1.14, 0.1, 1.3, k === 1 ? "#4a8f5f" : "#3f7f9f", bx, 0.56, -4.7, true));
        g.add(bdBox(0.9, 0.16, 0.5, "#fff", bx, 0.58, -3.55, true));
      }
      g.add(bdBox(1.3, 1.3, 0.06, "#fff", 0, 2.1, -6.6, false));
      g.add(bdBox(0.9, 0.26, 0.08, "#d23b2f", 0, 2.1, -6.56, false)); g.add(bdBox(0.26, 0.9, 0.08, "#d23b2f", 0, 2.1, -6.56, false));
      for (const cx of [3.2, 4.6]) g.add(bdBox(0.6, 0.5, 0.6, "#3a6ea5", cx, 0.25, 2.6, true));
    } else if (r.kind === "college") {
      g.add(bdBox(6, 1.6, 0.1, "#2f4f38", 0, 1.7, -6.6, false));
      g.add(bdBox(6.3, 0.12, 0.2, "#7a5c3e", 0, 0.95, -6.55, true));
      const td = bdBox(2.2, 0.8, 0.8, "#7a5c3e", -5, 0.4, -4.2, true); solid(td, 1.1, 0.4);
      for (const zx of [1.4, 3.4]) for (const dx2 of [-6, -2, 2, 6]) { const dk = bdBox(1.2, 0.75, 0.7, "#8a6a46", dx2, 0.375, zx, true); solid(dk, 0.6, 0.35); }
    } else if (r.kind === "market") {
      const cols = ["#c96a2f", "#3f7f9f", "#4a8f5f"];
      for (const z2 of [-4, 0, 4]) {
        const rk = bdBox(0.8, 1.8, 3.2, "#5a4632", -8.2, 0.9, z2, true); solid(rk, 0.4, 1.6);
        const ci = ((z2 + 4) / 4) % 3;
        g.add(bdBox(0.55, 0.4, 0.7, cols[ci], -8.2, 2.05, z2 - 0.8, false));
        g.add(bdBox(0.55, 0.4, 0.7, cols[(ci + 2) % 3], -8.2, 2.05, z2 + 0.8, false));
      }
      const ct = bdBox(3.2, 1.0, 0.9, "#7a5c3e", 4, 0.5, 3.5, true); solid(ct, 1.6, 0.45);
      g.add(bdBox(0.5, 0.4, 0.4, "#2a2f3a", 4, 1.2, 3.5, true));
      const cr = bdBox(0.9, 0.9, 0.9, "#a5763d", 7.5, 0.45, -4, true); solid(cr, 0.45, 0.45);
      g.add(bdBox(0.8, 0.8, 0.8, "#8a6238", 7.5, 1.35, -4, true));
    } else {
      const tc = bdBox(4, 1.1, 0.8, "#7a5c3e", -5, 0.55, -2, true); solid(tc, 2, 0.4);
      g.add(bdBox(2.6, 0.5, 0.06, "#7fd0ff", -5, 1.5, -1.62, false));
      for (const bx2 of [-3, 0.5, 4]) { const bn = bdBox(2.4, 0.45, 0.6, "#6b4f34", bx2, 0.225, -5.4, true); solid(bn, 1.2, 0.3); }
      g.add(bdBox(2.4, 1.4, 0.08, "#1e2a38", 3, 1.9, -6.6, false));
      g.add(bdBox(2.1, 0.06, 0.1, "#fff", 3, 2.2, -6.56, false)); g.add(bdBox(2.1, 0.06, 0.1, "#fff", 3, 1.7, -6.56, false));
    }
  }
  let bdRobTxt = "";''')

op('''  function bdMini(g, toM) {''',
'''  function bdDoorNear() {
    const S = cur();
    if (BDINT) { const r = BDINT; if (Math.hypot(r.rx - S.x, r.rz + 6 - S.z) < 2.1) return { leave: true, r }; return null; }
    if (MODE !== "foot") return null;
    let best = null, bd = 2.6;
    for (const r of BD_ROOMS) { const d = Math.hypot(r.dx - S.x, r.dz - S.z); if (d < bd) { bd = d; best = r; } }
    return best ? { r: best } : null;
  }
  function bdDoorF() {
    if (MODE !== "foot") return false;
    const n = bdDoorNear(); if (!n) return false;
    const r = n.r;
    if (n.leave) { C.x = r.from.x; C.z = r.from.z; C.h = r.from.h; r.g.visible = false; BDINT = null; toast("Back outside", ""); sfx("ding"); return true; }
    if (!r.built) { bdIntBuild(r); r.built = true; }
    r.from = { x: C.x, z: C.z, h: C.h };
    r.g.visible = true; BDINT = r; BDCOV = null;
    C.x = r.rx; C.z = r.rz + 4.6; C.h = Math.PI; C.v = 0;
    toast(r.name, "Interior \\u00b7 press F at the door pad to leave"); sfx("ding");
    return true;
  }
  function bdIntTick() {
    if (!BDINT) return;
    const r = BDINT;
    C.x = clamp(C.x, r.rx - 9, r.rx + 9); C.z = clamp(C.z, r.rz - 6, r.rz + 6);
    const vx = camera.position.x - r.rx, vz = camera.position.z - r.rz;
    for (const w of r.walls) { const n = w.userData.n; w.visible = n[0] * vx + n[1] * vz <= 0.5; }
  }
  let bdDoorTxt = "";
  function bdDoorTick() {
    if (!BD_ROOMS.length) return;
    if (!BD_ROOMS[0].marked) { for (const r of BD_ROOMS) { const dm = new THREE.Mesh(new THREE.CylinderGeometry(1.15, 1.15, 2.6, 20, 1, true), new THREE.MeshBasicMaterial({ color: "#ffd27a", transparent: true, opacity: 0.28, side: THREE.DoubleSide })); dm.position.set(r.dx, 1.3, r.dz); scene.add(dm); dm.add(bdBox(2.2, 0.05, 2.2, "#ffd27a", 0, -1.28, 0, false)); r.m = dm; r.marked = true; } }
    const S = cur(), n = bdDoorNear();
    let txt = "";
    if (n) txt = n.leave ? "F \\u00b7 Leave " + n.r.name : "F \\u00b7 Enter " + n.r.name;
    const el = $("x-door"); if (!el) return;
    if (txt !== bdDoorTxt) { bdDoorTxt = txt; el.textContent = txt; el.classList.toggle("x-on", !!txt); }
    if (txt) { const re = $("x-rob"); if (re) { re.textContent = ""; re.classList.remove("x-on"); bdRobTxt = ""; } }
  }
  function bdMini(g, toM) {''')

op('''    if (!G.running) return;
    if (MODE === "foot") { const k = nearVeh();''',
'''    if (!G.running) return;
    if (bdDoorF()) return;
    if (MODE === "foot") { const k = nearVeh();''')

op('''    bdRobTick(dt);''',
'''    bdRobTick(dt);
    bdDoorTick();
    bdIntTick();''')

op('''    const ps = collide(C.x, C.z, 0.35); if (ps.hit) { C.x += ps.x; C.z += ps.z; }
    C.x = clamp(C.x, BND[0], BND[1]); C.z = clamp(C.z, BND[2], BND[3]);''',
'''    const ps = collide(C.x, C.z, 0.35); if (ps.hit) { C.x += ps.x; C.z += ps.z; }
    if (!BDINT) { C.x = clamp(C.x, BND[0], BND[1]); C.z = clamp(C.z, BND[2], BND[3]); }''')

op('''    for (const k of ["bike", "car"]) { const v = VEH[k], r = k === "car" ? 1.6 : 0.8, dx = C.x - v.x, dz = C.z - v.z, d = Math.hypot(dx, dz); if (d < r && d > 0.01) { C.x = v.x + dx / d * r; C.z = v.z + dz / d * r; } }
    C.x = clamp(C.x, BND[0], BND[1]); C.z = clamp(C.z, BND[2], BND[3]);''',
'''    for (const k of ["bike", "car"]) { const v = VEH[k], r = k === "car" ? 1.6 : 0.8, dx = C.x - v.x, dz = C.z - v.z, d = Math.hypot(dx, dz); if (d < r && d > 0.01) { C.x = v.x + dx / d * r; C.z = v.z + dz / d * r; } }
    if (!BDINT) { C.x = clamp(C.x, BND[0], BND[1]); C.z = clamp(C.z, BND[2], BND[3]); }''')

n = 0
for find, repl in ops:
    c = s.count(find)
    assert c == 1, ("count", c, find[:90])
    s = s.replace(find, repl)
    n += 1
open(p, 'w', encoding='utf-8').write(s)
print('BD chunk6 patch applied:', n, 'ops,', len0, '->', len(s), 'chars')
