# Rebuilds ../index.html (full draft) and ../public/index.html (online version). Run: python build.py
import re,base64
from pathlib import Path
HERE=Path(__file__).resolve().parent
def read(n): return (HERE/n).read_text(encoding='utf-8')
s=read('laocoon-template.html')
def r(a,b,n=1):
    global s
    assert s.count(a)>=1 and (n==0 or s.count(a)==n),(a[:70],s.count(a)); s=s.replace(a,b)
def cut(a,b,new):
    global s
    i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
FINISH='gold'  # or 'steel': the footer's 3D logo
LOGOS=HERE.parent/'logo'
def uri(p,m): return f'data:{m};base64,'+base64.b64encode((LOGOS/p).read_bytes()).decode()
mark=uri('bbh-keys-black.svg','image/svg+xml')
logo=uri(f'bbh-logo-3d-{FINISH}-for-dark-bg.webp','image/webp')
P='https://burlingtonbrotherhood.com/images/bbh/'
G='https://burlingtonbrotherhood.com/images/gallery/'
D='Burlington Brotherhood Inc. is a 501(c)(3) nonprofit serving young people in Burlington, New Jersey through college, community and culture.'
s=re.sub(r'<title>.*?</title>','<title>Burlington Brotherhood</title>',s,count=1)
s=re.sub(r'<meta name="description" content=".*?">',f'<meta name="description" content="{D}">',s,count=1)
cut('<!--\n  LAOCO','<link rel="preconnect"','<!-- Built on the GetLayers template "Laocoön" (portable HTML). The horse is replaced by a key ring modelled in code; the scene, orbit, shader and chapter motion are the template\'s. -->\n')
cut('<script>\n  /* Visible failure','<script type="importmap">','')
# chrome
r('html,body{-ms-overflow-style:none;scrollbar-width:none}\n::-webkit-scrollbar{display:none;width:0}\n*{user-select:none;-webkit-user-select:none}\n','')
r('.hdr-link{position:relative;font-size:10px;font-weight:500;letter-spacing:2px;','.hdr-link{position:relative;font-size:14px;font-weight:400;letter-spacing:.4px;')
r("text-transform:uppercase;text-decoration:none}\n.hdr-link::after","text-decoration:none}\n.hdr-link::after")
r('padding:10px 24px;font-size:10px;font-weight:600;letter-spacing:1px;color:var(--ink-inverse);text-transform:uppercase;','padding:11px 22px;font-size:14px;font-weight:600;letter-spacing:.2px;color:var(--ink-inverse);')
r('.hdr-brand{font-size:14px;font-weight:600;letter-spacing:5px;text-transform:uppercase}','.hdr-brand{display:flex;align-items:center;gap:12px;font-size:16px;font-weight:600;letter-spacing:.3px}.hdr-brand img{height:46px;width:auto}')
r('.copy{font-size:15px;line-height:1.6;font-weight:300;letter-spacing:0.5px;','.copy{font-size:16px;line-height:1.6;font-weight:300;letter-spacing:.2px;')
r('.copy{font-size:16px;line-height:1.7}','.copy{font-size:18px;line-height:1.6}')
r('font-size:10px;font-weight:600;letter-spacing:1px;color:var(--ink-inverse);text-transform:uppercase}','font-size:16px;font-weight:600;color:var(--ink-inverse)}')
r('.hdr{pointer-events:auto;z-index:20;display:flex;height:70px;width:100%;','.hdr{pointer-events:auto;position:fixed;top:0;left:0;z-index:40;display:flex;height:70px;width:100%;padding:0 24px;transition:background .4s;')
r('.hdr{height:auto;padding:20px 0}','.hdr{padding:0 60px}')
r('  #stage{padding-left:48px;padding-right:48px}','  #stage,.hdr{padding-left:48px;padding-right:48px}')
after_css=read('after.css')
i=s.index('</style>'); s=s[:i]+after_css+s[i:]
# header out of stage
i=s.index('    <header class="hdr">'); j=s.index('</header>',i)+9; s=s[:i]+s[j:]
hdr=f'''  <header class="hdr" id="hdr">
    <a href="#top" class="hdr-brand ir" data-beat="380"><img src="{mark}" alt=""><span>Burlington Brotherhood</span></a>
    <nav class="hdr-nav ir" data-beat="470" aria-label="Main">
      <a class="hdr-link" href="#slide-2" data-story="1">College</a><a class="hdr-link" href="#slide-3" data-story="2">Community</a><a class="hdr-link" href="#slide-4" data-story="3">Culture</a><a class="hdr-link" href="#scholarship" data-to>Scholarship</a><a class="hdr-link" href="#work" data-to>What we do</a><a class="hdr-link" href="#join" data-to>Get involved</a>
    </nav>
    <div class="hdr-right ir" data-beat="560"><a href="#give" data-to class="hdr-contact">Donate</a>
      <button type="button" class="mm-btn" aria-expanded="false" aria-controls="menu-panel" aria-label="Open menu"><span class="mm-bars"><span class="mm-bar t"></span><span class="mm-bar b"></span></span></button></div>
  </header>
'''
r('  <!-- ======================================================== STAGE -->\n',hdr)
r('<span class="sr-only">Loading the statue</span>','<span class="sr-only">Loading</span>')
r('<p class="ld-brand">Laocoön</p>','<p class="ld-brand">Burlington Brotherhood</p>')
r('font-size:clamp(44px,6vw,80px);line-height:1;letter-spacing:0.04em','font-size:clamp(30px,5vw,64px);line-height:1;letter-spacing:0.02em')
r('font-size:10px;font-weight:400;letter-spacing:2px','font-size:14px;font-weight:400;letter-spacing:1px',0)
cut('    <main>','    </main>',f'''    <main>
      <section id="slide-1" class="slide s-full">
        <h1 id="s1-title" class="title gl-l" aria-label="Burlington Brotherhood" data-lines="Burlington|Brotherhood"></h1>
        <p id="s1-words" class="copy gl-l"><span>College</span> <span>Culture</span> <span>Community</span></p>
      </section>
      <figure id="slide-1-img"><div class="img-wrap"><img alt="Group portrait of the Burlington Brotherhood: fourteen men in suits, six seated and eight standing" decoding="async" src="{P}BB_FormalGroup.jpg"></div></figure>
      <figure id="pics-2" class="pics"><div class="img-wrap g1"><img alt="Graduates in red caps and gowns on stage" decoding="async" src="{P}scholarships.jpg"></div><div class="img-wrap g2"><img alt="Smiling young man in glasses, a dark jacket and a bow tie" decoding="async" src="{P}1151.jpeg"></div><div class="img-wrap g3"><img alt="Graduate in a blue cap and gown with a man in a suit beside him" decoding="async" src="{P}mentoring.jpg"></div></figure>
      <section id="slide-2" class="slide s-full">
        <h2 id="s2-title" class="title gl-l" aria-label="College" data-lines="College"></h2>
        <p id="s2-copy" class="copy gl-l mw-copy s2-copy mw-lg col">A college education opens doors that would otherwise stay closed. Our scholarship program helps young people walk through them.</p>
      </section>
      <figure id="pics-3" class="pics"><div class="img-wrap g1"><img alt="Five adults, one holding a small child, in front of a crowd at a Christmas event" decoding="async" src="{P}christmas.jpg"></div><div class="img-wrap g2"><img alt="A man in a suit speaking with a group of boys" decoding="async" src="{P}summit.jpg"></div><div class="img-wrap g3"><img alt="Young people raking and bagging leaves together" decoding="async" src="{P}cleanup.jpg"></div></figure>
      <section id="slide-3" class="slide s-inset col">
        <h2 class="title nowrap" aria-label="Community" data-lines="Community"></h2>
        <p class="copy mw-copy mw-lg mw-none">Our support network, our pool of inspiration, and our chance to serve and encourage one another.</p>
      </section>
      <figure id="pics-4" class="pics"><div class="img-wrap g1"><img alt="A singer in a shimmering blue shirt performing on stage" decoding="async" src="{G}g22.JPG"></div><div class="img-wrap g2"><img alt="A smiling couple in front of festival tents" decoding="async" src="{G}g02.JPG"></div><div class="img-wrap g3"><img alt="A smiling man in a white straw hat" decoding="async" src="{G}g01.JPG"></div></figure>
      <section id="slide-4" class="slide s-inset">
        <h2 class="title" aria-label="Culture" data-lines="Culture"></h2>
        <p class="copy mw-copy mw-lg mw-none">Culture shapes our values, our hopes and the way we see the world. Every summer we celebrate it together on the riverfront.</p>
      </section>
      <button type="button" id="cue"><span>Scroll down to explore</span><svg viewBox="0 0 16 20" width="14" height="18" aria-hidden="true"><path d="M8 1v17M1.5 11.5 8 18l6.5-6.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
''')
r('<canvas id="webgl" aria-hidden="true"></canvas>\n</div>','<canvas id="webgl" aria-hidden="true"></canvas>\n</div>\n'+read('after.html').replace('IMG/',P).replace('LOGO',logo))
r('<div id="story">','<div id="story"><span id="top"></span>')
r('{ range: SLIDE_RANGES.bronze, ...slideEls("slide-1") }','{ range: SLIDE_RANGES.bronze, ...slideEls("slide-1"), image: document.getElementById("slide-1-img") }')
# story timing: each chapter follows the last with almost no empty scroll, and the College pictures arrive one by one
r('#story{min-height:900vh}','#story{min-height:800vh}')
r(', image: document.getElementById("slide-2-img")','')
r('{ bronze: [-0.1, 0.12], marble: [0.28, 0.4], fluid: [0.56, 0.68], digital: [0.84, 1.05] }','{ bronze: [-0.1, 0.11], marble: [0.125, 0.41], fluid: [0.425, 0.7], digital: [0.715, 1.05] }')
r('const NAV_TARGETS = [0.0, 0.34, 0.62, 0.94];','''const NAV_TARGETS = [0.0, 0.33, 0.62, 0.92];
const PICTURE_STEP = 0.065; // scroll between one picture and the next
// Chapter weights for the camera: they cross-fade, so one chapter's framing always blends straight into the next.
const ramp = (s, a, b) => { const t = Math.max(0, Math.min(1, (s - a) / (b - a))); return t * t * (3 - 2 * t); };
const weights = (s) => {
  const a = ramp(s, 0.07, 0.15), b = ramp(s, 0.385, 0.46), c = ramp(s, 0.675, 0.75);
  return { open: 1 - a, coll: a - b, comm: b - c, cult: c };
};
// Orbit position per scroll position: turns quickly between chapters and slowly while there is something to read.
const ORBIT = [[0, 0], [0.07, 0.04], [0.15, 0.31], [0.385, 0.39], [0.46, 0.58], [0.675, 0.66], [0.75, 0.88], [1, 1]];
const orbit = (s) => {
  const x = Math.max(0, Math.min(1, s)), i = Math.max(1, ORBIT.findIndex((k) => k[0] >= x)), [a, u] = ORBIT[i - 1], [b, v] = ORBIT[i];
  return u + (v - u) * (x - a) / (b - a);
};''')
r('const dashProgress = (s, i) => Math.max(0, Math.min(1, (s - i * 0.25) / 0.25));','const DASHES = [0, 0.12, 0.42, 0.71, 1];\nconst dashProgress = (s, i) => Math.max(0, Math.min(1, (s - DASHES[i]) / (DASHES[i + 1] - DASHES[i])));')
r('/* ============================================================ grid dots + story dashes */','''const pictures = [["#pics-2", SLIDE_RANGES.marble], ["#pics-3", SLIDE_RANGES.fluid], ["#pics-4", SLIDE_RANGES.digital]]
  .map(([id, range]) => ({ range, els: [...document.querySelectorAll(id + " .img-wrap")] }));
listeners.add((scroll) => pictures.forEach(({ range, els }) => {
  const here = isActive(scroll, range) && slidesOpen;
  els.forEach((e, i) => e.classList.toggle("on", here && scroll >= range[0] + i * PICTURE_STEP));
}));

/* ============================================================ scroll note: on the opening screen, and again whenever someone pauses in the intro */
const cue = document.getElementById("cue"), cueText = cue.firstElementChild;
let lastScroll = performance.now();
window.addEventListener("scroll", () => { lastScroll = performance.now(); }, { passive: true });
setInterval(() => {
  const y = window.scrollY, s = y / storyMax(), opening = s < 0.02;
  const show = slidesOpen && s < 1.02 && (opening || performance.now() - lastScroll > 2200);
  if (show && !cue.classList.contains("on")) {
    cue.classList.toggle("open", opening);
    cueText.textContent = opening ? "Scroll down to explore" : "Keep scrolling";
  }
  cue.classList.toggle("on", show && cue.classList.contains("open") === opening);
}, 150);
cue.addEventListener("click", () => {
  const next = NAV_TARGETS.find((t) => t > window.scrollY / storyMax() + 0.04);
  if (next === undefined) goTo("#scholarship"); else lenis.scrollTo(storyMax() * next, { duration: 2.4 });
});

/* ============================================================ grid dots + story dashes */''')
r('Math.min(1.0, currentScroll / 0.28)','Math.min(1.0, orbit(currentScroll) / 0.28)')
r('family=Italiana&family=Outfit:wght@300;400;600&','family=Cinzel:wght@500;700&')
r('--font-display:"Italiana",serif','--font-display:Cinzel,"Trajan Pro",Georgia,serif'); r('--font-sans:"Outfit",sans-serif','--font-sans:Cinzel,"Trajan Pro",Georgia,serif')
# phone menu
cut('  <ol class="mp-list">','</nav>\n\n<script>','''  <ol class="mp-list">
    <li class="mp-item"><a class="mp-link" href="#slide-2" data-chapter="1"><span class="mp-label">College</span></a></li>
    <li class="mp-item"><a class="mp-link" href="#slide-3" data-chapter="2"><span class="mp-label">Community</span></a></li>
    <li class="mp-item"><a class="mp-link" href="#slide-4" data-chapter="3"><span class="mp-label">Culture</span></a></li>
    <li class="mp-item"><a class="mp-link" href="#scholarship" data-sec><span class="mp-label">Scholarship</span></a></li>
    <li class="mp-item"><a class="mp-link" href="#work" data-sec><span class="mp-label">What we do</span></a></li>
    <li class="mp-item"><a class="mp-link" href="#join" data-sec><span class="mp-label">Get involved</span></a></li>
  </ol>
  <div class="mp-item mp-contact-wrap"><a href="#give" data-sec class="mp-contact">Donate</a></div>
''')
r('clamp(44px,13vw,64px)','clamp(38px,11vw,56px)')
r('padding-left:40px}\n.mp-contact{','padding-left:0}\n.mp-contact{')
s=s.replace('Open chapters','Open menu').replace('Close chapters','Close menu')
# replaces the statue preloader: if the CDN scripts never run, show the page anyway
cut('<script>\n/* ============================================================ the statue','<script type="module">','''<script>
setTimeout(function(){ if(window.lenis) return; var l=document.getElementById("loader"); if(l) l.remove();
  document.querySelectorAll(".ir").forEach(function(e){e.classList.add("on")});
  document.getElementById("s1-title").textContent="Burlington Brotherhood";
  document.querySelectorAll("#slide-1 .copy,#slide-1-img").forEach(function(e){e.classList.add("on")});
  document.getElementById("story").style.minHeight="100vh"; },9000);
</script>

''')
cut('const ASSET_BASE_URL','/* ====','')
# story progress is measured over the story wrapper, not the whole page
r('  const maxScroll = document.documentElement.scrollHeight - window.innerHeight;\n  target = maxScroll > 0 ? window.scrollY / maxScroll : 0;','  const maxScroll = storyMax();\n  target = maxScroll > 0 ? Math.min(1, window.scrollY / maxScroll) : 0;')
r('  const maxScroll = document.documentElement.scrollHeight - window.innerHeight;','  const maxScroll = storyMax();')
r('let target = 0, current = 0;','const storyEl = document.getElementById("story");\nconst storyMax = () => storyEl.offsetHeight - window.innerHeight;\nlet target = 0, current = 0;')
r('/* ============================================================ the intro: loader','''const goTo = (hash) => lenis.scrollTo(hash, { offset: -70, duration: 1.6 });
document.querySelectorAll("[data-to]").forEach((a) => a.addEventListener("click", (e) => { e.preventDefault(); goTo(a.getAttribute("href")); }));
document.querySelector('.hdr-brand').addEventListener("click", (e) => { e.preventDefault(); lenis.scrollTo(0, { duration: 1.6 }); });
const hdrEl = document.getElementById("hdr");
listeners.add(() => hdrEl.classList.toggle("solid", window.scrollY > storyMax() + window.innerHeight - 90));

/* ============================================================ the intro: loader''')
r('  panel.querySelectorAll("[data-chapter]")','''  panel.querySelectorAll("[data-sec]").forEach((a) => a.addEventListener("click", (e) => {
    e.preventDefault(); setOpen(false); setTimeout(() => goTo(a.getAttribute("href")), 80);
  }));
  panel.querySelectorAll("[data-chapter]")''')
