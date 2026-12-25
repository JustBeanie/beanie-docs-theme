// Moves the layered pictures on scroll, and shows a check mark after a copy.
const reduced = matchMedia("(prefers-reduced-motion: reduce)");
const mobile = matchMedia("(max-width: 800px)");
const scene = document.querySelector(".bn-scene");
const planes = scene ? [...scene.querySelectorAll("img")] : [];
const windows = [...document.querySelectorAll(".bn-window")];

// How far a banner layer sinks for each pixel scrolled, from the back to the front.
const RATES = {
  wide: { 1: [0.4], 2: [0.5, 0.06], 3: [0.56, 0.3, 0.06], 4: [0.7, 0.4, 0.21, 0.06] },
  small: { 1: [0.3], 2: [0.38, 0.03], 3: [0.42, 0.21, 0.03], 4: [0.52, 0.31, 0.15, 0.03] },
};

let pending = false;
function paint() {
  pending = false;
  if (scene) {
    // On a phone the picture sits below the words, so it starts to move later.
    const start = mobile.matches ? scene.offsetTop * 0.82 : 0;
    const distance = Math.max(0, Math.min(scene.clientHeight, scrollY - start));
    const rates = RATES[mobile.matches ? "small" : "wide"][planes.length];
    planes.forEach((plane, i) => {
      plane.style.transform = reduced.matches ? "" : `translate3d(0,${distance * rates[i]}px,0)`;
    });
  }
  // 0 when a picture enters at the bottom of the screen, 1 when it leaves at the top.
  const boxes = windows.map((frame) => frame.getBoundingClientRect());
  windows.forEach((frame, i) => {
    const passed = (innerHeight - boxes[i].top) / (innerHeight + boxes[i].height);
    frame.style.setProperty("--drift", Math.max(0, Math.min(1, passed)).toFixed(3));
  });
}
function schedule() {
  if (!pending) requestAnimationFrame(paint);
  pending = true;
}
if (scene || windows.length) {
  addEventListener("scroll", schedule, { passive: true });
  new ResizeObserver(schedule).observe(document.documentElement);
  reduced.addEventListener("change", schedule);
  paint();
}

const timers = new WeakMap();
let pressed = null;
addEventListener("click", (event) => {
  pressed = event.target.closest?.('.md-code__button[data-md-type="copy"]') ?? null;
  setTimeout(() => { pressed = null; });
}, true);
// Material copies while it handles the click, so this runs in between.
addEventListener("copy", () => {
  const button = pressed;
  if (!button) return;
  clearTimeout(timers.get(button));
  button.classList.add("bn-copied");
  timers.set(button, setTimeout(() => button.classList.remove("bn-copied"), 1600));
}, true);
