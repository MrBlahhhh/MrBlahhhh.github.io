(() => {
  const page = document.querySelector('.pcn .it-catalog')?.closest('.pcn');
  if (!page) return;
  const catalog = page.querySelector('.it-catalog');
  const find = catalog.querySelector('input');
  const count = catalog.querySelector('output');
  const sections = [...catalog.querySelectorAll('details')];
  const parts = new Map();
  const key = s => s.toLowerCase().replace(/[\s-]/g, '').replace(/μ/g, 'µ');
  const rows = [...catalog.querySelectorAll('tbody tr')].map(row => {
    const refs = [...row.querySelectorAll('[data-ref]')].map(a => {
      parts.set(a.dataset.ref, a);
      return a.dataset.ref;
    });
    return {row, refs, text: key(row.textContent)};
  });
  let prior;
  function filter() {
    const q = key(find.value);
    const ref = find.value.trim().toUpperCase();
    if (q && !prior) prior = sections.map(s => s.open);
    let matches = 0;
    for (const {row, refs, text} of rows) {
      row.hidden = parts.has(ref) ? !refs.includes(ref) : !text.includes(q);
      if (!row.hidden) matches++;
    }
    sections.forEach((section, i) => {
      section.hidden = !section.querySelector('tbody tr:not([hidden])');
      if (q) section.open = !section.hidden;
      else if (prior) section.open = prior[i];
    });
    if (!q) prior = null;
    count.textContent = !q ? '' : matches === 0 ? 'No matches. Try a reference or a shorter part number.' :
      matches === 1 ? '1 matching row' : matches + ' matching rows';
  }
  function clear() {
    find.value = '';
    filter();
  }
  catalog.querySelector('.it-filter').hidden = false;
  find.addEventListener('input', filter);
  catalog.querySelector('#it-reset').addEventListener('click', () => {
    clear();
    find.focus();
  });
  function openList(hash) {
    const list = sections.find(d => '#' + d.id === hash);
    if (!list) return;
    clear();
    list.open = true;
    list.scrollIntoView({block: 'start'});
  }
  page.querySelectorAll('a[data-list]').forEach(a => {
    a.addEventListener('click', () => openList(a.hash));
  });

  const modal = page.querySelector('.it-viewer');
  if (!modal.showModal || !window.fetch || !Element.prototype.attachShadow) return;
  const pane = modal.querySelector('.it-pane');
  const surface = pane.firstElementChild;
  const canvas = surface.attachShadow({mode: 'open'});
  const title = modal.querySelector('strong');
  const message = modal.querySelector('.it-selection');
  const source = modal.querySelector('a');
  const copy = modal.querySelector('[data-action=copy]');
  const cache = new Map();
  let sheet, svg, selected, version = 0, zoom = 1, fitWidth = 0;

  function resize(width, x = .5, y = .5) {
    fitWidth = Math.min(pane.clientWidth, pane.clientHeight * 20 / 11);
    const w = Math.max(fitWidth, Math.min(8500, width));
    zoom = w / fitWidth;
    surface.style.width = w + 'px';
    surface.style.height = w * .55 + 'px';
    pane.scrollTo({left: w * x - pane.clientWidth / 2, top: w * .55 * y - pane.clientHeight / 2, behavior: 'instant'});
  }
  function magnify(amount) {
    const center = (scroll, client, size) => size > client ? (scroll + client / 2) / size : .5;
    resize(zoom * fitWidth * amount, center(pane.scrollLeft, pane.clientWidth, surface.offsetWidth),
      center(pane.scrollTop, pane.clientHeight, surface.offsetHeight));
  }
  function choose(ref, focus) {
    const target = ref && svg.querySelector('[data-ref="' + ref + '"]');
    svg.querySelector('.sel')?.classList.remove('sel');
    selected = target ? ref : '';
    copy.textContent = 'Copy link';
    if (!target) {
      message.textContent = sheet === 'sch-overview' ? 'Select a block to open its schematic.' :
        'Select a part to see its value. Zoom with + or − and drag to move the drawing.';
      return;
    }
    target.classList.add('sel');
    const cells = parts.get(ref).closest('tr').cells;
    message.textContent = [ref, ...[...cells[1].children].map(c => c.textContent),
        cells[2].firstChild.textContent].join(' · ');
    if (focus) {
      const box = target.getBBox();
      const point = svg.createSVGPoint();
      point.x = box.x + box.width / 2;
      point.y = box.y + box.height / 2;
      const p = point.matrixTransform(target.getCTM());
      const unit = Math.min(13, pane.clientWidth / (box.width + 6), pane.clientHeight / (box.height + 6));
      resize(svg.viewBox.baseVal.width * unit, p.x / surface.offsetWidth, p.y / surface.offsetHeight);
    }
  }
  async function openDrawing(id, ref) {
    const section = document.getElementById(id);
    const link = section?.querySelector('.it-open');
    if (!link) return;
    const ticket = ++version;
    sheet = id;
    selected = '';
    svg = null;
    canvas.replaceChildren();
    source.href = link.href;
    title.textContent = section.querySelector('h3')?.textContent || 'System map';
    message.textContent = 'Loading drawing…';
    if (!modal.open) modal.showModal();
    resize(0);
    try {
      if (!cache.has(id)) {
        const response = await fetch(link.href, {mode:'same-origin'});
        if (!response.ok) throw new Error('Missing drawing');
        const doc = new DOMParser().parseFromString(await response.text(), 'image/svg+xml');
        const root = doc.documentElement;
        if (root.localName !== 'svg' || root.querySelector('script, foreignObject, image, a')) throw new Error('Unexpected drawing');
        cache.set(id, root);
      }
      if (version !== ticket) return;
      svg = document.importNode(cache.get(id), true);
      svg.setAttribute('width','100%');
      svg.setAttribute('height','100%');
      const style = document.createElement('style');
      style.textContent = 'svg{display:block;user-select:none;cursor:grab} g[data-ref],g[data-sheet]{cursor:pointer} g[data-ref]:hover text,g[data-sheet]:hover text{fill:#ffdb51}';
      canvas.replaceChildren(style,svg);
      choose(ref, true);
    } catch {
      if (version === ticket) message.textContent = 'Couldn’t load the preview. Open the SVG above for the full drawing.';
    }
  }
  page.querySelectorAll('a.it-ref, a.it-open').forEach(link => {
    link.addEventListener('click', event => {
      if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey || event.button) return;
      event.preventDefault();
      const id = link.dataset.ref ? link.hash.slice(1) : link.closest('[id^="sch-"]').id;
      openDrawing(id, link.dataset.ref);
    });
  });
  let drag, moved;
  pane.addEventListener('pointerdown', e => {
    moved = false;
    if (e.pointerType === 'mouse' && e.button === 0 && e.target === surface) {
      drag = {x:e.clientX, y:e.clientY, left:pane.scrollLeft, top:pane.scrollTop};
    }
  });
  pane.addEventListener('pointermove', e => {
    if (!drag || !e.buttons) return;
    const dx = e.clientX - drag.x, dy = e.clientY - drag.y;
    if (Math.hypot(dx,dy) > 4) moved = true;
    if (moved) {
      pane.setPointerCapture(e.pointerId);
      pane.scrollLeft = drag.left - dx;
      pane.scrollTop = drag.top - dy;
    }
  });
  for (const type of ['pointerup','pointercancel','lostpointercapture']) pane.addEventListener(type, () => {drag = null;});
  canvas.addEventListener('click', e => {
    if (moved) return;
    const g = e.target.closest('[data-ref],[data-sheet]');
    if (g?.dataset.sheet) openDrawing('sch-' + g.dataset.sheet);
    else if (g && parts.has(g.dataset.ref)) choose(g.dataset.ref, false);
    else if (svg && zoom < 2) {
      const rect = svg.getBoundingClientRect();
      resize(sheet === 'sch-overview' ? 1200 : 3400, (e.clientX-rect.left)/rect.width, (e.clientY-rect.top)/rect.height);
    }
  });
  modal.addEventListener('click', async e => {
    const action = e.target.dataset.action;
    if (e.target === modal || action === 'close') modal.close();
    if (action === 'in') magnify(1.6);
    if (action === 'out') magnify(1/1.6);
    if (action === 'fit') resize(0);
    if (action === 'copy') {
      const url = new URL(location.href);
      url.hash = selected ? 'part-' + selected : sheet;
      try {
        await navigator.clipboard.writeText(url.href);
        copy.textContent = 'Copied';
      } catch { message.textContent = url.href; }
    }
  });
  modal.addEventListener('keydown', e => {
    if (e.key === '+' || e.key === '=') magnify(1.6);
    if (e.key === '-') magnify(1/1.6);
  });
  modal.addEventListener('close', () => {++version; svg = null; canvas.replaceChildren();});
  window.addEventListener('resize', () => {
    if (!modal.open || !svg) return;
    if (zoom <= 1.01) resize(0);
    else if (selected) choose(selected, true);
    else magnify(1);
  });
  function follow() {
    const hash = location.hash;
    if (hash.startsWith('#list-')) openList(hash);
    if (!hash.startsWith('#part-')) return;
    const ref = hash.slice(6).toUpperCase();
    const link = parts.get(ref);
    if (!link) return;
    document.getElementById(link.hash.slice(1)).scrollIntoView();
    openDrawing(link.hash.slice(1),ref);
  }
  window.addEventListener('hashchange',follow);
  follow();
})();
