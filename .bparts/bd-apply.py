p = 'index.html'
s = open(p, encoding='utf-8').read()
BLOCK = '''  // ================= BD ROBBERY: registers, ATMs, cash drops (BayDay numbers) =================
  const BD_ROB = [];
  { const rk = ["market", "fuel", "busstand", "station"], ak = ["hospital", "college"];
    rk.forEach((k) => { const l = LMS.find((x) => x.kind === k); if (l) { const f = frontOf(l, 2); BD_ROB.push({ id: "reg:" + k, kind: "reg", name: l.name.replace(/ \\(.*\\)/, ""), x: f.x, z: f.z }); } });
    ak.forEach((k) => { const l = LMS.find((x) => x.kind === k); if (l) { const f = frontOf(l, 2); BD_ROB.push({ id: "atm:" + k, kind: "atm", name: l.name.replace(/ \\(.*\\)/, ""), x: f.x, z: f.z }); } });
    const bl2 = LMS.find((l) => l.kind === "busstand") || LMS.find((l) => l.kind === "market");
    if (bl2) { const f = frontOf(bl2, 8); BD_ROB.push({ id: "atm:bank", kind: "atm", name: "Baraut Bank ATM", x: f.x, z: f.z }); }
  }
  function bdRobSave() { const o = {}, now = Date.now(); for (const k in BDS.rob) if (BDS.rob[k] > now) o[k] = BDS.rob[k]; return o; }
  function bdRobNear() {
    const S = cur(); let best = null, bd = 2.5;
    for (const t of BD_ROB) { const d = Math.hypot(t.x - S.x, t.z - S.z); if (d < bd) { bd = d; best = t; } }
    return best;
  }
  function bdRobRoll() {
    const r = Math.random();
    if (r < 0.05) { BDS.wanted = Math.min(6, BDS.wanted + 1); BDS.evadeT = 0; toast("The clerk fought back", "Heat rises. Finish the job."); sfx("fail"); }
    else if (r < 0.525) toast("The clerk handed over the drawer", "No alarm raised");
    else { BDS.wanted = Math.min(6, BDS.wanted + 1); BDS.evadeT = 0; toast("The register tripped an alarm", "Cops called"); sfx("fail"); }
  }
  function bdDropCash(x, z, amount, name) {
    const g = new THREE.Group();
    for (let i = 0; i < 3; i++) { const b = bdBox(0.5, 0.14, 0.34, i === 1 ? "#2f8f52" : "#3fae6a", 0, 0.08 + i * 0.16, 0, false); b.rotation.y = i * 0.5; g.add(b); }
    g.position.set(x, 0, z); scene.add(g);
    BDS.drops.push({ x, z, amount, born: Date.now(), m: g, name: name || "" });
    toast("Cash on the ground", "\\u20b9" + amount.toLocaleString("en-IN") + " \\u00b7 walk over it. Gone in 150 s");
  }
  function bdSmash(t) {
    if (Date.now() < (BDS.rob[t.id] || 0)) { sfx("fail"); return; }
    if (!BDS.smash || BDS.smash.id !== t.id) { BDS.smash = { id: t.id, kind: t.kind, n: 0 }; if (t.kind === "reg") bdRobRoll(); }
    BDS.smash.n++; sfx("thud", 8);
    const need = t.kind === "atm" ? 50 : 3;
    if (BDS.smash.n >= need) {
      const lo = t.kind === "atm" ? 1000 : 350, hi = t.kind === "atm" ? 12000 : 650;
      const take = lo + Math.floor(Math.random() * (hi - lo + 1));
      bdDropCash(t.x, t.z, take, t.name);
      BDS.rob[t.id] = Date.now() + 2880e3; BDS.smash = null;
      if (t.kind === "atm") { BDS.wanted = 1 + Math.min(4, Math.max(0, Math.floor(((take - 1000) / 11000) * 5))); BDS.evadeT = 0; toast("The ATM gave up", "\\u20b9" + take.toLocaleString("en-IN") + " down. " + BDS.wanted + " star heat"); }
    }
  }
  const bdBox = (w, h, d, c, x, y, z, lit) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), lit ? new THREE.MeshLambertMaterial({ color: c }) : new THREE.MeshBasicMaterial({ color: c })); m.position.set(x, y, z); m.castShadow = !!lit; return m; };
  function bdRobMeshes() {
    for (const t of BD_ROB) {
      const g = new THREE.Group();
      if (t.kind === "atm") { g.add(bdBox(0.8, 1.4, 0.55, "#2a2f3a", 0, 0.7, 0, true)); g.add(bdBox(0.56, 0.42, 0.08, "#7fd0ff", 0, 1.0, 0.26, false)); }
      else { g.add(bdBox(1.3, 0.95, 0.75, "#6b5138", 0, 0.475, 0, true)); g.add(bdBox(0.42, 0.32, 0.4, "#d8c9a3", 0, 1.1, 0, true)); }
      g.position.set(t.x, 0, t.z); scene.add(g); t.m = g;
    }
  }
  let bdRobTxt = "";
  function bdRobTick(dt) {
    const S = cur();
    if (BDS.smash) { const t = BD_ROB.find((r) => r.id === BDS.smash.id); if (!t || Math.hypot(t.x - S.x, t.z - S.z) > 4) BDS.smash = null; }
    for (let i = BDS.drops.length - 1; i >= 0; i--) {
      const d = BDS.drops[i], age = (Date.now() - d.born) / 1000;
      if (age > 150) { scene.remove(d.m); BDS.drops.splice(i, 1); continue; }
      d.m.position.y = 0.25 + Math.sin(performance.now() * 0.004 + i) * 0.08; d.m.rotation.y += dt * 1.2;
      if (Math.hypot(d.x - S.x, d.z - S.z) < 2.5) { BDS.cash += d.amount; toast("+" + d.amount.toLocaleString("en-IN"), "Collected" + (d.name ? " \\u00b7 " + d.name : "")); sfx("cash"); scene.remove(d.m); BDS.drops.splice(i, 1); bdSave(); }
    }
    const el = $("x-rob"); if (!el) return;
    let best = null, bd = 6;
    if (MODE === "foot") for (const t of BD_ROB) { const d2 = Math.hypot(t.x - S.x, t.z - S.z); if (d2 < bd) { bd = d2; best = t; } }
    let txt = "";
    if (best) {
      const left = Math.max(0, (BDS.rob[best.id] || 0) - Date.now());
      if (left > 0) txt = "Cooled off \\u00b7 back in " + Math.ceil(left / 60000) + " min";
      else if (BDS.smash && BDS.smash.id === best.id) txt = (best.kind === "atm" ? "ATM " + BDS.smash.n + "/50" : "Register " + BDS.smash.n + "/3") + " \\u00b7 keep hitting X";
      else txt = best.kind === "atm" ? "Smash the ATM (X) \\u00b7 \\u20b91,000-12,000" : "Smash the register (X) \\u00b7 \\u20b9350-650";
    }
    if (txt !== bdRobTxt) { bdRobTxt = txt; el.textContent = txt; el.classList.toggle("x-on", !!txt); }
  }
  function bdMini(g, toM) {
    for (const t of BD_ROB) { const q = toM(t.x, t.z); if (q[0] < -10 || q[0] > 310 || q[1] < -10 || q[1] > 310) continue; g.fillStyle = t.kind === "atm" ? "#4fa0ff" : "#ffb238"; g.beginPath(); g.arc(q[0], q[1], 4.5, 0, TAU); g.fill(); }
    for (const d of BDS.drops) { const q = toM(d.x, d.z); g.fillStyle = "#6fd38a"; g.beginPath(); g.arc(q[0], q[1], 5, 0, TAU); g.fill(); g.strokeStyle = "#fff"; g.lineWidth = 1.5; g.stroke(); }
    for (const c of BDS.cops) { const q = toM(c.x, c.z); g.fillStyle = "#ff4a3a"; g.beginPath(); g.arc(q[0], q[1], 4, 0, TAU); g.fill(); }
  }
'''
ops = [
 ('hitCool: 0, bank: null, safe: null };',
  'hitCool: 0, bank: null, safe: null, rob: {}, drops: [], smash: null };'),
 ('    BDS.bank = { x: bf.x, z: bf.z, name: "Baraut Bank" };\n  }\n',
  '    BDS.bank = { x: bf.x, z: bf.z, name: "Baraut Bank" };\n  }\n' + BLOCK),
 ('''  function bdMelee() {
    if (MODE !== "foot" || BDS.hitCool > 0) return;
    let best = null, bdd = 1.35;''',
  '''  function bdMelee() {
    if (MODE !== "foot" || BDS.hitCool > 0) return;
    const rt = bdRobNear();
    if (rt) { BDS.hitCool = 0.42; bdSmash(rt); return; }
    let best = null, bdd = 1.35;'''),
 ('    if (BDS.hitCool > 0) BDS.hitCool -= dt;',
  '    if (BDS.hitCool > 0) BDS.hitCool -= dt;\n    bdRobTick(dt);'),
 ('heists: BDS.heists }));',
  'heists: BDS.heists, rob: bdRobSave() }));'),
 ('if (d.heists) BDS.heists = d.heists; } catch (e) {}',
  'if (d.heists) BDS.heists = d.heists; if (d.rob) BDS.rob = d.rob; } catch (e) {}'),
 ('    bdLoad();\n',
  '    bdLoad();\n    bdRobMeshes();\n'),
 ('''} else {
      h += "<p class='x-phone__sub'>Property pays ₹120 every 90 seconds. Buy near the building with B.</p>";''',
  '''} else if (BDS.tab === "heat") {
      h += "<p class='x-phone__sub'>Wanted: " + BDS.wanted + " of 6. Registers pay ₹350-650 in 3 hits. ATMs hold ₹1,000-12,000 in 50 hits. Heat drops when no cop sees you for 18 s past 130 m.</p>";
      BD_ROB.forEach((t) => {
        const left = Math.max(0, (BDS.rob[t.id] || 0) - Date.now());
        const st = left > 0 ? "Back in " + Math.ceil(left / 60000) + " min" : "Ready · " + (t.kind === "atm" ? "₹1,000-12,000" : "₹350-650");
        h += "<div class='x-phone__item'><b>" + t.name + "</b><span>" + (t.kind === "atm" ? "ATM" : "Register") + " · " + st + "</span></div>";
      });
    } else {
      h += "<p class='x-phone__sub'>Property pays about 1.3% of its price every 90 seconds. Buy near the building with B.</p>";'''),
 ('<button class="x-phone__tab" data-t="bank" type="button">Bank</button>',
  '<button class="x-phone__tab" data-t="bank" type="button">Bank</button>           <button class="x-phone__tab" data-t="heat" type="button">Heat</button>'),
 ('<div class="x-wanted" id="x-wanted"></div>',
  '<div class="x-wanted" id="x-wanted"></div>       <div class="x-rob" id="x-rob"></div>'),
 ('.x-wanted.x-on { opacity: 1; }',
  '.x-wanted.x-on { opacity: 1; }       .x-rob { position: absolute; left: 50%; bottom: 128px; transform: translateX(-50%); font: 600 15px "Geist Mono", monospace; color: #ffd9a0; background: rgba(24,16,9,0.72); backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px); border: 1px solid rgba(255,230,200,0.22); border-radius: 999px; padding: 8px 16px; opacity: 0; transition: opacity 0.2s; pointer-events: none; white-space: nowrap; }       .x-rob.x-on { opacity: 1; }'),
 ('LMS.forEach((l) => { const [x, y] = toM(l.x, l.z); if (x < -10 || x > 310 || y < -10 || y > 310) return; g.fillStyle = "#c58bff"; g.beginPath(); g.arc(x, y, 5, 0, TAU); g.fill(); });',
  'LMS.forEach((l) => { const [x, y] = toM(l.x, l.z); if (x < -10 || x > 310 || y < -10 || y > 310) return; g.fillStyle = "#c58bff"; g.beginPath(); g.arc(x, y, 5, 0, TAU); g.fill(); });\n    if (BDS.inited) bdMini(g, toM);'),
]
for old, new in ops:
    n = s.count(old)
    assert n == 1, 'expected exactly 1 occurrence of %r, found %d' % (old[:70], n)
    s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
print('BD robbery patch applied:', len(ops), 'ops, chars', len(s))