cut('const sceneFail = (err)','const nextTask','const sceneFail = (err) => { console.error("3D scene unavailable", err); loader.setSceneReady(); };\n\n')
r('function initLaocoon(THREE, GLTFLoader, DRACOLoader, canvas,','function initScene(THREE, canvas,')
r('initLaocoon(THREE, GLTFLoader, DRACOLoader, document','initScene(THREE, document')
r('    import("three/examples/jsm/loaders/GLTFLoader.js"),\n    import("three/examples/jsm/loaders/DRACOLoader.js"),\n','')
r('([THREE, { GLTFLoader }, { DRACOLoader }])','([THREE])')
r('let gltfModel, modelPivot, mixer;','let modelPivot;\n  const keys = [];')
r('    if (mixer) {\n      mixer.update(deltaTime);\n    }\n\n','')
r('  loadModel();\n','  buildKeys();\n')
cut('  // The bronze horse','  // The statue joins',read('keys.js')+'\n')
r('    // Sparks: rise, sway','''    // Keys sway on the ring, more while scrolling; the chapter's key warms up
    {
      const time = timer.getElapsed();
      const v = Math.min(1, Math.abs(targetScroll - currentScroll) * 5);
      const chapter = Math.round(orbit(currentScroll) * 3) - 1;
      keys.forEach((k, i) => {
        const sway = reduced() ? 0 : Math.sin(time * 0.9 + i * 1.7) * (0.025 + v * 0.09);
        k.group.rotation.z = k.z + sway;
        k.group.rotation.x = k.x + sway * 0.6;
        k.mat.emissiveIntensity += ((i === chapter ? 0.05 : 0) - k.mat.emissiveIntensity) * 0.05;
      });
    }

    // Sparks: rise, sway''')
