'use strict';
const $ = id => document.getElementById(id);
const scene = $('scene');
const map = $('map');
const turn = $('turn');
const frames = Number(turn.max) + 1;
const labels = {body:'Body pressure', under:'Underfloor pressure', top:'Roof pressure', speed:'Air speed through the center of the car'};
let runs = [], run, unit = 'lb';
let view = 'body';
let drag;

if (window !== window.parent) {
  document.body.classList.add('embedded');
  new ResizeObserver(() => {
    parent.postMessage({type:'f56-height', height:document.body.offsetHeight}, location.origin);
  }).observe(document.body);
}

function buttons(key, callback) {
  const group = document.querySelectorAll('[data-' + key + ']');
  for (const button of group) {
    button.onclick = () => {
      for (const b of group) b.setAttribute('aria-pressed', b === button);
      callback(button.dataset[key]);
    };
  }
}

function showMap() {
  const body = view === 'body';
  const angle = 'View ' + (turn.valueAsNumber + 1) + ' of ' + frames;
  turn.setAttribute('aria-valuetext', angle);
  map.alt = (run ? run.name + ' · ' : '') + labels[view] + (body ? ', ' + angle : ', nose to the left');
  $('problem').hidden = true;
  if (run) map.src = run.maps + run.key + '-' + (body ? turn.value : view) + '.webp';
}
map.onerror = () => { $('problem').hidden = false; };
if (map.complete && !map.naturalWidth) $('problem').hidden = false;

buttons('view', value => {
  view = value;
  const speed = view === 'speed';
  $('legend').classList.toggle('speed',speed);
  $('quantity').textContent = speed ? 'Air speed · mph' : 'Pressure · Pa';
  const ticks = speed ? [0,30,60,90,120] : ['−600','−300','0','+300','+600'];
  ticks.forEach((value,i) => { $('ticks').children[i].textContent = value; });
  scene.classList.toggle('turning', view === 'body');
  document.querySelector('.angle').hidden = view !== 'body';
  $('hint').textContent = view === 'body' ? 'Drag the car or use the arrows to rotate in 15° steps.'
    : speed ? 'Air moves left to right. This slice runs down the center of the car.'
    : 'Nose to the left. Blue shows lower pressure and red shows higher pressure.';
  showMap();
});

buttons('unit', value => { unit = value; showForces(); });

function showForces() {
  const digits = unit === 'lb' ? 1 : 0, scale = unit === 'lb' ? 4.4482216152605 : 1;
  const show = n => (Math.abs(n) / scale).toFixed(digits) + ' ' + unit;
  const cell = (tag, text, small) => {
    const el = document.createElement(tag);
    el.textContent = text;
    if (small) el.append(Object.assign(document.createElement('small'), {textContent:small}));
    return el;
  };
  document.querySelector('#forces tbody').replaceChildren(...runs.map(r => {
    const row = document.createElement('tr');
    row.className = r === run ? 'on' : '';
    const name = cell('th', r.name);
    name.scope = 'row';
    row.append(name, cell('td', show(r.drag), 'moved ' + show(r.drift.drag)),
      cell('td', show(r.up) + (r.up > 0 ? ' lift' : ' down'), 'moved ' + show(r.drift.up)));
    return row;
  }));
}

// The 3D view keeps its camera when the run changes.
const air = $('air');
const tellAir = () => { if (run) air.contentWindow.postMessage({type:'f56-run', run:run.key}, location.origin); };
air.addEventListener('load', tellAir);

function select(next) {
  run = next;
  for (const b of $('runs').children) b.setAttribute('aria-pressed', b.value === run.key);
  $('about').textContent = run.text;
  $('airLink').href = 'airflow.html?v=38&case=' + run.key;
  showMap();
  showForces();
  tellAir();
}
fetch('runs.json',{cache:'no-cache'}).then(r => { if (!r.ok) throw Error(); return r.json(); }).then(data => {
  runs = data.runs;
  $('runs').replaceChildren(...runs.map(r => {
    const b = document.createElement('button');
    b.value = r.key;
    b.textContent = r.name;
    b.onclick = () => select(r);
    return b;
  }));
  const asked = new URLSearchParams(location.search).get('run');
  select(runs.find(r => r.key === asked) || runs[0]);
}).catch(() => { $('about').textContent = 'The list of runs didn’t load. Try reloading the page.'; });

function rotate(index) {
  const next = (index % frames + frames) % frames;
  if (next !== turn.valueAsNumber) {
    turn.value = next;
    showMap();
  }
}
turn.oninput = showMap;
$('prev').onclick = () => rotate(turn.valueAsNumber - 1);
$('next').onclick = () => rotate(turn.valueAsNumber + 1);
scene.onpointerdown = e => {
  if (view !== 'body' || !e.isPrimary || e.button !== 0) return;
  scene.setPointerCapture(e.pointerId);
  drag = {x:e.clientX, angle:turn.valueAsNumber};
};
scene.onpointermove = e => {
  if (drag && scene.hasPointerCapture(e.pointerId)) {
    rotate(drag.angle + Math.round((drag.x - e.clientX) * frames / scene.clientWidth));
  }
};
scene.onlostpointercapture = () => { drag = null; };
