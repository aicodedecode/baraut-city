  // ================= BD LAYER: phone jobs, wanted cops, cash, property =================
  const BDS = { inited: false, cash: 0, wanted: 0, cops: [], job: null, t: null, jobTitle: "", evadeT: 0, bustT: 0, sirenT: 0, hi: false, incT: 0, saveT: 0, heistCool: 0, heists: 0, offers: [], tab: "jobs", hitCool: 0, bank: null, safe: null };
  const BD_PROPS = [];
  { const PR = { hospital: 9000, college: 7000, station: 6000, busstand: 4500, market: 8000, temple: 3000, fuel: 5000, jain_temple: 3000 };
    LMS.forEach((l) => { const pr = PR[l.kind]; if (pr && BD_PROPS.length < 6) { const f = frontOf(l, 4); BD_PROPS.push({ name: l.name.replace(/ \(.*\)/, ""), x: f.x, z: f.z, price: pr, own: false }); } });
    if (!BD_PROPS.length) BD_PROPS.push({ name: "Baraut Main Market", x: TOWN.x, z: TOWN.z, price: 5000, own: false });
    const bl = LMS.find((l) => l.kind === "busstand") || LMS.find((l) => l.kind === "market") || LMS[0];
    const bf = bl ? frontOf(bl, 5) : { x: TOWN.x, z: TOWN.z };
    BDS.bank = { x: bf.x, z: bf.z, name: "Baraut Bank" };
  }
  function bdSave() { try { localStorage.setItem("baraut_city_v1", JSON.stringify({ cash: Math.round(BDS.cash), props: BD_PROPS.map((p, i) => (p.own ? i : -1)).filter((i) => i >= 0), heists: BDS.heists })); } catch (e) {} }
  function bdLoad() { try { const d = JSON.parse(localStorage.getItem("baraut_city_v1") || "{}"); if (d.cash) BDS.cash = d.cash; (d.props || []).forEach((i) => { if (BD_PROPS[i]) BD_PROPS[i].own = true; }); if (d.heists) BDS.heists = d.heists; } catch (e) {} }
  function bdCopMesh() {
    let g;
    if (HAS_GLB && GLB["vehicle-truck-red"]) {
      g = new THREE.Group();
      const c = prepShadows(GLB["vehicle-truck-red"].scene.clone(true));
      c.traverse((o) => { if (o.isMesh) { o.material = new THREE.MeshLambertMaterial({ color: "#20336e" }); o.frustumCulled = false; } });
      fitModel(c, 4.2, "z"); g.add(c);
    } else {
      g = new THREE.Mesh(mergeParts([B(2.0, 1.1, 4.2, "#20336e", 0, 0.75, 0), B(1.6, 0.6, 2.0, "#e8ecf4", 0, 1.55, -0.2), WHEEL(-0.95, 0.32, 1.3, 0.32), WHEEL(0.95, 0.32, 1.3, 0.32), WHEEL(-0.95, 0.32, -1.3, 0.32), WHEEL(0.95, 0.32, -1.3, 0.32)]), VMAT);
      g.castShadow = true;
    }
    const bl = new THREE.Mesh(new THREE.BoxGeometry(0.34, 0.14, 0.3), new THREE.MeshBasicMaterial({ color: "#ff2d2d" })); bl.position.set(-0.22, 1.7, -0.3);
    const br = new THREE.Mesh(new THREE.BoxGeometry(0.34, 0.14, 0.3), new THREE.MeshBasicMaterial({ color: "#2d6bff" })); br.position.set(0.22, 1.7, -0.3);
    g.add(bl); g.add(br);
    return { g, bl, br };
  }
  function bdSetCops(n) {
    while (BDS.cops.length < n) {
      const a = Math.random() * Math.PI * 2, d = rr(90, 150);
      const rp = nearestRoadPoint(P.x + Math.sin(a) * d, P.z + Math.cos(a) * d, ["tru", "sec", "ter", "res"]) || { x: P.x + Math.sin(a) * d, z: P.z + Math.cos(a) * d };
      const c = bdCopMesh(); c.g.position.set(rp.x, 0, rp.z); scene.add(c.g);
      BDS.cops.push({ m: c.g, bl: c.bl, br: c.br, x: rp.x, z: rp.z, h: 0, v: 0 });
    }
    while (BDS.cops.length > n) { const c = BDS.cops.pop(); scene.remove(c.m); }
  }
  function bdKnock(p, veh) {
    if (p.knock > 0) return;
    p.knock = 6; p.dodge = 0; sfx("thud", 8);
    BDS.cash += veh ? 25 : 15;
    if (BDS.wanted < 3) BDS.wanted++;
    BDS.evadeT = 0;
    if (veh) BDS.hitCool = 1.2;
  }
  function bdMelee() {
    if (MODE !== "foot" || BDS.hitCool > 0) return;
    let best = null, bdd = 2.0;
    for (const p of PEDS) { const d = Math.hypot(p.mesh.position.x - C.x, p.mesh.position.z - C.z); if (d < bdd) { bdd = d; best = p; } }
    if (!best) return;
    BDS.hitCool = 0.8; bdKnock(best, false);
  }
  function bdBusted() {
    const fine = Math.min(Math.round(BDS.cash), 150 * Math.max(1, BDS.wanted));
    BDS.cash -= fine; BDS.wanted = 0; BDS.bustT = 0; bdSetCops(0);
    if (BDS.job) { BDS.job = null; BDS.t = null; G.jobState = "pickup"; pickTarget(); }
    bdSave(); spawnAll();
    toast("Busted", fine > 0 ? "Fine paid: ₹" + fine.toLocaleString("en-IN") : "They shook you down. Wallet empty.");
    sfx("fail");
  }
  function bdOffers() {
    const o = [];
    for (let i = 0; i < 2; i++) {
      const p = PICKUPS[Math.floor(Math.random() * PICKUPS.length)], dr = DROPS[Math.floor(Math.random() * DROPS.length)];
      if (!p || !dr) continue;
      const dist = Math.hypot(dr.x - p.x, dr.z - p.z), pay = 120 + Math.round(dist * 0.18);
      o.push({ type: "delivery", pick: p, drop: dr, pay, title: p.what + " to " + dr.name, sub: "₹" + pay.toLocaleString("en-IN") + " · " + Math.round(dist) + " m" });
    }
    if (BDS.heistCool <= 0) o.push({ type: "heist", pay: 1200, title: "Baraut Bank job", sub: "₹1,200 · grab the cash, lose the cops, reach the safehouse" });
    return o;
  }
  function bdEndJob() { BDS.job = null; BDS.t = null; G.jobState = "pickup"; pickTarget(); }
  function bdPhone(open) { const el = $("x-phone"); if (!el) return; el.hidden = typeof open === "boolean" ? !open : !el.hidden; if (!el.hidden) bdRenderPhone(); }
  function bdRenderPhone() {
    const body = $("x-phonebody"); if (!body) return;
    document.querySelectorAll(".x-phone__tab").forEach((t) => t.classList.toggle("x-on", t.dataset.t === BDS.tab));
    let h = "";
    if (BDS.tab === "jobs") {
      if (BDS.job) h += "<div class='x-phone__item'><b>Active: " + BDS.jobTitle + "</b><span>Follow the marker. P closes the phone.</span></div>";
      BDS.offers = bdOffers();
      if (!BDS.offers.length) h += "<p class='x-phone__sub'>No work right now. The bank is cooling off.</p>";
      BDS.offers.forEach((o, i) => { h += "<div class='x-phone__item'><b>" + o.title + "</b><span>" + o.sub + "</span>" + (BDS.job ? "" : "<button class='x-phone__btn' data-acc='" + i + "'>Take it</button>") + "</div>"; });
    } else {
      h += "<p class='x-phone__sub'>Property pays ₹120 every 90 seconds. Buy near the building with B.</p>";
      BD_PROPS.forEach((p, i) => { h += "<div class='x-phone__item'><b>" + p.name + "</b><span>" + (p.own ? "Owned · earning" : "₹" + p.price.toLocaleString("en-IN")) + "</span>" + (p.own ? "" : "<button class='x-phone__btn' data-buy='" + i + "'>Buy</button>") + "</div>"; });
      h += "<p class='x-phone__sub'>Heists done: " + BDS.heists + " · Cash: ₹" + Math.round(BDS.cash).toLocaleString("en-IN") + "</p>";
    }
    body.innerHTML = h;
    body.querySelectorAll("[data-acc]").forEach((b) => b.addEventListener("click", () => bdAccept(+b.dataset.acc)));
    body.querySelectorAll("[data-buy]").forEach((b) => b.addEventListener("click", () => bdBuy(+b.dataset.buy)));
  }
  function bdAccept(i) {
    const o = BDS.offers[i]; if (!o || BDS.job) return;
    if (o.type === "delivery") { BDS.job = { type: "delivery", stage: "pick", pick: o.pick, drop: o.drop, pay: o.pay }; BDS.t = o.pick; G.jobState = "pickup"; BDS.jobTitle = "Pick up " + o.pick.what; setTarget(o.pick); toast("Job taken", "Pick up the " + o.pick.what + " at " + o.pick.name); }
    else { BDS.job = { type: "heist", stage: "go", drop: BDS.safe, pay: o.pay }; BDS.t = BDS.bank; G.jobState = "pickup"; BDS.jobTitle = "Get to the Baraut Bank"; setTarget(BDS.bank); toast("The Baraut Bank job", "Walk in, grab the cash, and get out"); }
    bdPhone(false); sfx("ding");
  }
  function bdBuy(i) {
    const p = BD_PROPS[i]; if (!p || p.own) return;
    if (BDS.cash < p.price) { toast("Short on cash", "₹" + Math.max(0, p.price - Math.round(BDS.cash)).toLocaleString("en-IN") + " more needed"); sfx("fail"); return; }
    BDS.cash -= p.price; p.own = true; bdSave(); bdRenderPhone(); toast("Bought: " + p.name, "Pays ₹120 every 90 seconds"); sfx("cash");
  }
  function bdNearBuy() {
    const S = cur(); let best = -1, bdd = 16;
    BD_PROPS.forEach((p, i) => { const d = Math.hypot(p.x - S.x, p.z - S.z); if (d < bdd) { bdd = d; best = i; } });
    if (best < 0) { toast("No property here", "Open the phone (P) for the bank"); return; }
    if (BD_PROPS[best].own) { toast(BD_PROPS[best].name, "Yours · paying ₹120 / 90 s"); return; }
    bdBuy(best);
  }
  function bdInit() {
    if (BDS.inited) return;
    BDS.inited = true;
    bdLoad();
    BDS.safe = { x: P.x, z: P.z, name: "Safehouse" };
    const pb = $("x-phonebtn"); if (pb) pb.addEventListener("click", () => { initAudio(); bdPhone(); });
    const pc = $("x-phoneclose"); if (pc) pc.addEventListener("click", () => bdPhone(false));
    document.querySelectorAll(".x-phone__tab").forEach((t) => t.addEventListener("click", () => { BDS.tab = t.dataset.t; bdRenderPhone(); }));
    addEventListener("keydown", (e) => {
      if (e.repeat) return;
      if (e.code === "KeyP") { e.preventDefault(); bdPhone(); }
      if (e.code === "KeyB" && G.running) bdNearBuy();
      if (e.code === "KeyX") K.hit = true;
    });
    addEventListener("keyup", (e) => { if (e.code === "KeyX") K.hit = false; });
    setTimeout(() => { if (G.running) toast("The phone is live", "P opens it. The Baraut Bank job pays ₹1,200."); }, 3600);
  }
  function bdStep(dt) {
    if (!BDS.inited) return;
    const S = cur(), spd = MODE === "foot" ? Math.abs(C.v) : Math.abs(P.v);
    BDS.incT += dt;
    if (BDS.incT > 90) { BDS.incT = 0; let n = 0; BD_PROPS.forEach((p) => { if (p.own) n++; }); if (n) { BDS.cash += 120 * n; bdSave(); } }
    if (BDS.heistCool > 0) BDS.heistCool -= dt;
    if (BDS.hitCool > 0) BDS.hitCool -= dt;
    if (BDS.job && (!TARGET || TARGET !== BDS.t)) setTarget(BDS.t);
    if (BDS.job) {
      const d = Math.hypot(BDS.t.x - S.x, BDS.t.z - S.z);
      if (d < 9) {
        if (BDS.job.type === "delivery") {
          if (BDS.job.stage === "pick") { BDS.job.stage = "drop"; BDS.jobTitle = "Deliver to " + BDS.job.drop.name; G.jobState = "drop"; BDS.t = BDS.job.drop; setTarget(BDS.t); toast("Picked up: " + BDS.job.pick.what, "Deliver to " + BDS.job.drop.name); sfx("ding"); }
          else { BDS.cash += BDS.job.pay; toast("+" + BDS.job.pay.toLocaleString("en-IN"), "Delivery complete"); sfx("cash"); bdEndJob(); bdSave(); }
        } else if (BDS.job.stage === "go") {
          BDS.job.stage = "flee"; BDS.jobTitle = "Lose the cops, reach the safehouse"; G.jobState = "drop"; BDS.t = BDS.job.drop; setTarget(BDS.t);
          BDS.wanted = 2; BDS.evadeT = 0; toast("Cash grabbed", "Lose the cops and get to the safehouse"); sfx("fail");
        } else {
          BDS.cash += BDS.job.pay; BDS.heists++; BDS.heistCool = 150; BDS.wanted = 0; bdSetCops(0);
          toast("+" + BDS.job.pay.toLocaleString("en-IN"), "The fence took the cash. Heat gone."); sfx("cash"); bdEndJob(); bdSave();
        }
      }
    }
    if (MODE === "foot" && K.hit) { K.hit = false; bdMelee(); }
    if (BDS.hitCool <= 0 && MODE !== "foot" && Math.abs(P.v) > 5) {
      for (const p of PEDS) { const pd = Math.hypot(p.mesh.position.x - S.x, p.mesh.position.z - S.z); if (pd < 1.7) { bdKnock(p, true); break; } }
    }
    for (const p of PEDS) { if (p.knock > 0) { p.knock -= dt; p.mesh.rotation.z = 1.45; p.mesh.position.y = 0.12; if (p.knock <= 0) p.mesh.rotation.z = 0; } }
    if (BDS.wanted > 0) {
      bdSetCops(Math.min(BDS.wanted, 3));
      let nd = 1e9;
      for (const c of BDS.cops) {
        const dx = S.x - c.x, dz = S.z - c.z, d = Math.hypot(dx, dz) || 0.01;
        const want = Math.atan2(dx, dz), dh = Math.atan2(Math.sin(want - c.h), Math.cos(want - c.h));
        c.h += clamp(dh, -2.0 * dt, 2.0 * dt);
        let top = 9.5 + BDS.wanted * 2.2; if (Math.abs(dh) > 0.8) top = Math.min(top, 6);
        c.v += clamp(top - c.v, -12 * dt, 4.5 * dt);
        c.x += Math.sin(c.h) * c.v * dt; c.z += Math.cos(c.h) * c.v * dt;
        c.m.position.set(c.x, 0, c.z); c.m.rotation.y = c.h;
        nd = Math.min(nd, d);
      }
      const on = Math.sin(performance.now() * 0.012) > 0;
      for (const c of BDS.cops) { c.bl.material.color.set(on ? "#ff2d2d" : "#3a0d0d"); c.br.material.color.set(on ? "#2d6bff" : "#0d1a3a"); }
      if (nd > 130) { BDS.evadeT += dt; if (BDS.evadeT > 18) { BDS.wanted = 0; BDS.evadeT = 0; bdSetCops(0); if (!(BDS.job && BDS.job.type === "heist" && BDS.job.stage === "flee")) toast("Lost the cops", "Heat cleared"); } } else BDS.evadeT = 0;
      if (nd < 3.4 && spd < 2.6) { BDS.bustT += dt; if (BDS.bustT > 1.6) bdBusted(); } else BDS.bustT = 0;
      BDS.sirenT -= dt; if (BDS.sirenT <= 0 && nd < 180) { BDS.sirenT = 0.62; tone(BDS.hi ? 880 : 660, BDS.hi ? 660 : 880, 0.3, "square", 0.07); BDS.hi = !BDS.hi; }
    } else if (BDS.cops.length) bdSetCops(0);
    BDS.saveT += dt; if (BDS.saveT > 6) { BDS.saveT = 0; bdSave(); }
  }