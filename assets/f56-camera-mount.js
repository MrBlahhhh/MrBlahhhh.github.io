(() => {
  'use strict';
  const root = document.querySelector('.fcm');
  if (!root) return;
  const el = key => root.querySelector('#fcm-' + key);
  const path = '/assets/images/f56-camera-mount/';
  // These are selected evaluations in chronological order. The original is outside the search.
  // Title, detail, evaluation, upper and lower nominal widths in mm, extracted volume reduction in %.
  const frames = [
    ["Original arm", "The uncut walls connect the windshield pad to the three tabs. This is my reference for volume.", "Reference", 0, 0, 0.0],
    ["My starting shape", "I started with two Xs per wall. The solver could move them and resize the rails and braces.", "Pass 1 · Evaluation 1 of 14", 3.05, 3.1, 13.64],
    ["More material up top", "The lower braces start higher on the arm. The upper diagonals are getting wider as the rails narrow.", "Pass 1 · Evaluation 7 of 14", 3.8, 2.87, 15.3],
    ["The top diamond shrinks", "The upper X fills in. The lower X gets a little thicker too, even as the rails slim down.", "Pass 1 · Evaluation 9 of 14", 4.24, 3.19, 15.22],
    ["First pass · Wider X", "The upper braces have grown from 3.05 to 4.50 mm. This is where I stopped the first pass.", "Pass 1 · Evaluation 14 of 14", 4.5, 3.36, 15.36],
    ["A little more flex", "I started again from the wider X and raised the travel limit. The rails narrow first.", "Pass 2 · Evaluation 3 of 15", 4.35, 3.16, 16.2],
    ["The lower X opens up", "Both braces get thinner. The lower one loses about half a millimeter in this step.", "Pass 2 · Evaluation 4 of 15", 3.94, 2.64, 17.32],
    ["The first limit", "The lower braces reach 2.40 mm. I set that as the minimum width for both sets of diagonals.", "Pass 2 · Evaluation 5 of 15", 3.65, 2.4, 17.98],
    ["The upper X follows", "The upper opening gets larger. The crossing between the two Xs moves up a little.", "Pass 2 · Evaluation 7 of 15", 2.88, 2.4, 18.88],
    ["Both at the minimum", "Both sets of braces reach 2.40 mm. The solver can still move where they meet.", "Pass 2 · Evaluation 8 of 15", 2.4, 2.4, 19.48],
    ["The arm I chose", "The two Xs meet 40.50 mm above the print bed. Both sets of diagonals stay at 2.40 mm.", "Pass 2 · Evaluation 15 of 15", 2.4, 2.4, 19.46]
  ];
  const pictures = frames.map((_, i) => {
    const img = new Image();
    img.src = path + 'step-' + String(i).padStart(2, '0') + '.webp';
    return img;
  });
  const jumps = root.querySelectorAll('[data-frame]');
  const meters = root.querySelectorAll('.fcm-meter i');
  const slider = el('step');
  let at = frames.length - 1;
  let timer = null;
  function show(i) {
    at = Math.max(0, Math.min(i, frames.length - 1));
    const [title, description, label, upper, lower, removed] = frames[at];
    el('frame').src = pictures[at].src;
    el('frame').alt = title + '. ' + description;
    el('title').textContent = title;
    el('count').textContent = label;
    el('description').textContent = description;
    el('saving').textContent = at ? removed.toFixed(2) + '%' : '0%';
    [upper, lower].forEach((width, idx) => {
      el(idx ? 'lower' : 'upper').textContent = width ? width.toFixed(2) + ' mm' : 'None';
      meters[idx].style.width = width * 20 + '%';
    });
    slider.value = String(at);
    slider.setAttribute('aria-valuetext', label + '. ' + title);
    el('prev').disabled = !at;
    el('next').disabled = at === frames.length - 1;
    jumps.forEach(btn => btn.setAttribute('aria-pressed', +btn.dataset.frame === at));
  }
  function stop() {
    clearTimeout(timer);
    timer = null;
    el('play').textContent = '▶ Play';
  }
  function go(i) { stop(); show(i); }
  function advance() {
    if (at === frames.length - 1) { stop(); return; }
    timer = setTimeout(() => {
      if (pictures[at + 1].complete) show(at + 1);
      advance();
    }, [0, 1, 4, 7, 9].includes(at) ? 2400 : 1600);
  }
  el('play').onclick = () => {
    if (timer !== null) { stop(); return; }
    if (at === frames.length - 1) show(0);
    el('play').textContent = 'Ⅱ Pause';
    advance();
  };
  el('prev').onclick = () => go(at - 1);
  el('next').onclick = () => go(at + 1);
  jumps.forEach(btn => { btn.onclick = () => go(+btn.dataset.frame); });
  slider.oninput = () => go(+slider.value);
  document.addEventListener('visibilitychange', () => { if (document.hidden) stop(); });
  show(1);
  root.querySelector('.fcm-controls').hidden = false;

  // Display-only meshes. Coordinates are in the print frame, at 256 units per mm.
  // The holder has been moved from the print bed to the neutral CAD pose.
  const canvas = el('assembly');
  const aim = el('angle');
  function mount(buffer) {
    let offset = 0;
    const parts = [[45, 170, 185], [255, 132, 57]].map(color => {
      const [nv, nf] = new Uint32Array(buffer, offset, 2);
      offset += 8;
      const xyz = Float32Array.from(new Int16Array(buffer, offset, nv * 3), x => x / 256);
      offset += nv * 6;
      const tris = new Uint16Array(buffer, offset, nf * 3);
      offset += nf * 6;
      return {xyz, tris, color, q: new Float32Array(xyz.length)};
    });
    if (offset !== buffer.byteLength) return;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;
    const rad = Math.PI / 180;
    let yaw = 126 * rad, pitch = 18 * rad, drag = null, pending = false;
    let depth, frame;
    function draw() {
      pending = false;
      const dpr = drag ? 1 : Math.min(2, window.devicePixelRatio || 1);
      const w = Math.round(canvas.clientWidth * dpr), h = Math.round(canvas.clientHeight * dpr);
      if (!w || !h) return;
      if (!frame || w !== canvas.width || h !== canvas.height) {
        canvas.width = w;
        canvas.height = h;
        depth = new Float32Array(w * h);
        frame = ctx.createImageData(w, h);
      }
      depth.fill(-Infinity);
      const pixels = frame.data;
      pixels.fill(0);
      const cy = Math.cos(yaw), sy = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch);
      const ca = Math.cos(+aim.value * rad), sa = Math.sin(+aim.value * rad);
      let left = Infinity, right = -Infinity, top = Infinity, bottom = -Infinity;
      parts.forEach(({xyz, q}, index) => {
        for (let i = 0; i < xyz.length; i += 3) {
          let x = xyz[i], y = xyz[i+1], z = xyz[i+2];
          if (index) {
            // Pivot about the M5 bore (31.25, y, 68), parallel to the print Y axis.
            const u = x - 31.25, v = z - 68;
            x = 31.25 + u * ca + v * sa;
            z = 68 - u * sa + v * ca;
          }
          const d = sy*x - cy*y;
          const a = q[i] = cy*x + sy*y;
          const b = q[i+1] = sp*d - cp*z;
          q[i+2] = cp*d + sp*z;
          left = Math.min(left, a); right = Math.max(right, a);
          top = Math.min(top, b); bottom = Math.max(bottom, b);
        }
      });
      const scale = .88 * Math.min(w / (right - left), h / (bottom - top));
      for (const {q, tris, color} of parts) {
        for (let i = 0; i < q.length; i += 3) {
          q[i] = (q[i] - (left + right) / 2) * scale + w / 2;
          q[i+1] = (q[i+1] - (top + bottom) / 2) * scale + h / 2;
          q[i+2] *= scale;
        }
        // Orthographic rasterization, one common depth buffer for both pieces.
        for (let i = 0; i < tris.length; i += 3) {
          const a = tris[i]*3, b = tris[i+1]*3, c = tris[i+2]*3;
          const x = q[a], y = q[a+1], z = q[a+2];
          const bx = q[b]-x, by = q[b+1]-y, bz = q[b+2]-z;
          const cx = q[c]-x, cy = q[c+1]-y, cz = q[c+2]-z;
          const det = bx*cy - by*cx;
          if (det >= -1e-6) continue;
          const nx = bz*cy - by*cz, ny = bx*cz - bz*cx, nz = -det;
          const inv = 1 / Math.hypot(nx, ny, nz);
          const light = .36 + .56*Math.max(0, (-.45*nx-.64*ny+.62*nz)*inv) + .18*nz*inv;
          const spec = 50*Math.max(0, (-.22*nx-.36*ny+.9*nz)*inv)**18;
          const r = color[0]*light+spec, g = color[1]*light+spec, blue = color[2]*light+spec;
          const x0 = Math.ceil(x+Math.min(0,bx,cx)), x1 = Math.floor(x+Math.max(0,bx,cx));
          const y0 = Math.ceil(y+Math.min(0,by,cy)), y1 = Math.floor(y+Math.max(0,by,cy));
          for (let j=y0; j<=y1; ++j) for (let k=x0; k<=x1; ++k) {
            const s = ((k-x)*cy-(j-y)*cx) / det;
            const t = ((j-y)*bx-(k-x)*by) / det;
            if (s < 0 || t < 0 || s+t > 1) continue;
            const id = j*w+k, distance = z+s*bz+t*cz;
            if (depth[id] >= distance) continue;
            depth[id] = distance;
            pixels[4*id] = r; pixels[4*id+1] = g; pixels[4*id+2] = blue; pixels[4*id+3] = 255;
          }
        }
      }
      ctx.putImageData(frame, 0, 0);
    }
    function refresh() {
      el('degrees').textContent = aim.value + '°';
      if (!pending) { pending = true; requestAnimationFrame(draw); }
    }
    canvas.onpointerdown = e => {
      if (e.button !== 0) return;
      canvas.setPointerCapture(e.pointerId);
      drag = [e.clientX, e.clientY];
    };
    canvas.onpointermove = e => {
      if (!drag) return;
      yaw -= .012 * (e.clientX-drag[0]);
      pitch += .012 * (e.clientY-drag[1]);
      drag = [e.clientX, e.clientY];
      refresh();
    };
    canvas.onlostpointercapture = () => { drag = null; refresh(); };
    canvas.onkeydown = e => {
      if (!e.key.startsWith('Arrow')) return;
      e.preventDefault();
      yaw += .14 * ((e.key === 'ArrowLeft') - (e.key === 'ArrowRight'));
      pitch += .14 * ((e.key === 'ArrowDown') - (e.key === 'ArrowUp'));
      refresh();
    };
    aim.oninput = refresh;
    el('reset').onclick = () => { yaw = 126*rad; pitch = 18*rad; aim.value = '0'; refresh(); };
    root.querySelector('.fcm-model img').hidden = true;
    canvas.hidden = false;
    root.querySelector('.fcm-aim').hidden = false;
    el('rotate').hidden = false;
    new ResizeObserver(refresh).observe(canvas);
    refresh();
  }
  fetch(path + 'assembly.bin').then(r => {
    if (!r.ok) throw Error('Model unavailable');
    return r.arrayBuffer();
  }).then(mount).catch(() => { /* Keep the full-resolution assembly render. */ });
})();
