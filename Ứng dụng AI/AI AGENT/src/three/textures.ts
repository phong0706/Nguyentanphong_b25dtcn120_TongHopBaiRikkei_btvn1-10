import * as THREE from 'three';

function mulberry32(seed: number): () => number {
  let a = seed >>> 0;
  return () => {
    a |= 0;
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function makeCanvas(width: number, height: number): [HTMLCanvasElement, CanvasRenderingContext2D] {
  const canvas = document.createElement('canvas');
  canvas.width = width;
  canvas.height = height;
  const ctx = canvas.getContext('2d');
  if (!ctx) {
    throw new Error('Could not acquire 2D context for procedural texture.');
  }
  return [canvas, ctx];
}

function finalizeTexture(
  canvas: HTMLCanvasElement,
  options: { repeat?: [number, number]; srgb?: boolean } = {}
): THREE.CanvasTexture {
  const tex = new THREE.CanvasTexture(canvas);
  tex.wrapS = THREE.RepeatWrapping;
  tex.wrapT = THREE.RepeatWrapping;
  if (options.repeat) {
    tex.repeat.set(options.repeat[0], options.repeat[1]);
  }
  tex.colorSpace = options.srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace;
  tex.anisotropy = 4;
  tex.needsUpdate = true;
  return tex;
}

export interface MaterialTextureLibrary {
  oakMap: THREE.CanvasTexture;
  oakBump: THREE.CanvasTexture;
  oakRough: THREE.CanvasTexture;
  brassMap: THREE.CanvasTexture;
  brassRough: THREE.CanvasTexture;
  velvetMap: THREE.CanvasTexture;
  velvetBump: THREE.CanvasTexture;
  leatherMap: THREE.CanvasTexture;
  leatherBump: THREE.CanvasTexture;
  pineMap: THREE.CanvasTexture;
  pineBump: THREE.CanvasTexture;
  barkMap: THREE.CanvasTexture;
  barkBump: THREE.CanvasTexture;
  snowMap: THREE.CanvasTexture;
  snowBump: THREE.CanvasTexture;
  snowRough: THREE.CanvasTexture;
  plasterMap: THREE.CanvasTexture;
  plasterBump: THREE.CanvasTexture;
  compassMap: THREE.CanvasTexture;
  snowflakeAlpha: THREE.CanvasTexture;
  dispose: () => void;
}

export function createProceduralTextureLibrary(): MaterialTextureLibrary {
  const textures: THREE.CanvasTexture[] = [];
  const track = (t: THREE.CanvasTexture) => {
    textures.push(t);
    return t;
  };

  // 1. Aged Oak Wood (albedo, bump, roughness)
  const [oakC, oakCtx] = makeCanvas(512, 512);
  const [oakBC, oakBCtx] = makeCanvas(512, 512);
  const [oakRC, oakRCtx] = makeCanvas(512, 512);
  {
    const rand = mulberry32(1843);
    oakCtx.fillStyle = '#472E1D';
    oakCtx.fillRect(0, 0, 512, 512);
    oakBCtx.fillStyle = '#808080';
    oakBCtx.fillRect(0, 0, 512, 512);
    oakRCtx.fillStyle = '#9C9C9C';
    oakRCtx.fillRect(0, 0, 512, 512);

    for (let i = 0; i < 420; i++) {
      const y = rand() * 512;
      const h = 1 + rand() * 3.5;
      const shade = rand();
      oakCtx.fillStyle =
        shade > 0.55
          ? `rgba(94, 63, 39, ${0.14 + rand() * 0.24})`
          : `rgba(34, 20, 12, ${0.18 + rand() * 0.28})`;
      oakCtx.beginPath();
      oakCtx.moveTo(0, y);
      const waveAmp = 2 + rand() * 7;
      const freq = 0.008 + rand() * 0.015;
      const phase = rand() * Math.PI * 2;
      for (let x = 0; x <= 512; x += 16) {
        oakCtx.lineTo(x, y + Math.sin(x * freq + phase) * waveAmp);
      }
      oakCtx.lineTo(512, y + h);
      oakCtx.lineTo(0, y + h);
      oakCtx.closePath();
      oakCtx.fill();

      const bVal = Math.floor(96 + shade * 68);
      oakBCtx.strokeStyle = `rgba(${bVal},${bVal},${bVal},0.35)`;
      oakBCtx.lineWidth = h * 0.7;
      oakBCtx.beginPath();
      oakBCtx.moveTo(0, y);
      for (let x = 0; x <= 512; x += 32) {
        oakBCtx.lineTo(x, y + Math.sin(x * freq + phase) * waveAmp);
      }
      oakBCtx.stroke();

      const rVal = Math.floor(135 + (1 - shade) * 70);
      oakRCtx.strokeStyle = `rgba(${rVal},${rVal},${rVal},0.32)`;
      oakRCtx.lineWidth = h;
      oakRCtx.beginPath();
      oakRCtx.moveTo(0, y);
      oakRCtx.lineTo(512, y);
      oakRCtx.stroke();
    }
    // Subtle wood knots
    for (let k = 0; k < 4; k++) {
      const kx = 60 + rand() * 392;
      const ky = 60 + rand() * 392;
      const kr = 12 + rand() * 18;
      const grad = oakCtx.createRadialGradient(kx, ky, 2, kx, ky, kr);
      grad.addColorStop(0, 'rgba(26, 15, 8, 0.75)');
      grad.addColorStop(0.6, 'rgba(56, 35, 20, 0.35)');
      grad.addColorStop(1, 'rgba(56, 35, 20, 0)');
      oakCtx.fillStyle = grad;
      oakCtx.save();
      oakCtx.scale(1.6, 0.7);
      oakCtx.beginPath();
      oakCtx.arc(kx / 1.6, ky / 0.7, kr, 0, Math.PI * 2);
      oakCtx.fill();
      oakCtx.restore();
    }
  }
  const oakMap = track(finalizeTexture(oakC, { repeat: [2, 2], srgb: true }));
  const oakBump = track(finalizeTexture(oakBC, { repeat: [2, 2] }));
  const oakRough = track(finalizeTexture(oakRC, { repeat: [2, 2] }));

  // 2. Brushed Antique Brass (albedo, roughness)
  const [brC, brCtx] = makeCanvas(512, 512);
  const [brRC, brRCtx] = makeCanvas(512, 512);
  {
    const rand = mulberry32(2026);
    const bg = brCtx.createLinearGradient(0, 0, 512, 512);
    bg.addColorStop(0, '#CBB077');
    bg.addColorStop(0.5, '#B79557');
    bg.addColorStop(1, '#9E7D44');
    brCtx.fillStyle = bg;
    brCtx.fillRect(0, 0, 512, 512);

    brRCtx.fillStyle = '#585858';
    brRCtx.fillRect(0, 0, 512, 512);

    for (let i = 0; i < 900; i++) {
      const y = rand() * 512;
      const bright = rand() > 0.45;
      brCtx.strokeStyle = bright
        ? `rgba(238, 214, 158, ${0.08 + rand() * 0.14})`
        : `rgba(88, 65, 31, ${0.08 + rand() * 0.14})`;
      brCtx.lineWidth = 0.6 + rand() * 1.4;
      brCtx.beginPath();
      brCtx.moveTo(0, y);
      brCtx.lineTo(512, y + (rand() - 0.5) * 4);
      brCtx.stroke();

      const rv = Math.floor(60 + rand() * 68);
      brRCtx.strokeStyle = `rgba(${rv},${rv},${rv},0.28)`;
      brRCtx.beginPath();
      brRCtx.moveTo(0, y);
      brRCtx.lineTo(512, y);
      brRCtx.stroke();
    }
    // Gentle patina mottling
    for (let p = 0; p < 36; p++) {
      const px = rand() * 512;
      const py = rand() * 512;
      const pr = 18 + rand() * 44;
      const g = brCtx.createRadialGradient(px, py, 2, px, py, pr);
      g.addColorStop(0, 'rgba(78, 59, 28, 0.16)');
      g.addColorStop(1, 'rgba(78, 59, 28, 0)');
      brCtx.fillStyle = g;
      brCtx.beginPath();
      brCtx.arc(px, py, pr, 0, Math.PI * 2);
      brCtx.fill();
    }
  }
  const brassMap = track(finalizeTexture(brC, { repeat: [1, 1], srgb: true }));
  const brassRough = track(finalizeTexture(brRC, { repeat: [1, 1] }));

  // 3. Crimson Velvet (albedo, micro-fiber bump)
  const [velC, velCtx] = makeCanvas(512, 512);
  const [velBC, velBCtx] = makeCanvas(512, 512);
  {
    const rand = mulberry32(1931);
    velCtx.fillStyle = '#8F2123';
    velCtx.fillRect(0, 0, 512, 512);
    velBCtx.fillStyle = '#808080';
    velBCtx.fillRect(0, 0, 512, 512);

    // Subtle fabric pile clouding
    for (let i = 0; i < 65; i++) {
      const x = rand() * 512;
      const y = rand() * 512;
      const r = 24 + rand() * 56;
      const g = velCtx.createRadialGradient(x, y, 2, x, y, r);
      g.addColorStop(
        0,
        rand() > 0.5 ? 'rgba(176, 52, 55, 0.14)' : 'rgba(84, 15, 18, 0.18)'
      );
      g.addColorStop(1, 'rgba(143, 33, 35, 0)');
      velCtx.fillStyle = g;
      velCtx.beginPath();
      velCtx.arc(x, y, r, 0, Math.PI * 2);
      velCtx.fill();
    }

    // Fine weave flecks
    for (let i = 0; i < 4800; i++) {
      const x = rand() * 512;
      const y = rand() * 512;
      const v = Math.floor(105 + rand() * 50);
      velBCtx.fillStyle = `rgba(${v},${v},${v},0.42)`;
      velBCtx.fillRect(x, y, 2, 1.5);
      velCtx.fillStyle =
        rand() > 0.5 ? 'rgba(190, 70, 72, 0.08)' : 'rgba(60, 12, 14, 0.10)';
      velCtx.fillRect(x, y, 2, 2);
    }
  }
  const velvetMap = track(finalizeTexture(velC, { repeat: [3, 3], srgb: true }));
  const velvetBump = track(finalizeTexture(velBC, { repeat: [3, 3] }));

  // 4. Bridle Leather (albedo, bump)
  const [leC, leCtx] = makeCanvas(512, 512);
  const [leBC, leBCtx] = makeCanvas(512, 512);
  {
    const rand = mulberry32(1866);
    leCtx.fillStyle = '#251811';
    leCtx.fillRect(0, 0, 512, 512);
    leBCtx.fillStyle = '#787878';
    leBCtx.fillRect(0, 0, 512, 512);

    for (let i = 0; i < 3600; i++) {
      const x = rand() * 512;
      const y = rand() * 512;
      const r = 1.5 + rand() * 2.8;
      const lum = Math.floor(95 + rand() * 65);
      leBCtx.fillStyle = `rgba(${lum},${lum},${lum},0.45)`;
      leBCtx.beginPath();
      leBCtx.arc(x, y, r, 0, Math.PI * 2);
      leBCtx.fill();

      leCtx.fillStyle =
        rand() > 0.5 ? 'rgba(56, 38, 25, 0.25)' : 'rgba(18, 11, 7, 0.28)';
      leCtx.beginPath();
      leCtx.arc(x, y, r, 0, Math.PI * 2);
      leCtx.fill();
    }
  }
  const leatherMap = track(finalizeTexture(leC, { repeat: [2, 2], srgb: true }));
  const leatherBump = track(finalizeTexture(leBC, { repeat: [2, 2] }));

  // 5. Layered Pine Needles (albedo, bump)
  const [piC, piCtx] = makeCanvas(512, 512);
  const [piBC, piBCtx] = makeCanvas(512, 512);
  {
    const rand = mulberry32(1848);
    piCtx.fillStyle = '#15271D';
    piCtx.fillRect(0, 0, 512, 512);
    piBCtx.fillStyle = '#505050';
    piBCtx.fillRect(0, 0, 512, 512);

    for (let i = 0; i < 2400; i++) {
      const x = rand() * 512;
      const y = rand() * 512;
      const len = 8 + rand() * 18;
      const angle = Math.PI * 0.5 + (rand() - 0.5) * 1.1;
      const tone = rand();
      piCtx.strokeStyle =
        tone > 0.86
          ? `rgba(182, 198, 188, ${0.22 + rand() * 0.2})` // subtle frost tip
          : tone > 0.45
            ? `rgba(38, 69, 49, ${0.55 + rand() * 0.35})`
            : `rgba(19, 41, 29, ${0.6 + rand() * 0.35})`;
      piCtx.lineWidth = 1.1 + rand() * 1.6;
      piCtx.beginPath();
      piCtx.moveTo(x, y);
      piCtx.lineTo(x + Math.cos(angle) * len, y + Math.sin(angle) * len);
      piCtx.stroke();

      const bv = Math.floor(110 + tone * 115);
      piBCtx.strokeStyle = `rgba(${bv},${bv},${bv},0.55)`;
      piBCtx.lineWidth = 1.6;
      piBCtx.beginPath();
      piBCtx.moveTo(x, y);
      piBCtx.lineTo(x + Math.cos(angle) * len, y + Math.sin(angle) * len);
      piBCtx.stroke();
    }
  }
  const pineMap = track(finalizeTexture(piC, { repeat: [3, 2], srgb: true }));
  const pineBump = track(finalizeTexture(piBC, { repeat: [3, 2] }));

  // 6. Pine Bark
  const [bkC, bkCtx] = makeCanvas(512, 512);
  const [bkBC, bkBCtx] = makeCanvas(512, 512);
  {
    const rand = mulberry32(336);
    bkCtx.fillStyle = '#2E1F16';
    bkCtx.fillRect(0, 0, 512, 512);
    bkBCtx.fillStyle = '#6A6A6A';
    bkBCtx.fillRect(0, 0, 512, 512);

    for (let i = 0; i < 600; i++) {
      const x = rand() * 512;
      const w = 2 + rand() * 6;
      const isRidge = rand() > 0.45;
      bkCtx.fillStyle = isRidge
        ? `rgba(68, 46, 31, ${0.35 + rand() * 0.35})`
        : `rgba(24, 15, 10, ${0.4 + rand() * 0.35})`;
      bkCtx.fillRect(x, 0, w, 512);

      const bv = isRidge ? 185 : 55;
      bkBCtx.fillStyle = `rgba(${bv},${bv},${bv},0.45)`;
      bkBCtx.fillRect(x, 0, w, 512);
    }
  }
  const barkMap = track(finalizeTexture(bkC, { repeat: [2, 2], srgb: true }));
  const barkBump = track(finalizeTexture(bkBC, { repeat: [2, 2] }));

  // 7. Drifted Crystalline Snow (albedo, bump, roughness with micro sparkles)
  const [snC, snCtx] = makeCanvas(512, 512);
  const [snBC, snBCtx] = makeCanvas(512, 512);
  const [snRC, snRCtx] = makeCanvas(512, 512);
  {
    const rand = mulberry32(1225);
    snCtx.fillStyle = '#E8E4DA';
    snCtx.fillRect(0, 0, 512, 512);
    snBCtx.fillStyle = '#808080';
    snBCtx.fillRect(0, 0, 512, 512);
    snRCtx.fillStyle = '#C8C8C8';
    snRCtx.fillRect(0, 0, 512, 512);

    // Soft wind-drifted undulations
    for (let i = 0; i < 95; i++) {
      const x = rand() * 512;
      const y = rand() * 512;
      const r = 24 + rand() * 72;
      const bright = rand() > 0.5;
      const g = snCtx.createRadialGradient(x, y, 2, x, y, r);
      g.addColorStop(
        0,
        bright ? 'rgba(255, 253, 248, 0.24)' : 'rgba(186, 194, 198, 0.18)'
      );
      g.addColorStop(1, 'rgba(232, 228, 218, 0)');
      snCtx.fillStyle = g;
      snCtx.beginPath();
      snCtx.arc(x, y, r, 0, Math.PI * 2);
      snCtx.fill();

      const bg = snBCtx.createRadialGradient(x, y, 2, x, y, r);
      bg.addColorStop(0, bright ? 'rgba(215,215,215,0.22)' : 'rgba(70,70,70,0.22)');
      bg.addColorStop(1, 'rgba(128,128,128,0)');
      snBCtx.fillStyle = bg;
      snBCtx.beginPath();
      snBCtx.arc(x, y, r, 0, Math.PI * 2);
      snBCtx.fill();
    }

    // Tiny crystalline ice glints (dark dots in roughness map = sharp specular sparkle!)
    for (let i = 0; i < 1600; i++) {
      const x = rand() * 512;
      const y = rand() * 512;
      snRCtx.fillStyle = 'rgba(30, 30, 30, 0.85)';
      snRCtx.fillRect(x, y, 1.5, 1.5);
    }
  }
  const snowMap = track(finalizeTexture(snC, { repeat: [2, 2], srgb: true }));
  const snowBump = track(finalizeTexture(snBC, { repeat: [2, 2] }));
  const snowRough = track(finalizeTexture(snRC, { repeat: [2, 2] }));

  // 8. Warm Alpine Timber Plaster
  const [plC, plCtx] = makeCanvas(512, 512);
  const [plBC, plBCtx] = makeCanvas(512, 512);
  {
    const rand = mulberry32(1605);
    plCtx.fillStyle = '#DDD3BF';
    plCtx.fillRect(0, 0, 512, 512);
    plBCtx.fillStyle = '#808080';
    plBCtx.fillRect(0, 0, 512, 512);
    for (let i = 0; i < 240; i++) {
      const x = rand() * 512;
      const y = rand() * 512;
      const r = 10 + rand() * 34;
      const g = plCtx.createRadialGradient(x, y, 1, x, y, r);
      g.addColorStop(
        0,
        rand() > 0.5 ? 'rgba(244, 238, 224, 0.2)' : 'rgba(168, 154, 132, 0.22)'
      );
      g.addColorStop(1, 'rgba(221, 211, 191, 0)');
      plCtx.fillStyle = g;
      plCtx.beginPath();
      plCtx.arc(x, y, r, 0, Math.PI * 2);
      plCtx.fill();

      const bv = Math.floor(96 + rand() * 64);
      plBCtx.fillStyle = `rgba(${bv},${bv},${bv},0.18)`;
      plBCtx.beginPath();
      plBCtx.arc(x, y, r * 0.6, 0, Math.PI * 2);
      plBCtx.fill();
    }
  }
  const plasterMap = track(finalizeTexture(plC, { repeat: [2, 2], srgb: true }));
  const plasterBump = track(finalizeTexture(plBC, { repeat: [2, 2] }));

  // 9. High-Resolution Engraved Brass Compass Dial Ring (1024x1024)
  const [cpC, cpCtx] = makeCanvas(1024, 1024);
  {
    cpCtx.fillStyle = '#B59458';
    cpCtx.fillRect(0, 0, 1024, 1024);

    // Subtle radial brushed brass gradient
    const cx = 512;
    const cy = 512;
    const rg = cpCtx.createRadialGradient(cx, cy, 310, cx, cy, 512);
    rg.addColorStop(0, '#8E6F3C');
    rg.addColorStop(0.55, '#C8A96E');
    rg.addColorStop(0.85, '#B49154');
    rg.addColorStop(1, '#7B5F31');
    cpCtx.fillStyle = rg;
    cpCtx.fillRect(0, 0, 1024, 1024);

    // Engraved concentric rings
    cpCtx.strokeStyle = 'rgba(38, 26, 12, 0.72)';
    for (const radius of [378, 392, 466, 488, 496]) {
      cpCtx.lineWidth = radius === 496 ? 3 : 1.5;
      cpCtx.beginPath();
      cpCtx.arc(cx, cy, radius, 0, Math.PI * 2);
      cpCtx.stroke();
    }

    // Degree tick marks
    for (let deg = 0; deg < 360; deg += 3) {
      const rad = (deg * Math.PI) / 180;
      const isMajor = deg % 30 === 0;
      const isMid = deg % 15 === 0;
      const rIn = isMajor ? 434 : isMid ? 446 : 454;
      const rOut = 466;
      cpCtx.strokeStyle = isMajor
        ? 'rgba(32, 21, 9, 0.85)'
        : 'rgba(42, 29, 13, 0.55)';
      cpCtx.lineWidth = isMajor ? 2.4 : 1.1;
      cpCtx.beginPath();
      cpCtx.moveTo(cx + Math.cos(rad) * rIn, cy + Math.sin(rad) * rIn);
      cpCtx.lineTo(cx + Math.cos(rad) * rOut, cy + Math.sin(rad) * rOut);
      cpCtx.stroke();
    }

    // Roman numerals around compass ring
    const numerals = ['XII', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI'];
    cpCtx.fillStyle = 'rgba(28, 18, 7, 0.88)';
    cpCtx.font = '600 26px Georgia, serif';
    cpCtx.textAlign = 'center';
    cpCtx.textBaseline = 'middle';
    numerals.forEach((label, idx) => {
      const angle = (idx * 30 - 90) * (Math.PI / 180);
      const r = 414;
      cpCtx.save();
      cpCtx.translate(cx + Math.cos(angle) * r, cy + Math.sin(angle) * r);
      cpCtx.rotate(angle + Math.PI / 2);
      cpCtx.fillText(label, 0, 0);
      cpCtx.restore();
    });
  }
  const compassMap = track(finalizeTexture(cpC, { srgb: true }));

  // 10. Crisp Hexagonal Crystal Snowflake Sprite
  const [sfC, sfCtx] = makeCanvas(128, 128);
  {
    sfCtx.clearRect(0, 0, 128, 128);
    const g = sfCtx.createRadialGradient(64, 64, 4, 64, 64, 58);
    g.addColorStop(0, 'rgba(255, 252, 245, 0.96)');
    g.addColorStop(0.38, 'rgba(244, 241, 232, 0.72)');
    g.addColorStop(0.75, 'rgba(220, 226, 224, 0.16)');
    g.addColorStop(1, 'rgba(220, 226, 224, 0)');
    sfCtx.fillStyle = g;
    sfCtx.beginPath();
    sfCtx.arc(64, 64, 58, 0, Math.PI * 2);
    sfCtx.fill();

    // Subtle 6-ray ice dendrite core
    sfCtx.strokeStyle = 'rgba(255, 255, 255, 0.85)';
    sfCtx.lineWidth = 2;
    for (let i = 0; i < 6; i++) {
      const a = (i * Math.PI) / 3;
      sfCtx.beginPath();
      sfCtx.moveTo(64, 64);
      sfCtx.lineTo(64 + Math.cos(a) * 34, 64 + Math.sin(a) * 34);
      sfCtx.stroke();
    }
  }
  const snowflakeAlpha = track(finalizeTexture(sfC, { srgb: true }));

  return {
    oakMap,
    oakBump,
    oakRough,
    brassMap,
    brassRough,
    velvetMap,
    velvetBump,
    leatherMap,
    leatherBump,
    pineMap,
    pineBump,
    barkMap,
    barkBump,
    snowMap,
    snowBump,
    snowRough,
    plasterMap,
    plasterBump,
    compassMap,
    snowflakeAlpha,
    dispose: () => {
      textures.forEach((t) => t.dispose());
    },
  };
}
