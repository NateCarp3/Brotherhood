/* Festival photo stack. Plain-JavaScript port of "Stack" from React Bits (reactbits.dev), "pile" layout.
   Copyright (c) 2026 David Haz, MIT + Commons Clause: free to use as part of a website; the component itself may not be sold or redistributed.
   Permission is hereby granted, free of charge, to use, copy, modify, merge, publish and distribute it as part of an application, website
   or product, subject to including this notice. Provided "as is", without warranty of any kind. */
(() => {
  const root = document.querySelector('.stack');
  if (!root) return;
  /* ---- Settings to tune ---- */
  const VISIBLE = 4, SPREAD = 0.34, DEPTH = 0.5, TILT = 24, THRESHOLD = 80, DELAY = 3200;

  const REDUCED = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const CLICK_SLOP = 6, FLICK_SPEED = 650, LEAN_SPEED = 1300, LEAN_REACH = 260, PRESS_SCALE = 1.035;
  const SPRINGS = { place: [260, 24], settle: [320, 34], tuck: [240, 28], face: [240, 30], lean: [240, 28], press: [420, 34], fling: [650, 42], fade: [180, 27] };
  const clamp = (v, a, b) => Math.min(b, Math.max(a, v)), mix = (a, b, t) => a + (b - a) * t;
  const noise = (n) => { const v = Math.sin(n * 127.1 + 311.7) * 43758.5453; return v - Math.floor(v); };

  const cards = [...root.children].map((el, i) => ({ el, i, face: el.firstElementChild, img: el.querySelector('img'), shadeEl: el.querySelector('.stack-shade'),
    grab: [0.5, 0.5], flight: null, v: Object.fromEntries(Object.entries({ x: 0, y: 0, rotate: 0, scale: 1, tiltX: 0, tiltY: 0, spin: 0, lift: 1, opacity: 0, shade: 0 }).map(([k, x]) => [k, { x, v: 0, to: x, k: 260, c: 24, wait: 0 }])) }));
  const count = cards.length;
  let order = cards.map((c) => c.i), drag = null, hovered = false, near = false, seen = false, raf = 0, last = 0, timer = 0;

  const place = (pos, i) => ({ x: (noise(i + 1) - 0.5) * SPREAD * 56, y: (noise(i + 2) - 0.5) * SPREAD * 44, rotate: (i % 2 ? 1 : -1) * (1 + noise(i + 3) * SPREAD * 13), scale: 1 - pos * DEPTH * 0.03 });

  /* ---- Springs: every value of every card is stepped in one loop that stops when all is still ---- */
  const paint = (c) => { const v = c.v;
    c.el.style.transform = `translate3d(${v.x.x.toFixed(2)}px,${v.y.x.toFixed(2)}px,0) rotate(${v.rotate.x.toFixed(3)}deg) scale(${v.scale.x.toFixed(4)})`;
    c.el.style.opacity = clamp(v.opacity.x, 0, 1).toFixed(3);
    c.face.style.transformOrigin = `${c.grab[0] * 100}% ${c.grab[1] * 100}%`;
    c.face.style.transform = `perspective(800px) scale(${v.lift.x.toFixed(4)}) rotate(${v.spin.x.toFixed(3)}deg) rotateX(${v.tiltX.x.toFixed(3)}deg) rotateY(${v.tiltY.x.toFixed(3)}deg)`;
    c.shadeEl.style.opacity = clamp(v.shade.x, 0, 1).toFixed(3); };
  function step(now) {
    const dt = Math.min(0.05, (now - (last || now)) / 1000 || 1 / 60), n = Math.ceil(dt * 240), h = dt / n; last = now;
    let busy = false;
    for (const c of cards) {
      for (const s of Object.values(c.v)) {
        if (s.wait > 0) { s.wait -= dt; busy = true; continue; }
        if (s.x === s.to && !s.v) continue;
        for (let j = 0; j < n; j++) { s.v += (-s.k * (s.x - s.to) - s.c * s.v) * h; s.x += s.v * h; }
        if (Math.abs(s.v) < 0.01 && Math.abs(s.x - s.to) < 0.001) { s.x = s.to; s.v = 0; } else busy = true;
      }
      if (c.flight) { c.flight.watch(now); busy = true; }
      paint(c);
    }
    raf = busy || drag ? requestAnimationFrame(step) : 0; if (!raf) last = 0;
  }
  const wake = () => { if (!raf) raf = requestAnimationFrame(step); };
  const go = (s, to, kind, delay = 0, velocity) => { [s.k, s.c] = SPRINGS[kind]; s.to = to; s.wait = delay; if (velocity != null) s.v = velocity; if (REDUCED) { s.x = to; s.v = 0; s.wait = 0; } wake(); };
  const settleFace = (c, d = 0) => { go(c.v.tiltX, 0, 'face', d); go(c.v.tiltY, 0, 'face', d); go(c.v.spin, 0, 'face', d); go(c.v.lift, 1, 'face', d); };

  function placeCard(c, pos, { delay = 0, lift = 0, kind = 'place', velocity, keepZ } = {}) {
    const shown = Math.min(pos, VISIBLE - 1), t = place(shown, c.i);
    if (lift > 0 && shown > 0) t.scale = mix(t.scale, place(shown - 1, c.i).scale, lift);
    if (!keepZ) c.el.style.zIndex = count - pos;
    go(c.v.x, t.x, kind, delay, velocity?.[0]); go(c.v.y, t.y, kind, delay, velocity?.[1]);
    go(c.v.rotate, t.rotate, kind, delay); go(c.v.scale, t.scale, kind, delay); settleFace(c, delay);
    go(c.v.opacity, pos < VISIBLE ? 1 : 0, 'fade', delay); go(c.v.shade, Math.min(0.6, shown * DEPTH * 0.14 * (1 - lift)), 'fade', delay);
  }
  function placeAll({ stagger = 0, lift = 0, released = -1, velocity, kind = 'place' } = {}) {
    order.forEach((i, pos) => { const c = cards[i];
      if (c.flight && !c.flight.turned) return;
      if (drag?.moved && drag.c === c) return;
      placeCard(c, pos, { delay: pos * stagger, lift: pos ? lift : 0, kind: c.flight ? 'tuck' : i === released ? 'settle' : kind, velocity: i === released ? velocity : undefined, keepZ: !!c.flight }); });
  }
  function mark() {                             // which card is on top; load the next few photos
    cards.forEach((c) => { const top = order[0] === c.i; c.el.toggleAttribute('data-top', top); c.el.setAttribute('aria-hidden', !top); });
    if (near) order.slice(0, VISIBLE + 2).forEach((i) => { const m = cards[i].img; if (m.dataset.src) { m.src = m.dataset.src; delete m.dataset.src; } });
  }
  function sendToBack(dir, velocity) {
    const c = cards[order[0]];
    if (c.flight || count < 2) return;
    order = [...order.slice(1), c.i]; mark(); schedule();
    if (REDUCED) { placeAll(); return; }
    // On its own a photo leaves to the left, away from the text beside the stack
    let [dx, dy] = dir || [-1, (noise(c.i + 9) - 0.5) * 0.9]; const len = Math.hypot(dx, dy) || 1; dx /= len; dy /= len;
    const w = root.offsetWidth, h = root.offsetHeight, home = place(0, c.i);
    const travel = Math.min(w / Math.max(Math.abs(dx), 0.01), h / Math.max(Math.abs(dy), 0.01)) * 1.12 + 40, out = [home.x + dx * travel, home.y + dy * travel];
    const { x, y } = c.v, span = Math.max(Math.hypot(out[0] - x.x, out[1] - y.x), 1), start = performance.now();
    c.el.style.zIndex = count + 1;
    go(x, out[0], 'fling', 0, velocity?.[0]); go(y, out[1], 'fling', 0, velocity?.[1]); settleFace(c);
    c.flight = { turned: false, watch(now) {
      const outward = x.v * dx + y.v * dy;
      if (!this.turned && (Math.hypot(out[0] - x.x, out[1] - y.x) <= span * 0.06 || now - start > 1500)) {
        this.turned = true; c.el.style.zIndex = count - order.indexOf(c.i); c.flight = null; placeCard(c, order.indexOf(c.i), { kind: 'tuck' });
      }
    } };
    placeAll();
  }

  /* ---- Dragging: throw the top photo, or tap it ---- */
  const velocityOf = (s, time) => { const r = s.filter((p) => time - p[2] <= 100); if (r.length < 2) return [0, 0]; const a = r[0], b = r[r.length - 1], e = Math.max((b[2] - a[2]) / 1000, 0.008); return [(b[0] - a[0]) / e, (b[1] - a[1]) / e]; };
  const lean = (d) => { if (REDUCED) return; const v = d.c.v, ox = v.x.x - d.home.x, oy = v.y.x - d.home.y;
    go(v.tiltY, (clamp(d.vx / LEAN_SPEED, -1, 1) * 0.7 + clamp(ox / LEAN_REACH, -1, 1) * 0.3) * TILT, 'lean');
    go(v.tiltX, (clamp(-d.vy / LEAN_SPEED, -1, 1) * 0.7 + clamp(-oy / LEAN_REACH, -1, 1) * 0.3) * TILT, 'lean'); go(v.spin, clamp(ox / LEAN_REACH, -1, 1) * 6, 'lean'); };
  function move(e) {
    const d = drag; if (!d || e.pointerId !== d.id) return;
    const dx = e.clientX - d.sx, dy = e.clientY - d.sy, { x, y } = d.c.v;
    if (!d.moved) { if (Math.hypot(dx, dy) < CLICK_SLOP) return; d.moved = true; d.ox = x.x - dx; d.oy = y.x - dy; try { d.c.el.setPointerCapture(d.id); } catch {} root.classList.add('drag'); }
    x.x = x.to = d.ox + dx; y.x = y.to = d.oy + dy; x.v = y.v = 0;
    d.samples.push([e.clientX, e.clientY, e.timeStamp]); if (d.samples.length > 12) d.samples.shift();
    [d.vx, d.vy] = velocityOf(d.samples, e.timeStamp); lean(d);
    clearTimeout(d.idle); d.idle = setTimeout(() => { if (drag === d) { d.vx = d.vy = 0; lean(d); } }, 70);
    const p = clamp(Math.hypot(dx, dy) / THRESHOLD, 0, 1); if (Math.abs(p - d.progress) > 0.02) { d.progress = p; placeAll({ lift: p * 0.4, kind: 'settle' }); }
  }
  function up(e) {
    const d = drag; if (!d || e.pointerId !== d.id) return;
    drag = null; clearTimeout(d.idle); root.classList.remove('drag');
    removeEventListener('pointermove', move); removeEventListener('pointerup', up); removeEventListener('pointercancel', up);
    if (!d.moved) { if (e.type === 'pointerup') sendToBack(); else settleFace(d.c); schedule(); return; }
    const dx = e.clientX - d.sx, dy = e.clientY - d.sy, [vx, vy] = velocityOf(d.samples, e.timeStamp), far = Math.hypot(dx, dy), pace = Math.hypot(vx, vy);
    if (e.type === 'pointerup' && (far > THRESHOLD || (pace > FLICK_SPEED && far > 16 && vx * dx + vy * dy > 0))) sendToBack(pace > 300 ? [vx, vy] : [dx, dy], [vx, vy]);
    else placeAll({ released: d.c.i, velocity: [clamp(vx, -3000, 3000), clamp(vy, -3000, 3000)] });
    schedule();
  }
  root.addEventListener('pointerdown', (e) => {
    const c = cards.find((k) => k.el.contains(e.target));
    if (e.button || drag || !c || order[0] !== c.i || c.flight) return;
    const b = c.el.getBoundingClientRect(); c.grab = [clamp((e.clientX - b.left) / b.width, 0, 1), clamp((e.clientY - b.top) / b.height, 0, 1)];
    if (!REDUCED) go(c.v.lift, PRESS_SCALE, 'press');
    drag = { c, id: e.pointerId, sx: e.clientX, sy: e.clientY, home: place(0, c.i), vx: 0, vy: 0, moved: false, progress: 0, samples: [[e.clientX, e.clientY, e.timeStamp]] };
    if (e.pointerType === 'mouse') e.preventDefault();
    addEventListener('pointermove', move); addEventListener('pointerup', up); addEventListener('pointercancel', up); schedule();
  });
  root.addEventListener('keydown', (e) => { if (['ArrowRight', 'ArrowDown', 'Enter', ' '].includes(e.key)) { e.preventDefault(); sendToBack(); } });

  /* ---- Moves on by itself while on screen; waits while someone points at it, holds it or has it focused ---- */
  function schedule() { clearTimeout(timer); if (REDUCED || !seen || hovered || drag || document.hidden || root.matches(':focus-visible')) return;
    timer = setTimeout(() => { const next = cards[order[1]].img; next.complete && next.naturalWidth ? sendToBack() : schedule(); }, DELAY); }
  root.addEventListener('pointerenter', (e) => { if (e.pointerType === 'mouse') { hovered = true; schedule(); } });
  root.addEventListener('pointerleave', () => { hovered = false; schedule(); });
  root.addEventListener('focus', schedule); root.addEventListener('blur', schedule); document.addEventListener('visibilitychange', schedule);
  new IntersectionObserver(([e]) => { seen = e.isIntersecting; schedule(); }, { threshold: 0.35 }).observe(root);
  const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { io.disconnect(); near = true; mark(); } }, { rootMargin: '1000px' }); io.observe(root);
  // A photo that can't load leaves the stack instead of showing an empty print
  cards.forEach((c) => c.img.addEventListener('error', () => { if (order.length > 2) { order = order.filter((i) => i !== c.i); c.el.remove(); mark(); placeAll(); } }));
  mark(); placeAll({ stagger: 0.06 });
})();