r('    camera.lookAt(targetLookAt);\n','''    camera.lookAt(targetLookAt);

    // Wide screens: slide the picture sideways so the keys clear each chapter's text
    {
      const { open, coll, comm, cult } = weights(currentScroll), W = sizes.width, H = sizes.height;
      const side = (W >= 1280 ? -0.35 * coll + 0.36 * comm - 0.31 * cult : -0.3 * coll - 0.3 * comm - 0.28 * cult) * (W >= 1024 ? framing.shiftX : 0);
      // Opening screen: make room for the group photo. Landscape moves the keys right; portrait fits them between title and photo.
      let zoom = 1, ox = side * W, oy = 0;
      if (open > 0) {
        if (W / H >= 1.3) { ox -= (W >= 1280 ? 0.225 : W >= 1024 ? 0.15 : 0.13) * W * open; if (W < 1280) zoom -= 0.16 * open; }
        else {
          const top = titleEl.getBoundingClientRect().bottom, room = photoEl.offsetTop + photoEl.offsetHeight * 0.1 - top;
          const fit = Math.min(1, room * 0.94 / (0.46 * H));
          zoom -= (1 - fit) * open;
          oy += (H / 2 - 0.057 * H * fit - (top + room / 2)) * open;
        }
      }
      // Portrait: fit the keys between each chapter's pictures and its title.
      [coll, comm, cult].forEach((w, i) => {
        if (w <= 0) return;
        if (W / H < 1.3) {
          const top = Math.max(...chapters[i].pics.map((e) => e.offsetTop + e.offsetHeight * 0.95)), room = chapters[i].title.getBoundingClientRect().top - top;
          const fit = Math.min(1, room * 0.94 / (0.52 * H));
          zoom -= (1 - fit) * w;
          oy += (H / 2 - 0.057 * H * fit - (top + room / 2)) * w;
        } else if (W < 1024) ox -= (i ? 0.24 : 0.2) * W * w;
      });
      camera.zoom = zoom;
      camera.setViewOffset(W, H, ox, oy, W, H);
    }
''')

