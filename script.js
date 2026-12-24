(() => {
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
const fine = matchMedia('(hover: hover) and (pointer: fine)').matches;
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));

// Header and menu
const bar = $('.top'), burger = $('.burger');
const setMenu = open => { document.body.classList.toggle('open', open); burger.setAttribute('aria-expanded', open); };
burger.addEventListener('click', () => setMenu(!document.body.classList.contains('open')));
$$('.menu a').forEach(a => a.addEventListener('click', () => setMenu(false)));
addEventListener('keydown', e => e.key === 'Escape' && setMenu(false));

// Hero video: wide cut on desktop, tall cut on phones
const video = $('.hero video'), poster = $('.hero .poster');
const tall = matchMedia('(max-aspect-ratio: 4/5)').matches;
if (poster) poster.src = tall ? 'img/hero-tall.jpg' : 'img/hero-wide.jpg';
if (video && !calm) { video.src = tall ? 'video/hero-tall.mp4' : 'video/hero-wide.mp4'; video.play().catch(() => {}); }

// Headlines rise line by line
$$('.split').forEach(h => {
  h.innerHTML = h.innerHTML.split(/<br\s*\/?>/i).map(l => `<span class="line"><span>${l}</span></span>`).join('');
  if (h.classList.contains('now')) requestAnimationFrame(() => h.classList.add('in-view'));
});

// Events that are over remove themselves
const live = $$('.card[data-end]').filter(c => { const on = new Date(c.dataset.end) > new Date(); if (!on) c.remove(); return on; });
const next = $('.hero .next');
if (next && live[0]) next.querySelector('b').textContent = live[0].dataset.short; else if (next) next.remove();
const empty = $('.empty'); if (empty && !live.length) empty.hidden = false;

// Reveal on scroll, and count the capacity up
const io = new IntersectionObserver(es => es.forEach(e => {
  if (!e.isIntersecting) return;
  e.target.classList.add('in-view'); io.unobserve(e.target);
  const n = e.target.matches('[data-count]') ? e.target : $('[data-count]', e.target);
  if (n && !calm) { const end = +n.dataset.count, t0 = performance.now();
    const step = t => { const p = clamp((t - t0) / 1400); n.textContent = Math.round(end * (1 - Math.pow(1 - p, 3))); if (p < 1) requestAnimationFrame(step); };
    requestAnimationFrame(step); }
}), { rootMargin: '0px 0px -8% 0px' });
$$('.rv,.split:not(.now)').forEach(el => io.observe(el));

// Promoter form: no mailbox behind it yet, so it copies the pitch and opens Instagram
const form = $('#pitch');
if (form) form.addEventListener('submit', async e => {
  e.preventDefault();
  const d = new FormData(form);
  const text = ['Hi Basement, I would like to host a night.', `Name: ${d.get('name')}`, `Organisation / brand: ${d.get('brand')}`,
    `Contact: ${d.get('contact')}`, `Preferred dates: ${d.get('dates')}`, `Music: ${d.get('music')}`,
    `Concept: ${d.get('concept')}`, `Links: ${d.get('links')}`].join('\n');
  try { await navigator.clipboard.writeText(text); } catch {}
  const done = $('.done'); $('pre', done).textContent = text; done.classList.add('on');
  done.scrollIntoView({ behavior: calm ? 'auto' : 'smooth', block: 'center' });
});

// ----- scroll-linked motion: one loop for everything -----
const heroIn = $('.hero .in'), spin = $('.logo3d .spin'), logo = $('.logo3d');
let turn = 0, turnTo = 0;
if (logo && !calm) {
  logo.addEventListener('click', () => turnTo += 360);
}
const tick = $('.ticker div'), portal = $('.portal'), star = $('.portal .star'), starImg = $('.portal .star img');
const rows = $$('.portal .row'), portalIn = $('.portal .in'), pars = $$('[data-par]');
let lastY = scrollY, vel = 0, tx = 0, mx = 0, my = 0;

const starPath = (cx, cy, r) => {
  const p = (x, y) => `${(cx + x * r).toFixed(1)} ${(cy + y * r).toFixed(1)}`;
  return `path("M${p(0,-1)}C${p(.08,-.32)} ${p(.32,-.08)} ${p(1,0)}C${p(.32,.08)} ${p(.08,.32)} ${p(0,1)}C${p(-.08,.32)} ${p(-.32,.08)} ${p(-1,0)}C${p(-.32,-.08)} ${p(-.08,-.32)} ${p(0,-1)}Z")`;
};

