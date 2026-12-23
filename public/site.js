const nav = document.getElementById('nav'), open = document.querySelector('.menu');
open.onclick = () => { nav.showModal(); open.setAttribute('aria-expanded', 'true'); };
nav.querySelector('.close').onclick = () => nav.close();
nav.onclick = e => { if (e.target === nav || e.target.closest('nav a')) nav.close(); };
nav.onclose = () => open.setAttribute('aria-expanded', 'false');

const tabs = [...document.querySelectorAll('.filter button')];
tabs.forEach(b => b.onclick = () => {
  tabs.forEach(t => t.setAttribute('aria-pressed', t === b));
  document.querySelectorAll('.three .card').forEach(c => c.hidden = b !== tabs[0] && c.dataset.cat !== b.textContent);
});
