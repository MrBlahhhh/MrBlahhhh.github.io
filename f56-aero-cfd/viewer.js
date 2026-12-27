'use strict';
const $ = id => document.getElementById(id);
const scene = $('scene');
const map = $('map');
const turn = $('turn');
const frames = Number(turn.max) + 1;
const prefix = map.src.slice(0, -'0.webp'.length);
const labels = {body:'Body pressure', under:'Underfloor pressure', top:'Roof pressure', speed:'Air speed through the center of the car'};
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
  map.alt = labels[view] + (body ? ', ' + angle : ', nose to the left');
  $('problem').hidden = true;
  map.src = prefix + (body ? turn.value : view) + '.webp';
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

buttons('unit', unit => {
  const scale = unit === 'lb' ? 4.4482216152605 : 1;
  for (const field of document.querySelectorAll('[data-newtons]')) {
    field.textContent = (Number(field.dataset.newtons) / scale).toFixed(1) + ' ' + unit;
  }
});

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