# ---- palette: royal blue and white, gold keys
r('--stage:#000000','--stage:#0d2f8a'); r('--cream:#fff6ed','--cream:#ffffff'); r('--copy-ink:#d1d5db','--copy-ink:#eaf0ff')
r('content="#000000"','content="#ffffff"')
s=re.sub(r'rgba\(0,0,0,(0\.85|0\.55|0)\)',r'rgba(9,32,104,\1)',s)
def vec(n,v):
    global s
    s,k=re.subn(r'(vec3 '+n+r'\s*= )vec3\([^)]*\)',r'\1vec3('+v+')',s); assert k==1,n
vec('c0_shadow','0.035, 0.125, 0.42'); vec('c0_wave1','0.085, 0.27, 0.72'); vec('c0_wave2','0.055, 0.19, 0.57'); vec('c0_crest','0.45, 0.42, 0.34')
vec('c1_shadow','0.025, 0.10, 0.36'); vec('c1_wave1','0.10, 0.33, 0.80'); vec('c1_wave2','0.05, 0.20, 0.60'); vec('c1_crest','0.45, 0.41, 0.32')
# white folds stay bright up top and settle toward the text
r('color += colCrest * crest * 1.4;','color += colCrest * crest * 1.4 * mix(0.12, 1.0, smoothstep(-0.12, 0.38, uv.y));')
r('new THREE.FogExp2("#000000", 0.01)','new THREE.FogExp2("#0d2f8a", 0.004)')
r('colors[i * 3 + 1] = 0.4 + Math.random() * 0.15;\n        colors[i * 3 + 2] = 0.05 + Math.random() * 0.1;','colors[i * 3 + 1] = 0.8 + Math.random() * 0.1;\n        colors[i * 3 + 2] = 0.4 + Math.random() * 0.15;')
r('new THREE.DirectionalLight("#e3f2ff", 10.0)','new THREE.DirectionalLight("#ffb63a", 2.6)')

