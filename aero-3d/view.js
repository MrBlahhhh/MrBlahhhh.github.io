// The air view of the R53, F56 and 135i. Each car's page sets AERO first and then loads this file.
// AERO: name, speed, air (folder of KEY.json, KEY.bin and KEY-car.bin), mid (x of the mirror plane when half a car was solved),
// A link can pick the run and the view: ?case=KEY#wing.
// bright (how many of the kinds go through something), kinds, views, presets, runs() and start(). See car-aero/aero-view/README.md.
(async () => {
  const $ = id => document.getElementById(id), { kinds: KINDS, views: VIEWS, presets: PRESETS } = AERO, names = Object.keys(KINDS), bright = k => names.indexOf(k) < AERO.bright;
  document.body.innerHTML = `<div id="box"><p id="note" role="status">Loading the car&hellip;</p></div><div id="panel">
<div class="bar" id="top"><select id="run" aria-label="Run"></select></div><div id="about"><p id="text"></p><details id="nums"><summary>The numbers</summary><table id="table"></table></details></div>
<div class="bar"><div class="seg" id="view" role="group" aria-label="View"></div></div>
<div class="bar"><div class="seg" id="preset" role="group" aria-label="Air to show"></div><label><input type="checkbox" id="glass">See through the car</label><label><input type="checkbox" id="move" checked>Moving air</label></div>
<details id="more"><summary>What the colors mean</summary><div id="kinds"></div></details>
<p id="small">Drag to turn, scroll or pinch to zoom. Each line is colored by the first thing on this list that it goes through or touches. ${AERO.small || ''}</p></div>`;
  // The page around this view can say which run is picked, maybe before the list is here.
  let wanted, pick = k => { wanted = k; }; addEventListener('message', e => { if (e.origin === location.origin && e.data && e.data.type === AERO.message) pick(e.data.run); });
  let RUNS; try { RUNS = await AERO.runs(); } catch (e) { $('note').textContent = 'The list of runs didn\u2019t load. Try reloading the page.'; return; }
  const ask = new URLSearchParams(location.search).get('case') || location.hash.slice(1), inside = !!AERO.inside && AERO.inside();
  let run = RUNS.find(r => r.key === (wanted || ask)) || RUNS.find(r => r.key === AERO.first) || RUNS[0], view = 'car', glass = false, auto = false, moving = !matchMedia('(prefers-reduced-motion: reduce)').matches; const on = Object.fromEntries(names.map(k => [k, true])); $('move').checked = moving;
  $('top').hidden = $('about').hidden = inside; $('more').open = innerWidth > 600;
  const box = $('box'); let renderer;
  try { renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true }); } catch (e) { $('note').textContent = 'This view needs WebGL, and this browser has it turned off.'; return; }
  if (!window.DecompressionStream) { $('note').textContent = 'This view needs a newer browser.'; return; }
  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2)); box.prepend(renderer.domElement);
  const scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(30, 1, .05, 90), orbit = new THREE.OrbitControls(camera, renderer.domElement); orbit.enableDamping = true; orbit.dampingFactor = .1; orbit.maxDistance = 30; orbit.minDistance = .3;
  scene.add(new THREE.HemisphereLight(0xdfe9f5, 0x33465a, .85)); for (const [c, p, s] of [[0xffffff, [3, 4, 2], .7], [0x9fb6cc, [-3, 1, -2], .35], [0xbfd0e0, [2, -4, 2], .7]]) { const l = new THREE.DirectionalLight(c, s); l.position.set(...p); scene.add(l); }
  const now = { value: 0 }, loaded = {};
  // A small bright dash runs along every line at the speed of the air there.
  const VERTEX = 'attribute vec4 spot; varying float t; void main() { t = spot.w; gl_Position = projectionMatrix * modelViewMatrix * vec4(spot.xyz, 1.); }';
  const LINE = 'precision highp float; uniform vec3 colour; uniform float base, dash, now; varying float t; void main() { float f = fract((t - now) / .016); gl_FragColor = vec4(colour, f < .09 ? max(base, dash) : base); }';
  const get = async (url, how) => { const r = await fetch(url); if (!r.ok) throw Error(r.status); return r[how](); };
  const unzip = async url => { const r = await fetch(url); if (!r.ok) throw Error(r.status); return new Response(r.body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(); };
  // role: body turns to glass, part stays solid, core and inner only show through the glass.
  function mesh(group, at, ix, colour, name, role = 'part', mirror) {
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(at, 3)); g.setIndex(new THREE.BufferAttribute(ix, 1)); g.computeVertexNormals();
    const core = role === 'core', stuff = new THREE.MeshStandardMaterial({ color: colour, roughness: .65, side: THREE.DoubleSide, transparent: core, opacity: core ? .35 : 1, depthWrite: !core });
    for (const side of mirror ? [1, -1] : [1]) { const m = new THREE.Mesh(g, stuff); m.name = name; m.userData.role = role; m.scale.x = side; m.position.x = side < 0 ? 2 * AERO.mid : 0; group.add(m); }
  }
  // F56: the body is the same in every run and lives in its own file. body(run) names it, so a run can ask for another cut of it.
  const bodies = {};
  const bodyOf = r => { if (!AERO.body) return null; const k = AERO.bodyKey(r); if (!bodies[k]) { const g = new THREE.Group(); g.visible = false; scene.add(g); bodies[k] = AERO.body(k, get, (...a) => mesh(g, ...a)).then(() => g); bodies[k].catch(() => { delete bodies[k]; }); } return bodies[k]; };

  async function load(r) {
    const all = new THREE.Group(), sets = []; all.visible = false;
    const [head, air] = await Promise.all([get(AERO.air + r.key + '.json' + (AERO.v || ''), 'json'), unzip(AERO.air + r.key + '.bin' + (AERO.v || ''))]);
    if (head.parts) { const b = await unzip(AERO.air + r.key + '-car.bin' + (AERO.v || '')); for (const p of head.parts) mesh(all, Float32Array.from(new Int16Array(b, p.vOff, p.nV * 3), x => x / 5000), new Uint32Array(b, p.iOff, p.nI), p.color, p.name, p.role, AERO.mid != null); }
    const list = AERO.parts ? await AERO.parts(r, get, (...a) => mesh(all, ...a)) : [];
    const h = new DataView(air), n = h.getUint32(4, true), m = h.getUint32(8, true); if (h.getUint32(0, true) !== 0x31524941 || air.byteLength !== 12 + 3 * n + 9 * m) throw Error('air');
    const size = new Uint16Array(air, 12, n), kind = new Uint8Array(air, 12 + 2 * n, n), b = new Uint8Array(air, 12 + 3 * n), d = (axis, j) => (b[2 * axis * m + j] | b[(2 * axis + 1) * m + j] << 8) << 16 >> 16;
    const spot = new Float32Array(4 * m), pairs = head.kinds.map(() => []); let j = 0;
    for (let l = 0; l < n; l++) { const phase = Math.random(); let x = 0, y = 0, z = 0, t = 0; for (let i = 0; i < size[l]; i++, j++) { x += d(0, j); y += d(1, j); z += d(2, j); t += d(3, j) & 65535; spot[4 * j] = x / 5000; spot[4 * j + 1] = y / 5000; spot[4 * j + 2] = z / 5000; spot[4 * j + 3] = t / 60e4 + phase * .016; if (i) pairs[kind[l]].push(j - 1, j); } }
    const at = new THREE.BufferAttribute(spot, 4);
    head.kinds.forEach((k, i) => {
      if (!pairs[i].length) return; const g = new THREE.BufferGeometry(); g.setAttribute('spot', at); g.setIndex(new THREE.BufferAttribute(new Uint32Array(pairs[i]), 1));
      const s = new THREE.ShaderMaterial({ vertexShader: VERTEX, fragmentShader: LINE, transparent: true, depthWrite: false, uniforms: { colour: { value: new THREE.Color(KINDS[k][1]) }, base: { value: 1 }, dash: { value: 1 }, now } }), group = new THREE.Group();
      // Where half a car was simulated, draw the other half as its mirror image.
      for (const side of AERO.mid != null ? [1, -1] : [1]) { const o = new THREE.LineSegments(g, s); o.frustumCulled = false; o.renderOrder = bright(k) ? 3 : 2; o.scale.x = side; o.position.x = side < 0 ? 2 * AERO.mid : 0; group.add(o); }
      all.add(group); sets.push({ kind: k, group, s });
    });
    scene.add(all); const L = { all, sets, head, has: new Set(sets.map(s => s.kind)) }; L.info = AERO.info ? AERO.info(r, head, list) : { names: head.part ? { part: head.part } : {}, flow: r.flow || {} }; return L;
  }

  let turn = 0;
  async function look(first) {
    const mine = ++turn, r = run; $('run').value = r.key; for (const a of document.querySelectorAll('[data-link]')) a.href = a.dataset.link + r.key; label();
    if (!loaded[r.key]) { $('note').textContent = 'Loading\u2026'; loaded[r.key] = load(r); }
    let L, body; try { [L, body] = await Promise.all([loaded[r.key], bodyOf(r)]); } catch (e) { delete loaded[r.key]; if (mine === turn) $('note').textContent = 'The air didn\u2019t load. Pick the run again to retry.'; return; }
    if (mine !== turn) return;
    for (const old of Object.keys(loaded).filter(k => k !== r.key).slice(0, -2)) { const o = loaded[old]; delete loaded[old]; o.then(o => { scene.remove(o.all); o.all.traverse(m => { if (m.geometry) { m.geometry.dispose(); m.material.dispose(); } }); }).catch(() => {}); }
    for (const k in loaded) loaded[k].then(o => { o.all.visible = o === L; }).catch(() => {});
    for (const k in bodies) bodies[k].then(g => { g.visible = g === body; }).catch(() => {});
    if (first) { const s = AERO.start(r, L); view = s.view && VIEWS[s.view] ? s.view : 'car'; if (first === 'link' && VIEWS[location.hash.slice(1)]) { view = location.hash.slice(1); see(!!VIEWS[view][4]); } if (s.preset) for (const k of names) on[k] = PRESETS[s.preset][1].includes(k); if (names.some(k => on[k]) && !names.some(k => on[k] && L.has.has(k))) for (const k of names) on[k] = true; aim(); }
    label(L); const few = names.filter(k => on[k]).every(k => !['roof', 'side'].includes(k));
    for (const s of L.sets) { const u = s.s.uniforms, k = s.kind; s.group.visible = on[k]; u.base.value = bright(k) ? (few || L.head.fine.includes(k) ? .42 : .26) : ['roof', 'side'].includes(k) ? .035 : few ? .3 : .16; u.dash.value = moving ? (bright(k) ? (few || L.head.fine.includes(k) ? 1 : .75) : k === 'stalls' && few ? .8 : .35) : 0; }
    for (const g of [L.all, body]) if (g) for (const m of g.children) { const role = m.userData.role; if (role === 'core' || role === 'inner') m.visible = glass; else if (role === 'body') { m.material.transparent = glass; m.material.opacity = glass ? .16 : 1; m.material.depthWrite = !glass; m.material.needsUpdate = true; } }
    const shown = names.filter(k => on[k] && L.has.has(k)), fine = shown.filter(k => L.head.fine.includes(k)); $('note').textContent = !shown.length ? 'No air of this kind is picked. Tick a kind of air to show it.' : r.name + ' at ' + AERO.speed + '.' + (fine.length === shown.length ? ' Each line is 1 g/s of air.' : fine.length ? ' Lines around the car are 10 g/s of air each. Lines that go through it are 1 g/s.' : ' Each line is 10 g/s of air.');
    document.body.dataset.ready = r.key;
  }
  function label(L) {
    press('view', view); press('preset', Object.keys(PRESETS).find(p => names.every(k => on[k] === PRESETS[p][1].includes(k))) || '');
    for (const k of names) $('k-' + k).checked = on[k];
    $('text').textContent = run.text || ''; $('nums').hidden = !run.table; const T = $('table'); T.replaceChildren(); if (run.table) for (const [i, row] of [run.columns, ...run.table].entries()) { const tr = T.insertRow(); for (const x of row) { const c = document.createElement(i ? 'td' : 'th'); if (!i) c.scope = 'col'; c.textContent = x; tr.append(c); } }
    if (!L) return;
    for (const k of names) { const f = L.info.flow[k]; $('n-' + k).textContent = f ? f.toLocaleString('en-US') + ' g/s' : ''; $('t-' + k).textContent = L.info.names[k] || KINDS[k][0]; $('k-' + k).parentNode.hidden = !L.has.has(k); }
    for (const p in PRESETS) document.querySelector(`#preset [data-v=${p}]`).hidden = !PRESETS[p][1].some(k => L.has.has(k));
  }
  const press = (id, v) => document.querySelectorAll(`#${id} button`).forEach(b => b.setAttribute('aria-pressed', String(b.dataset.v === v)));
  const buttons = (id, items, pick) => items.forEach(([v, name]) => { const b = document.createElement('button'); b.type = 'button'; b.dataset.v = v; b.textContent = name; b.addEventListener('click', () => pick(v)); $(id).append(b); });
  function aim() { const [, to, way, wide] = VIEWS[view], t = new THREE.Vector3(...to), half = Math.tan(15 * Math.PI / 180); orbit.target.copy(t); camera.position.copy(t).addScaledVector(new THREE.Vector3(...way).normalize(), Math.max(wide / (2 * half * camera.aspect), .5 * wide / (2 * half))); orbit.update(); }
  function fit() { const w = box.clientWidth, h = box.clientHeight; if (!w || !h) return; renderer.setSize(w, h); const was = camera.aspect; camera.aspect = w / h; camera.updateProjectionMatrix(); if (Math.abs(was - camera.aspect) > .05) aim(); }
  const see = clear => { if (clear && !glass) auto = glass = true; else if (!clear && auto) auto = glass = false; $('glass').checked = glass; };
  pick = key => { const r = RUNS.find(r => r.key === key); if (!r || r === run && turn) return; run = r; if (!inside) history.replaceState(null, '', '?case=' + key); if (parent !== window) parent.postMessage({ type: 'airflow-view', url: location.href }, location.origin); look(true); };
  const groups = {}; for (const r of RUNS) { const o = new Option(r.name, r.key); if (!r.group) $('run').add(o); else { if (!groups[r.group]) { groups[r.group] = document.createElement('optgroup'); groups[r.group].label = r.group; $('run').append(groups[r.group]); } groups[r.group].append(o); } } $('run').addEventListener('change', e => pick(e.target.value));
  buttons('view', Object.entries(VIEWS).map(([k, v]) => [k, v[0]]), v => { view = v; see(!!VIEWS[v][4]); aim(); look(); }); buttons('preset', Object.entries(PRESETS).map(([k, v]) => [k, v[0]]), v => { for (const k of names) on[k] = PRESETS[v][1].includes(k); see(v === 'cooling'); look(); });
  for (const [k, [name, colour]] of Object.entries(KINDS)) { const l = document.createElement('label'), c = document.createElement('input'), i = document.createElement('i'), s = document.createElement('span'), n = document.createElement('b'); c.type = 'checkbox'; c.id = 'k-' + k; n.id = 'n-' + k; s.id = 't-' + k; s.textContent = name; i.style.background = colour; c.addEventListener('change', () => { on[k] = c.checked; look(); }); l.append(c, i, s, n); $('kinds').append(l); }
  $('glass').addEventListener('change', e => { glass = e.target.checked; auto = false; look(); }); $('move').addEventListener('change', e => { moving = e.target.checked; look(); });
  new ResizeObserver(fit).observe(box); fit(); aim(); if (!turn) look('link');
  let last = performance.now(); (function frame(t) { const dt = Math.min(.1, Math.max(0, t - last) / 1000); last = t; if (moving) now.value = (now.value + dt / 60) % .016; orbit.update(); renderer.render(scene, camera); requestAnimationFrame(frame); })(last);
})();
