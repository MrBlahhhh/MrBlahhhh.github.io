// Preserve real table headers for screen readers. Repeat them next to values on narrow screens.
for (const table of document.querySelectorAll('.tbl table')) {
  const headings = [...table.querySelectorAll('thead th')].map(cell => cell.textContent);
  if (!headings.length) continue;
  for (const row of table.tBodies[0].rows) {
    for (const cell of row.cells) {
      if (cell.cellIndex) cell.dataset.title = headings[cell.cellIndex].trim();
    }
  }
  table.classList.add('stacked');
}

const filters = document.querySelector('.filters');
const rows = [...document.querySelectorAll('.runs tbody tr')];
let group = -1;
for (const row of rows) {
  if (row.classList.contains('grp')) group++;
  row.dataset.group = group;
}
function showRuns(key) {
  for (const row of rows) row.hidden = key !== 'all' && row.dataset.group !== key;
  for (const button of filters.children) {
    button.setAttribute('aria-pressed', String(button.dataset.group === key));
  }
}
filters.hidden = false;
for (const button of filters.children) button.onclick = () => showRuns(button.dataset.group);
showRuns('0');

// Open the containing chapter before scrolling, including back/forward and repeated links.
function reveal(hash) {
  const target = document.getElementById(hash.slice(1));
  if (!target) return;
  const chapter = target.closest('details');
  if (chapter) {
    chapter.open = true;
    target.scrollIntoView();
  }
}
window.addEventListener('hashchange', () => reveal(location.hash));
document.addEventListener('click', event => {
  const link = event.target.closest('a[href^="#"]');
  if (link) reveal(link.hash);
});
reveal(location.hash);

const jumps = [...document.querySelectorAll('.jump a')];
const sections = jumps.map(link => document.querySelector(link.hash));
function markSection() {
  let active = 0;
  sections.forEach((section, index) => {
    if (section.getBoundingClientRect().top <= 110) active = index;
  });
  jumps.forEach((link, index) => {
    if (index === active) link.setAttribute('aria-current', 'location');
    else link.removeAttribute('aria-current');
  });
}
window.addEventListener('scroll', markSection, {passive:true});
markSection();

// Show exactly the selected case in a new tab. Only accept URLs for this same viewer.
const flow = document.getElementById('flow');
const source = new URL(flow.src);
window.addEventListener('message', event => {
  if (event.source !== flow.contentWindow || event.origin !== source.origin ||
      event.data?.type !== 'airflow-view' || typeof event.data.url !== 'string') return;
  const next = new URL(event.data.url, source);
  if (next.origin === source.origin && next.pathname === source.pathname) {
    document.getElementById('standalone').href = next.href;
  }
});

let printGroup;
window.addEventListener('beforeprint', () => {
  printGroup = filters.querySelector('[aria-pressed="true"]').dataset.group;
  showRuns('all');
});
window.addEventListener('afterprint', () => showRuns(printGroup));