# Motion runs on elapsed time, not frame count, and the camera always stays on its circle around the keys
r('  current += (target - current) * 0.025;','  const tn = performance.now(), dt = Math.min(1, (tn - lastTick) / 1000); lastTick = tn;\n  current += (target - current) * (1 - Math.pow(0.96, dt * 60));')
r('let target = 0, current = 0;','let target = 0, current = 0, lastTick = performance.now();')
r('    const phi = currentScroll * Math.PI * 2.0;','    camScroll += (orbit(currentScroll) - camScroll) * (1 - Math.pow(0.96, Math.min(1, deltaTime) * 60));\n    const phi = camScroll * Math.PI * 2.0;')
r('  let modelInScene = false;','  let modelInScene = false;\n  const titleEl = document.getElementById("s1-title"), photoEl = document.getElementById("slide-1-img"),\n    chapters = [2, 3, 4].map((n) => ({ pics: [...document.querySelectorAll("#pics-" + n + " .img-wrap")], title: document.querySelector("#slide-" + n + " .title") }));\n  let camScroll = 0;')
r('camera.position.lerp(targetPos, 0.025);','camera.position.copy(targetPos);')
r('Math.sin(currentScroll * Math.PI)','Math.sin(camScroll * Math.PI)',2)
# ---- the intro's background carries on behind the whole site; the keys and the last chapter scroll away with the intro
r('const storyMax = () =>','''const stageEl = document.getElementById("stage");
// How far the page has moved past the intro, in pixels.
const pastStory = () => Math.max(0, window.scrollY - storyMax());
const storyMax = () =>''')
r('    timer.update(timestamp);\n','''    // Below the intro nothing but the slow background moves, so every other frame is enough unless the page is scrolling.
    past = pastStory();
    if (past > sizes.height && !resized && performance.now() - lastScroll > 200 && (skip = !skip)) return;
    resized = false;
    timer.update(timestamp);
    if (readySent && past !== lastPast) {
      stageEl.style.transform = past ? `translateY(${-past}px)` : "";
      stageEl.style.visibility = past > sizes.height * 1.1 ? "hidden" : "";
      scrim.style.opacity = past ? Math.max(0, 1 - past / (sizes.height * 0.12)) : ""; // no hard edge where the intro ends
      lastPast = past;
    }
''')
r('  let camScroll = 0;','  const scrim = document.querySelector(".scrim-bottom");\n  let camScroll = 0, past = 0, lastPast = 0, skip = false, resized = false;')
r('  function onWindowResize() {\n','  function onWindowResize() {\n    resized = true;\n')
r('chapters[i].title.getBoundingClientRect().top - top','chapters[i].title.getBoundingClientRect().top + lastPast - top')
r('      camera.setViewOffset(W, H, ox, oy, W, H);\n','''      camera.setViewOffset(W, H, ox, oy, W, H);
      if (modelPivot) {
        modelPivot.visible = past < H * 1.1;
        const up = past / H * 2 * camera.position.distanceTo(targetLookAt) * Math.tan(Math.PI * 25 / 180) / zoom;
        modelPivot.position.set(0, -0.3, 0).addScaledVector(new THREE.Vector3(0, 1, 0).applyQuaternion(camera.quaternion), up);
      }
''')
r('shaderUniforms.uScroll.value = currentScroll;','shaderUniforms.uScroll.value = currentScroll + past / (sizes.height * 12);\n    shaderUniforms.uCalm.value = Math.min(1, past / (sizes.height * 0.8));')
r('    uScroll: { value: 0 },','    uScroll: { value: 0 },\n    uCalm: { value: 0 },')
r('        uniform float uScroll;','        uniform float uScroll;\n        uniform float uCalm; // 1 below the intro: softer white folds, so text stays easy to read')
r('smoothstep(-0.12, 0.38, uv.y));','smoothstep(-0.12, 0.38, uv.y)) * mix(1.0, 0.4, uCalm);')

# ---- "What we do" photo reel
assert s.count('</body>')==1; s=s.replace('</body>','<script>\n'+read('reel.js')+read('stack.js')+'</script>\n</body>')
(HERE.parent/'index.html').write_text(s,encoding='utf-8',newline='\n')

# Online version: asks search engines to stay away while this is a draft.
# At launch set DRAFT = False.
DRAFT = True
web=s
if DRAFT:
    assert web.count('<title>')==1
    web=web.replace('<title>','<meta name="robots" content="noindex, nofollow">\n<title>')
(HERE.parent/'public').mkdir(exist_ok=True)
(HERE.parent/'public'/'index.html').write_text(web,encoding='utf-8',newline='\n')
print('Wrote index.html and public/index.html')
