import * as THREE from 'three';

/**
 * Seeded deterministic PRNG (Mulberry32) so procedural textures remain
 * visually consistent across reloads and zero external network assets are required.
 */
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

export interface ProceduralTextureSet {
  woodBump: THREE.CanvasTexture;
  brassBump: THREE.CanvasTexture;
  limestoneBump: THREE.CanvasTexture;
  feltBump: THREE.CanvasTexture;
  snowParticle: THREE.CanvasTexture;
  dispose: () => void;
}

function createCanvas(size: number): [HTMLCanvasElement, CanvasRenderingContext2D | null] {
  const canvas = document.createElement('canvas');
  canvas.width = size;
  canvas.height = size;
  return [canvas, canvas.getContext('2d')];
}

function finalizeTexture(
  canvas: HTMLCanvasElement,
  repeatX = 1,
  repeatY = 1
): THREE.CanvasTexture {
  const tex = new THREE.CanvasTexture(canvas);
  tex.wrapS = THREE.RepeatWrapping;
  tex.wrapT = THREE.RepeatWrapping;
  tex.repeat.set(repeatX, repeatY);
  tex.anisotropy = 4;
  tex.needsUpdate = true;
  return tex;
}

/**
 * Generates unified tactile bump/alpha textures for the Material Bible:
 * carved walnut/ebony grain, brushed antique brass striations, chiseled limestone pores,
 * woven wool felt fibers, and soft circular snow motes.
 */
export function createProceduralTextureSet(): ProceduralTextureSet {
  const rand = mulberry32(1225);

  // 1. Carved Walnut / Ebony Wood Grain
  const [woodCanvas, wCtx] = createCanvas(256);
  if (wCtx) {
    wCtx.fillStyle = '#808080';
    wCtx.fillRect(0, 0, 256, 256);
    for (let x = 0; x < 256; x++) {
      const wave = Math.sin(x * 0.14) * 14 + Math.sin(x * 0.42) * 6;
      const lum = Math.max(40, Math.min(220, Math.round(126 + wave + (rand() - 0.5) * 18)));
      wCtx.fillStyle = `rgb(${lum},${lum},${lum})`;
      wCtx.fillRect(x, 0, 1, 256);
    }
    wCtx.globalAlpha = 0.18;
    for (let i = 0; i < 180; i++) {
      const x = rand() * 256;
      const y = rand() * 256;
      const h = 24 + rand() * 90;
      const shade = rand() > 0.5 ? '#2c2c2c' : '#d2d2d2';
      wCtx.fillStyle = shade;
      wCtx.fillRect(x, y, 1.5, h);
    }
  }
  const woodBump = finalizeTexture(woodCanvas, 2, 2);

  // 2. Brushed Antique Brass (Fine horizontal micro-scratches + patina)
  const [brassCanvas, bCtx] = createCanvas(256);
  if (bCtx) {
    bCtx.fillStyle = '#848484';
    bCtx.fillRect(0, 0, 256, 256);
    for (let y = 0; y < 256; y++) {
      const v = Math.round(118 + (rand() - 0.5) * 34);
      bCtx.fillStyle = `rgb(${v},${v},${v})`;
      bCtx.fillRect(0, y, 256, 1);
    }
    bCtx.globalAlpha = 0.2;
    for (let i = 0; i < 65; i++) {
      const x = rand() * 256;
      const y = rand() * 256;
      const r = 6 + rand() * 22;
      const g = bCtx.createRadialGradient(x, y, 0, x, y, r);
      g.addColorStop(0, rand() > 0.5 ? 'rgba(40,40,40,0.45)' : 'rgba(215,215,215,0.35)');
      g.addColorStop(1, 'rgba(128,128,128,0)');
      bCtx.fillStyle = g;
      bCtx.beginPath();
      bCtx.arc(x, y, r, 0, Math.PI * 2);
      bCtx.fill();
    }
  }
  const brassBump = finalizeTexture(brassCanvas, 2, 2);

  // 3. Aged Carved Limestone (Chiseled pitting & mineral grain)
  const [stoneCanvas, sCtx] = createCanvas(256);
  if (sCtx) {
    sCtx.fillStyle = '#888888';
    sCtx.fillRect(0, 0, 256, 256);
    for (let i = 0; i < 3600; i++) {
      const x = rand() * 256;
      const y = rand() * 256;
      const sz = 1 + rand() * 3.2;
      const v = Math.round(70 + rand() * 120);
      sCtx.fillStyle = `rgba(${v},${v},${v},0.42)`;
      sCtx.fillRect(x, y, sz, sz);
    }
    // Subtle chisel pits
    for (let i = 0; i < 120; i++) {
      const x = rand() * 256;
      const y = rand() * 256;
      const r = 1.5 + rand() * 4;
      sCtx.fillStyle = 'rgba(30,30,30,0.5)';
      sCtx.beginPath();
      sCtx.arc(x, y, r, 0, Math.PI * 2);
      sCtx.fill();
    }
  }
  const limestoneBump = finalizeTexture(stoneCanvas, 2, 2);

  // 4. Wool Felt Weave
  const [feltCanvas, fCtx] = createCanvas(128);
  if (fCtx) {
    fCtx.fillStyle = '#7e7e7e';
    fCtx.fillRect(0, 0, 128, 128);
    for (let i = 0; i < 1600; i++) {
      const x = rand() * 128;
      const y = rand() * 128;
      const angle = rand() * Math.PI * 2;
      const len = 3 + rand() * 6;
      const v = Math.round(80 + rand() * 110);
      fCtx.strokeStyle = `rgba(${v},${v},${v},0.45)`;
      fCtx.lineWidth = 0.8;
      fCtx.beginPath();
      fCtx.moveTo(x, y);
      fCtx.lineTo(x + Math.cos(angle) * len, y + Math.sin(angle) * len);
      fCtx.stroke();
    }
  }
  const feltBump = finalizeTexture(feltCanvas, 4, 4);

  // 5. Soft Volumetric Snow Mote Particle Sprite
  const [snowCanvas, snCtx] = createCanvas(64);
  if (snCtx) {
    snCtx.clearRect(0, 0, 64, 64);
    const grad = snCtx.createRadialGradient(32, 32, 0, 32, 32, 30);
    grad.addColorStop(0, 'rgba(255, 250, 240, 1.0)');
    grad.addColorStop(0.35, 'rgba(235, 240, 252, 0.72)');
    grad.addColorStop(0.75, 'rgba(200, 215, 235, 0.16)');
    grad.addColorStop(1, 'rgba(200, 215, 235, 0.0)');
    snCtx.fillStyle = grad;
    snCtx.fillRect(0, 0, 64, 64);
  }
  const snowParticle = new THREE.CanvasTexture(snowCanvas);
  snowParticle.needsUpdate = true;

  return {
    woodBump,
    brassBump,
    limestoneBump,
    feltBump,
    snowParticle,
    dispose: () => {
      woodBump.dispose();
      brassBump.dispose();
      limestoneBump.dispose();
      feltBump.dispose();
      snowParticle.dispose();
    },
  };
}
