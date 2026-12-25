  // The Brotherhood's three keys on their ring, after the logo. Modelled in code, no download.
  function buildKeys() {
    // reflections: a dark room with a warm panel, a cool panel and a soft top light
    const room = new THREE.Scene();
    const panel = (color, k, w, h, x, y, z) => {
      const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(color).multiplyScalar(k), side: THREE.DoubleSide }));
      m.position.set(x, y, z); m.lookAt(0, 0, 0); room.add(m);
    };
    room.background = new THREE.Color("#2a1a06");
    panel("#ffe9c0", 5, 3, 7, 6, 2, 3);
    panel("#fff4dc", 3.4, 2, 7, -6, 1, -3);
    panel("#ffc860", 2.2, 5, 2, -3, -4, 4);
    panel("#ffffff", 3, 5, 1.2, 0, 6, 0);
    panel("#ffe6c8", 2.5, 1, 6, 1, 0, -7);
    const pm = new THREE.PMREMGenerator(renderer);
    const env = pm.fromScene(room, 0.03).texture;
    pm.dispose();

    // worn surface: soft blotches and fine scratches
    const c = document.createElement("canvas"); c.width = c.height = 512;
    const g = c.getContext("2d"); g.fillStyle = "#8a8a8a"; g.fillRect(0, 0, 512, 512);
    for (let i = 0; i < 900; i++) {
      const x = Math.random() * 512, y = Math.random() * 512, q = 4 + Math.random() * 26, d = Math.random() < 0.5;
      const gr = g.createRadialGradient(x, y, 0, x, y, q);
      gr.addColorStop(0, d ? "rgba(40,40,40,.28)" : "rgba(225,225,225,.22)"); gr.addColorStop(1, "rgba(128,128,128,0)");
      g.fillStyle = gr; g.fillRect(x - q, y - q, q * 2, q * 2);
    }
    g.lineWidth = 0.7;
    for (let i = 0; i < 260; i++) {
      const x = Math.random() * 512, y = Math.random() * 512, a = Math.random() * 6.3, l = 8 + Math.random() * 40;
      g.strokeStyle = Math.random() < 0.5 ? "rgba(255,255,255,.35)" : "rgba(0,0,0,.35)";
      g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(a) * l, y + Math.sin(a) * l); g.stroke();
    }
    const worn = new THREE.CanvasTexture(c);
    worn.wrapS = worn.wrapT = THREE.RepeatWrapping; worn.anisotropy = 8;

    const metal = (color) => new THREE.MeshStandardMaterial({
      color, metalness: 1, roughness: 0.42, roughnessMap: worn, bumpMap: worn, bumpScale: 0.6,
      envMap: env, envMapIntensity: 0.95, emissive: "#ffb52e", emissiveIntensity: 0,
    });
    const mesh = (geo, mat, parent, x = 0, y = 0, z = 0) => {
      const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; parent.add(m); return m;
    };

    const statue = new THREE.Group();
    const R = 0.66;
    mesh(new THREE.TorusGeometry(R, 0.042, 24, 140), metal("#efbb4e"), statue, 0, R, 0);

    // profile of the shaft: collars at the neck, a bead, and a rounded tip
    const V = (x, y) => new THREE.Vector2(x, y);
    const shaft = new THREE.LatheGeometry([
      V(0, -0.40), V(0.075, -0.40), V(0.085, -0.43), V(0.085, -0.46), V(0.06, -0.48), V(0.06, -0.50), V(0.125, -0.52), V(0.135, -0.55), V(0.125, -0.58),
      V(0.07, -0.60), V(0.07, -0.63), V(0.1, -0.65), V(0.1, -0.68), V(0.066, -0.71), V(0.062, -1.45), V(0.082, -1.47), V(0.082, -1.51), V(0.062, -1.53),
      V(0.062, -2.12), V(0.05, -2.17), V(0.025, -2.195), V(0, -2.2),
    ], 40);
    // three different bits, so each key opens a different door
    const bits = [
      [[0, 0], [0.4, 0], [0.4, -0.14], [0.24, -0.14], [0.24, -0.24], [0.4, -0.24], [0.4, -0.42], [0, -0.42]],
      [[0, 0], [0.42, 0], [0.42, -0.44], [0.28, -0.44], [0.28, -0.3], [0.16, -0.3], [0.16, -0.44], [0, -0.44]],
      [[0, 0], [0.3, 0], [0.3, -0.1], [0.42, -0.1], [0.42, -0.2], [0.2, -0.2], [0.2, -0.27], [0.42, -0.27], [0.42, -0.42], [0, -0.42]],
    ];
    [["#e0a32f", -0.46, 0.2, 0.75, -0.42], ["#f2c057", 0.02, -0.16, -0.35, 0], ["#d99a2b", 0.44, 0.16, -1.15, 0.42]].forEach(([color, z, x, yaw, th], i) => {
      const mat = metal(color);
      const group = new THREE.Group();
      group.position.set(R * Math.sin(th), R * (1 - Math.cos(th)), 0);
      group.rotation.set(x, 0, z);
      const key = new THREE.Group(); key.rotation.y = yaw; group.add(key);
      const loop = new THREE.TorusGeometry(0.165, 0.052, 20, 64);
      mesh(loop, mat, key); mesh(loop, mat, key, -0.175, -0.27); mesh(loop, mat, key, 0.175, -0.27);
      mesh(new THREE.SphereGeometry(0.085, 28, 20), mat, key, 0, -0.18).scale.z = 0.8;
      mesh(shaft, mat, key);
      const sh = new THREE.Shape(bits[i].map(([a, b]) => V(a, b)));
      const geo = new THREE.ExtrudeGeometry(sh, { depth: 0.06, bevelEnabled: true, bevelSize: 0.012, bevelThickness: 0.012, bevelSegments: 3 });
      const bitMat = metal(color); bitMat.roughness = 0.8; bitMat.envMapIntensity = 0.7;
      mesh(geo, bitMat, key, 0.04, -1.6, -0.03);
      statue.add(group);
      keys.push({ group, mat, x, z });
    });

    const box = new THREE.Box3().setFromObject(statue);
    statue.position.sub(box.getCenter(new THREE.Vector3()));
    modelPivot = new THREE.Group();
    modelPivot.add(statue);
    modelPivot.scale.setScalar(0.85);
    modelPivot.position.y = -0.3;
    hooks.onProgress?.(0.8);
    void addStatue(modelPivot);
  }
