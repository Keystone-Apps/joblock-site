// Shared helpers for the scene screens. Each screen file defines layers and a
// timeline; setT(t) puts the screen in its exact state at time t (seconds).
window.clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
window.ease = (x) => { x = clamp(x); return x < 0.5 ? 2 * x * x : 1 - Math.pow(-2 * x + 2, 2) / 2; };
// Opacity of a layer that fades in at a and out at b (fade length f).
window.vis = (t, a, b, f = 0.25) => clamp((t - a) / f) * (b === null ? 1 : clamp((b - t) / f));
// Typed text: show the first n characters between t0 and t1.
window.typed = (s, t, t0, t1) => s.slice(0, Math.round(s.length * clamp((t - t0) / (t1 - t0))));
// Tap ring: a blue circle that grows and fades around time tt, centred on element el.
window.tap = (ring, el, t, tt) => {
  const d = t - tt;
  if (!el || d < -0.25 || d > 0.45) { ring.style.opacity = 0; return; }
  const r = el.getBoundingClientRect();
  ring.style.left = (r.left + r.width / 2) + 'px';
  ring.style.top = (r.top + r.height / 2) + 'px';
  const k = d < 0 ? (d + 0.25) / 0.25 : 1;
  ring.style.opacity = d < 0 ? 0.9 * k : 0.9 * (1 - d / 0.45);
  ring.style.transform = `translate(-50%,-50%) scale(${d < 0 ? 0.7 + 0.3 * k : 1 + d * 0.6})`;
  el.classList.toggle('pressed', d >= -0.05 && d < 0.15);
};