const frame = () => {
  const y = scrollY, vh = innerHeight, vw = innerWidth;
  vel += ((y - lastY) - vel) * .12; lastY = y;
  bar.classList.toggle('solid', y > 40);
  if (calm) return;

  if (heroIn && y < vh * 1.2) {
    const p = y / vh;
    turn += (turnTo - turn) * .06;
    spin.style.transform = `rotateY(${turn + mx * 26}deg) rotateX(${my * -18}deg) scale(${1 + p * .3})`;
    spin.style.setProperty('--sx', `${50 + mx * 90}%`);
    heroIn.style.translate = `${mx * -10}px ${y * .28 + my * -8}px`;
    heroIn.style.opacity = 1 - clamp(p * 1.5);
  }
  if (tick) { tx -= .7 + Math.abs(vel) * .5; const half = tick.scrollWidth / 2; if (-tx > half) tx += half; tick.style.transform = `translateX(${tx}px)`; }

  if (portal) {
    const r = portal.getBoundingClientRect(), p = clamp(-r.top / (r.height - vh));
    const reach = Math.hypot(vw, vh) / 2 * 4.2, open = clamp(p / .82), e = open * open * open;
    star.style.clipPath = open >= 1 ? 'none' : starPath(vw / 2, vh / 2, Math.min(vw, vh) * .11 + reach * e);
    star.style.rotate = `${(1 - open) * -28}deg`; starImg.style.transform = `rotate(${(1 - open) * 28}deg) scale(${1.5 - open * .5})`;
    rows.forEach((row, i) => row.style.transform = `translateX(${(i % 2 ? -1 : 1) * (p * 46 - 30) - 12}%)`);
    portalIn.style.opacity = clamp((p - .78) / .16); portalIn.style.translate = `0 ${(1 - clamp((p - .78) / .16)) * 30}px`;
  }
  pars.forEach(f => {
    const r = f.getBoundingClientRect(); if (r.bottom < -100 || r.top > vh + 100) return;
    f.firstElementChild.style.transform = `translateY(${((r.top + r.height / 2) - vh / 2) * +f.dataset.par}px)`;
  });
};
const loop = () => { frame(); requestAnimationFrame(loop); };
calm ? (addEventListener('scroll', frame, { passive: true }), frame()) : loop();

// ----- pointer motion: cursor badge, magnetic buttons, tilting cards -----
if (fine && !calm) {
  const cur = $('.cursor'), label = $('span', cur); let cx = 0, cy = 0, px = 0, py = 0;
  addEventListener('pointermove', e => { px = e.clientX; py = e.clientY; mx = px / innerWidth - .5; my = py / innerHeight - .5; });
  const follow = () => { cx += (px - cx) * .18; cy += (py - cy) * .18; cur.style.translate = `${cx}px ${cy}px`; requestAnimationFrame(follow); }; follow();
  $$('.card .ph').forEach(el => {
    el.addEventListener('pointerenter', () => { label.textContent = 'Tickets'; cur.classList.add('on'); });
    el.addEventListener('pointerleave', () => cur.classList.remove('on'));
    el.addEventListener('click', () => $('a.btn', el.closest('.card')).click());
    el.style.cursor = 'none';
  });
  $$('.card').forEach(c => {
    c.addEventListener('pointermove', e => { const r = c.getBoundingClientRect();
      c.style.transform = `rotateY(${((e.clientX - r.left) / r.width - .5) * 7}deg) rotateX(${((e.clientY - r.top) / r.height - .5) * -5}deg)`; });
    c.addEventListener('pointerleave', () => c.style.transform = '');
  });
  $$('.btn,.under,.burger').forEach(b => {
    b.style.transition += ',translate .45s cubic-bezier(.2,.7,.2,1)';
    b.addEventListener('pointermove', e => { const r = b.getBoundingClientRect();
      b.style.translate = `${(e.clientX - r.left - r.width / 2) * .28}px ${(e.clientY - r.top - r.height / 2) * .4}px`; });
    b.addEventListener('pointerleave', () => b.style.translate = '');
  });
}
})();
