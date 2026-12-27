'use strict';
const $ = id => document.getElementById(id);
const media = 'https://logs.geekopolis.com/blog/f56-aero/';
const notes = {
  F0: 'First conversion. The hatch, exhaust and grille shapes changed in F1, along with the mesh.',
  F1: 'Reference. Corrected body, original floor, rotating wheels and a moving road.',
  F2: 'Smooth rear floor. A solid fill covers the suspension and exhaust.',
  F3: 'Stationary wheels. The road still moves at 70 mph. This run was on a different computer.',
  F4: 'Finer wheel mesh. The wheels still rotate. Only the resolution around the wheels changed.'
};
const views = {under:'Underfloor', body:'Body', top:'Roof', speed:'Center plane'};
let run = 'F2', view = 'under', angle = 0, compare = false, unit = 'lb';
let forces, limits, means;

if (window !== window.parent) {
  document.body.classList.add('embedded');
  new ResizeObserver(() => {
    parent.postMessage({type:'f56-height', height:document.body.offsetHeight}, location.origin);
  }).observe(document.body);
}

function buttons(key, callback) {
  const group = document.querySelectorAll('[data-' + key + ']');
  for (const b of group) {
    b.onclick = () => callback(b.dataset[key]);
  }
  return value => group.forEach(b => b.setAttribute('aria-pressed', b.dataset[key] === value));
}
const selectRun = buttons('run', value => {
  run = value;
  if (run === 'F1') compare = false;
  update();
});
const selectView = buttons('view', value => {
  view = value;
  update();
});
const selectUnit = buttons('unit', value => {
  unit = value;
  drawForces();
});

function showMap() {
  const frame = view === 'body' ? angle : view;
  const source = id => media + 'maps/' + id + '-' + frame + '.webp';
  $('problem').hidden = true;
  $('map').src = source(run);
  $('map').alt = run + ' · ' + views[view] + (view === 'speed' ? ' air speed' : ' pressure') +
    (view === 'body' ? ', angle ' + (angle + 1) + ' of 24' : ', nose to the left');
  if (compare) $('ref').src = source('F1');
  $('turn').value = angle;
  $('turn').setAttribute('aria-valuetext', 'View ' + (angle + 1) + ' of 24');
}
$('map').onerror = $('ref').onerror = () => { $('problem').hidden = false; };

function update() {
  selectRun(run);
  selectView(view);
  $('note').textContent = notes[run];
  if (run === 'F2' && view === 'under') $('note').textContent += ' Look between the rear wheels on the right.';
  const speed = view === 'speed';
  $('legend').classList.toggle('speed',speed);
  $('quantity').textContent = speed ? 'Air speed · mph' : 'Pressure · Pa';
  const ticks = speed ? [0,30,60,90,120] : ['−600','−300','0','+300','+600'];
  $('ticks').replaceChildren(...ticks.map(value => {
    const tick = document.createElement('span');
    tick.textContent = value;
    return tick;
  }));
  $('scene').classList.toggle('turning', view === 'body' && !compare);
  document.querySelector('.angle').hidden = view !== 'body';
  $('compare').disabled = run === 'F1';
  $('compare').setAttribute('aria-pressed',compare);
  $('compare').textContent = compare ? 'End split' : run === 'F1' ? 'Reference' : 'Compare F1';
  $('overlay').hidden = !compare;
  $('other').textContent = run;
  $('hint').textContent = compare ? 'Drag the divider to reveal F1 on the left and ' + run + ' on the right.'
    : view === 'body' ? 'Drag the car or use the arrows to rotate in 15° steps.'
    : speed ? 'Air moves left to right. This slice runs down the center of the car.'
    : 'Nose to the left. Blue shows lower pressure and red shows higher pressure.';
  showMap();
  drawForces();
}
$('compare').onclick = () => {
  compare = !compare;
  $('split').value = 50;
  $('scene').style.setProperty('--cut','50%');
  update();
};
$('split').oninput = e => $('scene').style.setProperty('--cut', e.target.value + '%');

function rotate(index) {
  const next = (index % 24 + 24) % 24;
  if (next !== angle) {
    angle = next;
    showMap();
  }
}
$('turn').oninput = e => rotate(Number(e.target.value));
$('prev').onclick = () => rotate(angle-1);
$('next').onclick = () => rotate(angle+1);
let drag;
$('scene').onpointerdown = e => {
  if (compare || view !== 'body' || !e.isPrimary || e.button !== 0) return;
  $('scene').setPointerCapture(e.pointerId);
  drag = {x:e.clientX, angle};
};
$('scene').onpointermove = e => {
  if (drag && $('scene').hasPointerCapture(e.pointerId)) {
    rotate(drag.angle + Math.round((drag.x - e.clientX) * 24 / $('scene').clientWidth));
  }
};
$('scene').onlostpointercapture = () => { drag = null; };

// Each column uses one y scale across all runs, in newtons.
function trace(col) {
  const [lo,hi] = limits[col];
  const y = n => (54 - 50*(n-lo)/(hi-lo)).toFixed(2);
  const points = forces[run].map((row,i) => i + ',' + y(row[col])).join(' ');
  const mean = y(means[run][col]);
  return '<svg viewBox="0 0 499 58" preserveAspectRatio="none" aria-hidden="true">' +
    '<line x1="0" x2="499" y1="' + mean + '" y2="' + mean + '" stroke="#b2c2d3" stroke-dasharray="4 4"/>' +
    '<polyline points="' + points + '" fill="none" stroke="currentColor" stroke-width="1.3" vector-effect="non-scaling-stroke"/></svg>';
}
function drawForces() {
  selectUnit(unit);
  if (!forces) return;
  const scale = unit === 'lb' ? 4.4482216152605 : 1;
  $('forces').innerHTML = ['Drag','Lift'].map((name,col) => {
    const mean = means[run][col];
    const delta = (mean - means.F1[col])/scale;
    const change = run === 'F1' ? 'Reference' :
      (delta > 0 ? '+' : '−') + Math.abs(delta).toFixed(1) + ' ' + unit + ' vs F1';
    return '<article>' + name + '<strong>' + (mean/scale).toFixed(1) + ' ' + unit +
      '</strong><small>' + change + '</small>' + trace(col) + '</article>';
  }).join('');
}

update();
fetch(media + 'forces.json').then(r => {
  if (!r.ok) throw new Error('Missing forces');
  return r.json();
}).then(data => {
  const all = Object.values(data.runs).flat();
  limits = [0,1].map(col => {
    const values = all.map(row => row[col]);
    return [Math.min(...values),Math.max(...values)];
  });
  means = {};
  for (const id of Object.keys(notes)) {
    const rows = data.runs[id];
    means[id] = [0,1].map(col => rows.reduce((sum,row) => sum + row[col],0)/rows.length);
  }
  forces = data.runs;
  drawForces();
}).catch(() => {
  $('forces').textContent = 'Forces unavailable. See the five-run table in the build notes.';
});
