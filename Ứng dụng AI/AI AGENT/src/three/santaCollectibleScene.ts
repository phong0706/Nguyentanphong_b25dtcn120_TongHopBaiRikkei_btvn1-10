import * as THREE from 'three';
import type { AnatomyPartId } from '../data/types';
import type { MaterialTextureLibrary } from './textures';
import { createFlameMaterial } from './shaders';

export interface SantaCollectibleRig {
  group: THREE.Group;
  turntable: THREE.Group;
  anchors: Record<AnatomyPartId, THREE.Object3D>;
  lanternLight: THREE.PointLight;
  update: (elapsed: number, dt: number) => void;
  dispose: () => void;
}

/**
 * Generates a fluted velvet coat robe using LatheGeometry with subtle sculpted
 * vertical cloth folds so the collectible reads like hand-carved European heirloom art.
 */
function createFlutedCoatGeometry(): THREE.BufferGeometry {
  const pts = [
    new THREE.Vector2(0.56, 0.0),
    new THREE.Vector2(0.53, 0.14),
    new THREE.Vector2(0.46, 0.44),
    new THREE.Vector2(0.41, 0.72),
    new THREE.Vector2(0.37, 0.86), // waist cinch for belt
    new THREE.Vector2(0.43, 1.06),
    new THREE.Vector2(0.4, 1.28),
    new THREE.Vector2(0.24, 1.42),
    new THREE.Vector2(0.16, 1.46),
  ];
  const geom = new THREE.LatheGeometry(pts, 64);
  const pos = geom.attributes.position;
  for (let i = 0; i < pos.count; i++) {
    const x = pos.getX(i);
    const y = pos.getY(i);
    const z = pos.getZ(i);
    const r = Math.hypot(x, z);
    if (r > 0.05) {
      const angle = Math.atan2(z, x);
      const skirtWeight = Math.max(0, 1.0 - y / 0.92);
      // 9 soft drapery folds along lower coat skirt
      const fold =
        Math.sin(angle * 9.0) * 0.022 * skirtWeight +
        Math.cos(angle * 5.0 + 0.6) * 0.012 * skirtWeight;
      const scale = (r + fold) / r;
      pos.setXYZ(i, x * scale, y, z * scale);
    }
  }
  geom.computeVertexNormals();
  return geom;
}

export function createSantaCollectibleScene(
  textures: MaterialTextureLibrary
): SantaCollectibleRig {
  const group = new THREE.Group();
  const turntable = new THREE.Group();
  group.add(turntable);

  const disposables: Array<{ dispose: () => void }> = [];
  const trackGeo = <T extends THREE.BufferGeometry>(g: T): T => {
    disposables.push(g);
    return g;
  };
  const trackMat = <T extends THREE.Material>(m: T): T => {
    disposables.push(m);
    return m;
  };

  // =========================================================================
  // TACTILE HEIRLOOM MATERIALS (Carved Oak, Cast Brass, Velvet, Bridle Leather)
  // =========================================================================
  const oakMat = trackMat(
    new THREE.MeshStandardMaterial({
      map: textures.oakMap,
      bumpMap: textures.oakBump,
      bumpScale: 0.026,
      roughnessMap: textures.oakRough,
      roughness: 0.6,
      metalness: 0.05,
    })
  );

  const carvedWalnutMat = trackMat(
    new THREE.MeshStandardMaterial({
      color: new THREE.Color('#6C482E'),
      map: textures.oakMap,
      bumpMap: textures.oakBump,
      bumpScale: 0.02,
      roughness: 0.56,
      metalness: 0.04,
    })
  );

  const brassMat = trackMat(
    new THREE.MeshStandardMaterial({
      map: textures.brassMap,
      roughnessMap: textures.brassRough,
      roughness: 0.28,
      metalness: 0.9,
    })
  );

  const velvetMat = trackMat(
    new THREE.MeshPhysicalMaterial({
      map: textures.velvetMap,
      bumpMap: textures.velvetBump,
      bumpScale: 0.018,
      roughness: 0.84,
      metalness: 0.02,
      sheen: 0.92,
      sheenRoughness: 0.52,
      sheenColor: new THREE.Color('#D35557'),
    })
  );

  const deepVelvetPadMat = trackMat(
    new THREE.MeshPhysicalMaterial({
      color: new THREE.Color('#3E1214'),
      bumpMap: textures.velvetBump,
      bumpScale: 0.014,
      roughness: 0.9,
      sheen: 0.65,
      sheenColor: new THREE.Color('#7C2427'),
    })
  );

  const ermineFurMat = trackMat(
    new THREE.MeshStandardMaterial({
      color: new THREE.Color('#EDE5D5'),
      bumpMap: textures.velvetBump,
      bumpScale: 0.032,
      roughness: 0.92,
      metalness: 0.0,
    })
  );

  const leatherMat = trackMat(
    new THREE.MeshStandardMaterial({
      map: textures.leatherMap,
      bumpMap: textures.leatherBump,
      bumpScale: 0.028,
      roughness: 0.58,
      metalness: 0.06,
    })
  );

  const bisqueWoodFaceMat = trackMat(
    new THREE.MeshStandardMaterial({
      color: new THREE.Color('#DFC1A3'),
      bumpMap: textures.plasterBump,
      bumpScale: 0.008,
      roughness: 0.62,
      metalness: 0.02,
    })
  );

  const canvasSackMat = trackMat(
    new THREE.MeshStandardMaterial({
      color: new THREE.Color('#B8A586'),
      bumpMap: textures.velvetBump,
      bumpScale: 0.03,
      roughness: 0.88,
    })
  );

  const lanternGlassMat = trackMat(
    new THREE.MeshPhysicalMaterial({
      color: new THREE.Color('#F5CFA0'),
      roughness: 0.14,
      metalness: 0.0,
      transmission: 0.68,
      transparent: true,
      opacity: 0.58,
      thickness: 0.06,
    })
  );

  const parchmentParcelMat = trackMat(
    new THREE.MeshStandardMaterial({
      color: new THREE.Color('#E8DFCE'),
      roughness: 0.78,
    })
  );

  // =========================================================================
  // 1. MUSEUM DISPLAY TURNTABLE PEDESTAL (Turned Oak + Velvet Display Cushion)
  // =========================================================================
  const pedPts = [
    new THREE.Vector2(0.0, -0.44),
    new THREE.Vector2(2.34, -0.44),
    new THREE.Vector2(2.38, -0.34),
    new THREE.Vector2(2.22, -0.24),
    new THREE.Vector2(2.16, -0.1),
    new THREE.Vector2(2.26, -0.02),
    new THREE.Vector2(2.18, 0.04),
    new THREE.Vector2(0.0, 0.04),
  ];
  const pedMesh = new THREE.Mesh(
    trackGeo(new THREE.LatheGeometry(pedPts, 84)),
    oakMat
  );
  pedMesh.castShadow = true;
  pedMesh.receiveShadow = true;
  turntable.add(pedMesh);

  // Recessed oxblood velvet mat seated on top of pedestal
  const velvetDisc = new THREE.Mesh(
    trackGeo(new THREE.CylinderGeometry(2.04, 2.06, 0.035, 72)),
    deepVelvetPadMat
  );
  velvetDisc.position.y = 0.048;
  velvetDisc.receiveShadow = true;
  turntable.add(velvetDisc);

  // Inlaid brushed brass trim ring around the velvet mat
  const rimTorus = new THREE.Mesh(
    trackGeo(new THREE.TorusGeometry(2.07, 0.028, 14, 84)),
    brassMat
  );
  rimTorus.rotation.x = Math.PI / 2;
  rimTorus.position.y = 0.056;
  turntable.add(rimTorus);

  // =========================================================================
  // 2. HEIRLOOM WOODEN & BRASS SANTA FIGURINE (Standing Left-Center)
  // =========================================================================
  const santaGroup = new THREE.Group();
  santaGroup.position.set(-0.78, 0.065, 0.28);
  santaGroup.rotation.y = 0.32;
  turntable.add(santaGroup);

  // Carved leather boots anchored cleanly into velvet surface
  const bootGeo = trackGeo(new THREE.CylinderGeometry(0.11, 0.13, 0.24, 16));
  const toeGeo = trackGeo(new THREE.SphereGeometry(0.11, 14, 12));
  for (const sx of [-0.17, 0.17]) {
    const boot = new THREE.Mesh(bootGeo, leatherMat);
    boot.position.set(sx, 0.11, 0.02);
    boot.castShadow = true;
    santaGroup.add(boot);

    const toe = new THREE.Mesh(toeGeo, leatherMat);
    toe.scale.set(0.95, 0.65, 1.38);
    toe.position.set(sx, 0.068, 0.12);
    santaGroup.add(toe);
  }

  // Fluted Crimson Velvet Coat (starts at y=0.14 covering boot tops cleanly)
  const coatMesh = new THREE.Mesh(trackGeo(createFlutedCoatGeometry()), velvetMat);
  coatMesh.position.y = 0.14;
  coatMesh.castShadow = true;
  coatMesh.receiveShadow = true;
  santaGroup.add(coatMesh);

  // Sculpted cream ermine hem trim & central vertical front placket
  const hemTorus = new THREE.Mesh(
    trackGeo(new THREE.TorusGeometry(0.555, 0.058, 16, 56)),
    ermineFurMat
  );
  hemTorus.rotation.x = Math.PI / 2;
  hemTorus.position.y = 0.18;
  hemTorus.castShadow = true;
  santaGroup.add(hemTorus);

  // Vertical fur coat placket running along front seam
  const placketPts = [
    new THREE.Vector3(0, 0.2, 0.55),
    new THREE.Vector3(0, 0.55, 0.45),
    new THREE.Vector3(0, 0.98, 0.4),
    new THREE.Vector3(0, 1.42, 0.36),
  ];
  const placketCurve = new THREE.CatmullRomCurve3(placketPts);
  const placketMesh = new THREE.Mesh(
    trackGeo(new THREE.TubeGeometry(placketCurve, 24, 0.052, 10, false)),
    ermineFurMat
  );
  santaGroup.add(placketMesh);

  // Layered Velvet Shoulder Capelet + Cast Brass Clasp
  const capePts = [
    new THREE.Vector2(0.53, 0.0),
    new THREE.Vector2(0.49, 0.12),
    new THREE.Vector2(0.39, 0.28),
    new THREE.Vector2(0.22, 0.37),
  ];
  const capeMesh = new THREE.Mesh(
    trackGeo(new THREE.LatheGeometry(capePts, 48)),
    velvetMat
  );
  capeMesh.position.y = 1.24;
  capeMesh.castShadow = true;
  santaGroup.add(capeMesh);

  const capeTrim = new THREE.Mesh(
    trackGeo(new THREE.TorusGeometry(0.51, 0.036, 12, 48)),
    ermineFurMat
  );
  capeTrim.rotation.x = Math.PI / 2;
  capeTrim.position.y = 1.25;
  santaGroup.add(capeTrim);

  // Cast brass cape brooch clasp
  const claspMesh = new THREE.Mesh(
    trackGeo(new THREE.CylinderGeometry(0.058, 0.058, 0.025, 8)),
    brassMat
  );
  claspMesh.rotation.x = Math.PI / 2;
  claspMesh.position.set(0, 1.47, 0.35);
  santaGroup.add(claspMesh);

  // =========================================================================
  // BRIDLE LEATHER BELT & BEVELED OCTAGONAL CAST BRASS BUCKLE
  // =========================================================================
  const beltY = 0.99;
  const beltBand = new THREE.Mesh(
    trackGeo(new THREE.CylinderGeometry(0.395, 0.405, 0.135, 48, 1, false)),
    leatherMat
  );
  beltBand.position.y = beltY;
  beltBand.castShadow = true;
  santaGroup.add(beltBand);

  // Beveled octagonal cast-brass buckle frame with hollow center
  const buckleOuter = new THREE.Shape();
  const bw = 0.125;
  const bh = 0.095;
  const cut = 0.028;
  buckleOuter.moveTo(-bw + cut, -bh);
  buckleOuter.lineTo(bw - cut, -bh);
  buckleOuter.lineTo(bw, -bh + cut);
  buckleOuter.lineTo(bw, bh - cut);
  buckleOuter.lineTo(bw - cut, bh);
  buckleOuter.lineTo(-bw + cut, bh);
  buckleOuter.lineTo(-bw, bh - cut);
  buckleOuter.lineTo(-bw, -bh + cut);
  buckleOuter.closePath();

  const buckleHole = new THREE.Path();
  const hw = 0.074;
  const hh = 0.052;
  buckleHole.moveTo(-hw, -hh);
  buckleHole.lineTo(hw, -hh);
  buckleHole.lineTo(hw, hh);
  buckleHole.lineTo(-hw, hh);
  buckleHole.closePath();
  buckleOuter.holes.push(buckleHole);

  const buckleGeom = trackGeo(
    new THREE.ExtrudeGeometry(buckleOuter, {
      depth: 0.026,
      bevelEnabled: true,
      bevelThickness: 0.012,
      bevelSize: 0.01,
      bevelSegments: 3,
    })
  );
  buckleGeom.center();
  const buckleGroup = new THREE.Group();
  buckleGroup.position.set(0, beltY, 0.415);
  santaGroup.add(buckleGroup);

  const buckleFrame = new THREE.Mesh(buckleGeom, brassMat);
  buckleFrame.castShadow = true;
  buckleGroup.add(buckleFrame);

  // Buckle tang pin & brass keeper bar
  const tangPin = new THREE.Mesh(
    trackGeo(new THREE.CylinderGeometry(0.01, 0.01, 0.16, 10)),
    brassMat
  );
  tangPin.rotation.z = Math.PI / 2;
  tangPin.position.set(-0.02, 0, 0.008);
  buckleGroup.add(tangPin);

  // =========================================================================
  // SCULPTED WOODEN HEAD, LAYERED CARVED BEARD & DROOPED VELVET CAP
  // =========================================================================
  const headGroup = new THREE.Group();
  headGroup.position.set(0, 1.78, 0.02);
  santaGroup.add(headGroup);

  // Turned bisque-wood sculpted head
  const headPts = [
    new THREE.Vector2(0.0, -0.2),
    new THREE.Vector2(0.15, -0.17),
    new THREE.Vector2(0.21, -0.05),
    new THREE.Vector2(0.22, 0.08),
    new THREE.Vector2(0.19, 0.2),
    new THREE.Vector2(0.0, 0.24),
  ];
  const headMesh = new THREE.Mesh(
    trackGeo(new THREE.LatheGeometry(headPts, 36)),
    bisqueWoodFaceMat
  );
  headMesh.castShadow = true;
  headGroup.add(headMesh);

  // Sculpted warm wooden nose & subtle brows (minimal Erzgebirge collectible styling)
  const nose = new THREE.Mesh(
    trackGeo(new THREE.SphereGeometry(0.044, 14, 12)),
    bisqueWoodFaceMat
  );
  nose.scale.set(0.92, 0.86, 1.15);
  nose.position.set(0, -0.01, 0.225);
  headGroup.add(nose);

  // Subtle inset dark brass/ebony eyes
  const eyeGeo = trackGeo(new THREE.SphereGeometry(0.017, 10, 10));
  for (const ex of [-0.072, 0.072]) {
    const eye = new THREE.Mesh(eyeGeo, leatherMat);
    eye.position.set(ex, 0.045, 0.195);
    headGroup.add(eye);
  }

  // Carved cascading layered wooden beard (extruded sculpted wave silhouettes!)
  const beardShape = new THREE.Shape();
  beardShape.moveTo(-0.22, 0.02);
  beardShape.bezierCurveTo(-0.26, -0.18, -0.16, -0.44, 0.0, -0.52);
  beardShape.bezierCurveTo(0.16, -0.44, 0.26, -0.18, 0.22, 0.02);
  beardShape.bezierCurveTo(0.12, -0.04, -0.12, -0.04, -0.22, 0.02);

  const beardGeom = trackGeo(
    new THREE.ExtrudeGeometry(beardShape, {
      depth: 0.12,
      bevelEnabled: true,
      bevelThickness: 0.045,
      bevelSize: 0.032,
      bevelSegments: 4,
    })
  );
  beardGeom.center();
  const beardMesh = new THREE.Mesh(beardGeom, ermineFurMat);
  beardMesh.position.set(0, -0.22, 0.165);
  beardMesh.rotation.x = -0.16;
  beardMesh.castShadow = true;
  headGroup.add(beardMesh);

  // Sweeping sculpted mustache curls
  for (const side of [-1, 1]) {
    const stacheCurve = new THREE.CatmullRomCurve3([
      new THREE.Vector3(0, -0.055, 0.23),
      new THREE.Vector3(side * 0.09, -0.075, 0.235),
      new THREE.Vector3(side * 0.18, -0.045, 0.185),
    ]);
    const stache = new THREE.Mesh(
      trackGeo(new THREE.TubeGeometry(stacheCurve, 16, 0.034, 10, false)),
      ermineFurMat
    );
    headGroup.add(stache);
  }

  // Folded Crimson Velvet Cap + Fur Brim + Curved Drooping Tail + Brass Bell Tip
  const hatBrim = new THREE.Mesh(
    trackGeo(new THREE.TorusGeometry(0.225, 0.052, 14, 36)),
    ermineFurMat
  );
  hatBrim.rotation.x = Math.PI / 2 - 0.16;
  hatBrim.position.set(0, 0.135, -0.01);
  headGroup.add(hatBrim);

  const hatTailCurve = new THREE.CatmullRomCurve3([
    new THREE.Vector3(0, 0.15, -0.01),
    new THREE.Vector3(-0.02, 0.34, -0.06),
    new THREE.Vector3(-0.14, 0.42, -0.16),
    new THREE.Vector3(-0.28, 0.24, -0.22),
  ]);
  // Tapered drooping cap built via custom radius modulation on TubeGeometry
  const hatTailGeo = trackGeo(new THREE.TubeGeometry(hatTailCurve, 28, 0.16, 16, false));
  {
    const hPos = hatTailGeo.attributes.position;
    const rings = 29;
    const radSegs = 17;
    for (let r = 0; r < rings; r++) {
      const t = r / (rings - 1);
      const center = hatTailCurve.getPointAt(t);
      // Taper cleanly from full crown (1.28) to slender bell tip (0.18)
      const taper = THREE.MathUtils.lerp(1.28, 0.18, Math.pow(t, 0.88));
      for (let s = 0; s < radSegs; s++) {
        const idx = r * radSegs + s;
        if (idx < hPos.count) {
          const vx = hPos.getX(idx) - center.x;
          const vy = hPos.getY(idx) - center.y;
          const vz = hPos.getZ(idx) - center.z;
          hPos.setXYZ(
            idx,
            center.x + vx * taper,
            center.y + vy * taper,
            center.z + vz * taper
          );
        }
      }
    }
    hatTailGeo.computeVertexNormals();
  }
  const hatTailMesh = new THREE.Mesh(hatTailGeo, velvetMat);
  hatTailMesh.castShadow = true;
  headGroup.add(hatTailMesh);

  // Cast brass bell ornament at cap tip
  const hatBell = new THREE.Mesh(
    trackGeo(new THREE.SphereGeometry(0.056, 16, 14)),
    brassMat
  );
  hatBell.position.set(-0.29, 0.2, -0.23);
  headGroup.add(hatBell);

  // =========================================================================
  // ARTICULATED SLEEVES & HELD HAND-FORGED BRASS STORM LANTERN
  // =========================================================================
  // Right arm reaching forward & slightly outward to hold the Storm Lantern
  const rightArmCurve = new THREE.CatmullRomCurve3([
    new THREE.Vector3(0.32, 1.44, 0.04),
    new THREE.Vector3(0.52, 1.24, 0.24),
    new THREE.Vector3(0.54, 1.26, 0.56),
  ]);
  const rightArm = new THREE.Mesh(
    trackGeo(new THREE.TubeGeometry(rightArmCurve, 22, 0.105, 14, false)),
    velvetMat
  );
  rightArm.castShadow = true;
  santaGroup.add(rightArm);

  const rightCuff = new THREE.Mesh(
    trackGeo(new THREE.TorusGeometry(0.115, 0.036, 12, 24)),
    ermineFurMat
  );
  rightCuff.position.set(0.54, 1.26, 0.56);
  rightCuff.rotation.y = 0.25;
  santaGroup.add(rightCuff);

  const rightMitt = new THREE.Mesh(
    trackGeo(new THREE.SphereGeometry(0.088, 14, 12)),
    leatherMat
  );
  rightMitt.scale.set(0.95, 0.9, 1.15);
  rightMitt.position.set(0.54, 1.255, 0.65);
  santaGroup.add(rightMitt);

  // Left arm resting gracefully toward oak sleigh rail
  const leftArmCurve = new THREE.CatmullRomCurve3([
    new THREE.Vector3(-0.32, 1.44, 0.04),
    new THREE.Vector3(-0.48, 1.18, 0.08),
    new THREE.Vector3(-0.38, 0.96, 0.26),
  ]);
  const leftArm = new THREE.Mesh(
    trackGeo(new THREE.TubeGeometry(leftArmCurve, 20, 0.105, 14, false)),
    velvetMat
  );
  leftArm.castShadow = true;
  santaGroup.add(leftArm);

  const leftCuff = new THREE.Mesh(
    trackGeo(new THREE.TorusGeometry(0.11, 0.034, 12, 24)),
    ermineFurMat
  );
  leftCuff.position.set(-0.38, 0.96, 0.26);
  leftCuff.rotation.set(0.6, 0.4, 0.3);
  santaGroup.add(leftCuff);

  const leftMitt = new THREE.Mesh(
    trackGeo(new THREE.SphereGeometry(0.085, 14, 12)),
    leatherMat
  );
  leftMitt.position.set(-0.34, 0.92, 0.33);
  santaGroup.add(leftMitt);

  // HAND-FORGED HEXAGONAL BRASS STORM LANTERN (Suspended from right mitt)
  const lanternPivot = new THREE.Group();
  lanternPivot.position.set(0.55, 1.23, 0.72);
  santaGroup.add(lanternPivot);

  // Brass hanging bail ring
  const bailRing = new THREE.Mesh(
    trackGeo(new THREE.TorusGeometry(0.068, 0.012, 10, 24)),
    brassMat
  );
  bailRing.position.y = -0.05;
  lanternPivot.add(bailRing);

  // Stepped pagoda vent cap
  const lCapTop = new THREE.Mesh(
    trackGeo(new THREE.CylinderGeometry(0.032, 0.055, 0.06, 6)),
    brassMat
  );
  lCapTop.position.y = -0.14;
  lanternPivot.add(lCapTop);

  const lRoof = new THREE.Mesh(
    trackGeo(new THREE.ConeGeometry(0.155, 0.11, 6)),
    brassMat
  );
  lRoof.position.y = -0.21;
  lanternPivot.add(lRoof);

  // Hexagonal warm glass lantern chamber
  const lGlass = new THREE.Mesh(
    trackGeo(new THREE.CylinderGeometry(0.118, 0.098, 0.24, 6)),
    lanternGlassMat
  );
  lGlass.position.y = -0.37;
  lanternPivot.add(lGlass);

  // 6 forged brass corner mullions
  const strutGeo = trackGeo(new THREE.CylinderGeometry(0.009, 0.009, 0.26, 6));
  for (let i = 0; i < 6; i++) {
    const a = (i / 6) * Math.PI * 2;
    const strut = new THREE.Mesh(strutGeo, brassMat);
    strut.position.set(Math.cos(a) * 0.116, -0.37, Math.sin(a) * 0.116);
    lanternPivot.add(strut);
  }

  // Turned brass lantern foot base
  const lBase = new THREE.Mesh(
    trackGeo(new THREE.CylinderGeometry(0.125, 0.148, 0.065, 6)),
    brassMat
  );
  lBase.position.y = -0.52;
  lanternPivot.add(lBase);

  // Beeswax candle & HDR dancing GLSL flame inside the lantern
  const lCandle = new THREE.Mesh(
    trackGeo(new THREE.CylinderGeometry(0.024, 0.026, 0.09, 10)),
    parchmentParcelMat
  );
  lCandle.position.y = -0.44;
  lanternPivot.add(lCandle);

  const lanternFlameMat = trackMat(createFlameMaterial(4.2, 1.85));
  const lanternFlameGeo = trackGeo(new THREE.ConeGeometry(0.034, 0.125, 10, 5, true));
  lanternFlameGeo.translate(0, 0.062, 0);
  const lanternFlame = new THREE.Mesh(lanternFlameGeo, lanternFlameMat);
  lanternFlame.position.y = -0.395;
  lanternPivot.add(lanternFlame);

  // Real warm dynamic PointLight inside the lantern casting tactile candle rim light!
  const lanternLight = new THREE.PointLight('#F2AF58', 5.2, 5.2, 1.6);
  lanternLight.position.set(0, -0.36, 0);
  lanternPivot.add(lanternLight);

  // =========================================================================
  // 3. CARVED OAK SLEIGH & WOVEN GIFT PACK + LEDGER (Right-Rear of Turntable)
  // =========================================================================
  const sleighGroup = new THREE.Group();
  sleighGroup.position.set(0.46, 0.065, -0.34);
  sleighGroup.rotation.y = -0.46;
  turntable.add(sleighGroup);

  // Scroll-tipped curved runners (ExtrudeGeometry with beveled edges!)
  const runnerShape = new THREE.Shape();
  runnerShape.moveTo(-0.74, 0.02);
  runnerShape.lineTo(0.68, 0.02);
  runnerShape.bezierCurveTo(0.95, 0.02, 1.06, 0.24, 0.94, 0.36);
  runnerShape.bezierCurveTo(0.86, 0.43, 0.74, 0.36, 0.78, 0.26);
  runnerShape.bezierCurveTo(0.81, 0.18, 0.88, 0.24, 0.87, 0.28);
  runnerShape.bezierCurveTo(0.94, 0.22, 0.86, 0.09, 0.66, 0.09);
  runnerShape.lineTo(-0.74, 0.09);
  runnerShape.closePath();

  const runnerGeo = trackGeo(
    new THREE.ExtrudeGeometry(runnerShape, {
      depth: 0.042,
      bevelEnabled: true,
      bevelThickness: 0.01,
      bevelSize: 0.008,
      bevelSegments: 2,
    })
  );
  runnerGeo.translate(0, 0, -0.021);

  for (const sz of [-0.34, 0.34]) {
    const runner = new THREE.Mesh(runnerGeo, brassMat);
    runner.position.z = sz;
    runner.castShadow = true;
    sleighGroup.add(runner);

    // Turned brass vertical struts connecting runners to sleigh bed
    for (const sx of [-0.46, 0.08, 0.52]) {
      const strut = new THREE.Mesh(
        trackGeo(new THREE.CylinderGeometry(0.02, 0.024, 0.26, 10)),
        brassMat
      );
      strut.position.set(sx, 0.18, sz);
      sleighGroup.add(strut);
    }
  }

  // Carved oak sleigh chassis floor
  const sleighFloor = new THREE.Mesh(
    trackGeo(new THREE.BoxGeometry(1.26, 0.065, 0.74)),
    oakMat
  );
  sleighFloor.position.set(-0.04, 0.32, 0);
  sleighFloor.castShadow = true;
  sleighFloor.receiveShadow = true;
  sleighGroup.add(sleighFloor);

  // Sculpted curved oak sideboard panels
  const sidePanelShape = new THREE.Shape();
  sidePanelShape.moveTo(-0.66, 0);
  sidePanelShape.lineTo(0.56, 0);
  sidePanelShape.bezierCurveTo(0.66, 0.22, 0.62, 0.44, 0.48, 0.48);
  sidePanelShape.bezierCurveTo(0.32, 0.5, 0.22, 0.34, 0.02, 0.34);
  sidePanelShape.bezierCurveTo(-0.24, 0.34, -0.44, 0.62, -0.66, 0.66);
  sidePanelShape.bezierCurveTo(-0.74, 0.48, -0.72, 0.2, -0.66, 0);

  const sidePanelGeo = trackGeo(
    new THREE.ExtrudeGeometry(sidePanelShape, {
      depth: 0.045,
      bevelEnabled: true,
      bevelThickness: 0.012,
      bevelSize: 0.01,
      bevelSegments: 2,
    })
  );
  sidePanelGeo.translate(0, 0, -0.0225);

  for (const sz of [-0.355, 0.355]) {
    const panel = new THREE.Mesh(sidePanelGeo, oakMat);
    panel.position.set(0, 0.33, sz);
    panel.castShadow = true;
    sleighGroup.add(panel);

    // Inlaid brass handrail trim along upper sideboard curve
    const railCurve = new THREE.CatmullRomCurve3([
      new THREE.Vector3(-0.66, 0.99, sz),
      new THREE.Vector3(-0.34, 0.82, sz),
      new THREE.Vector3(0.02, 0.68, sz),
      new THREE.Vector3(0.48, 0.82, sz),
    ]);
    const rail = new THREE.Mesh(
      trackGeo(new THREE.TubeGeometry(railCurve, 24, 0.016, 8, false)),
      brassMat
    );
    sleighGroup.add(rail);
  }

  // High curved oak backrest + plush crimson velvet seat cushion
  const backBoard = new THREE.Mesh(
    trackGeo(new THREE.BoxGeometry(0.065, 0.64, 0.72)),
    oakMat
  );
  backBoard.position.set(-0.65, 0.66, 0);
  backBoard.rotation.z = 0.14;
  backBoard.castShadow = true;
  sleighGroup.add(backBoard);

  const frontDash = new THREE.Mesh(
    trackGeo(new THREE.BoxGeometry(0.06, 0.44, 0.72)),
    oakMat
  );
  frontDash.position.set(0.55, 0.56, 0);
  frontDash.rotation.z = -0.22;
  sleighGroup.add(frontDash);

  const cushion = new THREE.Mesh(
    trackGeo(new THREE.BoxGeometry(0.46, 0.14, 0.64)),
    velvetMat
  );
  cushion.position.set(0.06, 0.42, 0);
  sleighGroup.add(cushion);

  // =========================================================================
  // WOVEN CANVAS GIFT PACK, WAX-SEALED PARCEL & BRASS-BOUND CHRONICLE LEDGER
  // =========================================================================
  const packGroup = new THREE.Group();
  packGroup.position.set(-0.32, 0.38, -0.02);
  sleighGroup.add(packGroup);

  const sackPts = [
    new THREE.Vector2(0.0, 0.0),
    new THREE.Vector2(0.26, 0.04),
    new THREE.Vector2(0.32, 0.22),
    new THREE.Vector2(0.28, 0.44),
    new THREE.Vector2(0.14, 0.58), // gathered rope cinch neck
    new THREE.Vector2(0.2, 0.7), // flared top ruffle
    new THREE.Vector2(0.11, 0.74),
  ];
  const sackGeo = trackGeo(new THREE.LatheGeometry(sackPts, 32));
  {
    const sPos = sackGeo.attributes.position;
    for (let i = 0; i < sPos.count; i++) {
      const x = sPos.getX(i);
      const y = sPos.getY(i);
      const z = sPos.getZ(i);
      const a = Math.atan2(z, x);
      const crease = 1.0 + Math.sin(a * 7.0 + y * 4.5) * 0.055;
      sPos.setXYZ(i, x * crease, y, z * crease);
    }
    sackGeo.computeVertexNormals();
  }
  const sackMesh = new THREE.Mesh(sackGeo, canvasSackMat);
  sackMesh.rotation.z = 0.16;
  sackMesh.castShadow = true;
  packGroup.add(sackMesh);

  // Brass rope tie around sack neck
  const sackTie = new THREE.Mesh(
    trackGeo(new THREE.TorusGeometry(0.148, 0.018, 10, 24)),
    brassMat
  );
  sackTie.rotation.set(Math.PI / 2, 0, 0.16);
  sackTie.position.set(-0.09, 0.56, 0);
  packGroup.add(sackTie);

  // Archival parchment-wrapped gift parcel tied with crimson velvet ribbon
  const parcel = new THREE.Group();
  parcel.position.set(0.22, 0.25, 0.16);
  parcel.rotation.set(0.12, 0.45, -0.18);
  packGroup.add(parcel);

  const parcelBox = new THREE.Mesh(
    trackGeo(new THREE.BoxGeometry(0.24, 0.22, 0.24)),
    parchmentParcelMat
  );
  parcelBox.castShadow = true;
  parcel.add(parcelBox);

  const ribbonA = new THREE.Mesh(
    trackGeo(new THREE.BoxGeometry(0.252, 0.232, 0.045)),
    velvetMat
  );
  parcel.add(ribbonA);
  const ribbonB = new THREE.Mesh(
    trackGeo(new THREE.BoxGeometry(0.045, 0.232, 0.252)),
    velvetMat
  );
  parcel.add(ribbonB);

  // Brass-bound Leather Chronicle Ledger propped on sleigh seat
  const ledgerGroup = new THREE.Group();
  ledgerGroup.position.set(0.38, 0.2, -0.14);
  ledgerGroup.rotation.set(-0.18, 0.32, -0.35);
  packGroup.add(ledgerGroup);

  const ledgerCover = new THREE.Mesh(
    trackGeo(new THREE.BoxGeometry(0.28, 0.065, 0.36)),
    leatherMat
  );
  ledgerCover.castShadow = true;
  ledgerGroup.add(ledgerCover);

  const ledgerPages = new THREE.Mesh(
    trackGeo(new THREE.BoxGeometry(0.255, 0.046, 0.335)),
    parchmentParcelMat
  );
  ledgerPages.position.x = 0.014;
  ledgerGroup.add(ledgerPages);

  // Brass corner clasps on ledger
  const claspCornerGeo = trackGeo(new THREE.BoxGeometry(0.055, 0.072, 0.055));
  for (const cz of [-0.155, 0.155]) {
    const corner = new THREE.Mesh(claspCornerGeo, brassMat);
    corner.position.set(0.115, 0, cz);
    ledgerGroup.add(corner);
  }

  // =========================================================================
  // 4. CARVED HARDWOOD COLLECTIBLE REINDEER WITH BRANCHED BRASS ANTLERS
  // =========================================================================
  const deerGroup = new THREE.Group();
  deerGroup.position.set(1.25, 0.065, 0.64);
  deerGroup.rotation.y = -0.78;
  turntable.add(deerGroup);

  // Carved walnut torso (lathed sculpted horizontal capsule)
  const torsoPts = [
    new THREE.Vector2(0.0, -0.36),
    new THREE.Vector2(0.14, -0.3),
    new THREE.Vector2(0.185, -0.06),
    new THREE.Vector2(0.17, 0.16),
    new THREE.Vector2(0.195, 0.32),
    new THREE.Vector2(0.0, 0.4),
  ];
  const torsoGeo = trackGeo(new THREE.LatheGeometry(torsoPts, 20));
  torsoGeo.rotateZ(-Math.PI / 2);
  const torsoMesh = new THREE.Mesh(torsoGeo, carvedWalnutMat);
  torsoMesh.position.set(0, 0.64, 0);
  torsoMesh.castShadow = true;
  deerGroup.add(torsoMesh);

  // 4 gracefully tapered wooden legs anchored firmly onto the velvet base
  const legGeo = trackGeo(new THREE.CylinderGeometry(0.036, 0.022, 0.62, 10));
  const hoofGeo = trackGeo(new THREE.CylinderGeometry(0.024, 0.03, 0.055, 10));
  const legPositions: Array<[number, number, number]> = [
    [0.24, 0.31, 0.1],
    [0.24, 0.31, -0.1],
    [-0.25, 0.31, 0.1],
    [-0.25, 0.31, -0.1],
  ];
  legPositions.forEach(([lx, ly, lz], idx) => {
    const leg = new THREE.Mesh(legGeo, carvedWalnutMat);
    leg.position.set(lx, ly, lz);
    // Subtle poised step on front-left leg
    if (idx === 0) {
      leg.rotation.z = -0.16;
      leg.position.x += 0.04;
    }
    leg.castShadow = true;
    deerGroup.add(leg);

    const hoof = new THREE.Mesh(hoofGeo, leatherMat);
    hoof.position.set(lx + (idx === 0 ? 0.08 : 0), 0.028, lz);
    deerGroup.add(hoof);
  });

  // Arched wooden neck & sculpted head
  const neckCurve = new THREE.CatmullRomCurve3([
    new THREE.Vector3(0.26, 0.7, 0),
    new THREE.Vector3(0.36, 0.94, 0),
    new THREE.Vector3(0.42, 1.12, 0),
  ]);
  const neckMesh = new THREE.Mesh(
    trackGeo(new THREE.TubeGeometry(neckCurve, 14, 0.085, 12, false)),
    carvedWalnutMat
  );
  neckMesh.castShadow = true;
  deerGroup.add(neckMesh);

  // Sculpted deer head + snout + ears
  const deerHead = new THREE.Mesh(
    trackGeo(new THREE.SphereGeometry(0.115, 16, 12)),
    carvedWalnutMat
  );
  deerHead.scale.set(1.45, 0.88, 0.86);
  deerHead.position.set(0.5, 1.16, 0);
  deerHead.rotation.z = -0.18;
  deerHead.castShadow = true;
  deerGroup.add(deerHead);

  // Cast brass neck harness collar with 3 miniature jingle bells
  const collar = new THREE.Mesh(
    trackGeo(new THREE.TorusGeometry(0.118, 0.02, 10, 24)),
    velvetMat
  );
  collar.position.set(0.32, 0.84, 0);
  collar.rotation.set(0, Math.PI / 2, 0.65);
  deerGroup.add(collar);

  const bellGeo = trackGeo(new THREE.SphereGeometry(0.028, 10, 10));
  for (const bz of [-0.08, 0, 0.08]) {
    const bell = new THREE.Mesh(bellGeo, brassMat);
    bell.position.set(0.39, 0.76 + (bz === 0 ? -0.02 : 0.02), bz);
    deerGroup.add(bell);
  }

  // Branched Cast-Brass Antlers (multi-tine TubeGeometry curves!)
  for (const side of [-1, 1]) {
    const mainBeam = new THREE.CatmullRomCurve3([
      new THREE.Vector3(0.42, 1.24, side * 0.04),
      new THREE.Vector3(0.35, 1.44, side * 0.16),
      new THREE.Vector3(0.42, 1.64, side * 0.25),
      new THREE.Vector3(0.56, 1.72, side * 0.2),
    ]);
    deerGroup.add(
      new THREE.Mesh(
        trackGeo(new THREE.TubeGeometry(mainBeam, 18, 0.015, 8, false)),
        brassMat
      )
    );

    const tine1 = new THREE.CatmullRomCurve3([
      new THREE.Vector3(0.37, 1.4, side * 0.14),
      new THREE.Vector3(0.54, 1.48, side * 0.16),
      new THREE.Vector3(0.62, 1.56, side * 0.12),
    ]);
    deerGroup.add(
      new THREE.Mesh(
        trackGeo(new THREE.TubeGeometry(tine1, 10, 0.011, 6, false)),
        brassMat
      )
    );

    const tine2 = new THREE.CatmullRomCurve3([
      new THREE.Vector3(0.4, 1.58, side * 0.22),
      new THREE.Vector3(0.32, 1.72, side * 0.29),
    ]);
    deerGroup.add(
      new THREE.Mesh(
        trackGeo(new THREE.TubeGeometry(tine2, 8, 0.01, 6, false)),
        brassMat
      )
    );
  }

  // Draped brass harness reins connecting reindeer collar cleanly to sleigh front dash!
  for (const side of [-1, 1]) {
    const reinCurve = new THREE.CatmullRomCurve3([
      new THREE.Vector3(0.92 + side * 0.14, 0.82, 0.36 + side * 0.1),
      new THREE.Vector3(0.88 + side * 0.12, 0.56, 0.08 + side * 0.12),
      new THREE.Vector3(0.76 + side * 0.16, 0.62, -0.14 + side * 0.18),
    ]);
    const rein = new THREE.Mesh(
      trackGeo(new THREE.TubeGeometry(reinCurve, 20, 0.01, 6, false)),
      brassMat
    );
    turntable.add(rein);
  }

  // =========================================================================
  // 5. EXACT 3D ANCHORS FOR LIVE 2D SCREEN PROJECTION OF ANATOMY HOTSPOTS
  // =========================================================================
  const makeAnchor = (parent: THREE.Object3D, x: number, y: number, z: number) => {
    const obj = new THREE.Object3D();
    obj.position.set(x, y, z);
    parent.add(obj);
    return obj;
  };

  const anchors: Record<AnatomyPartId, THREE.Object3D> = {
    coat: makeAnchor(santaGroup, -0.34, 1.32, 0.34),
    belt: makeAnchor(santaGroup, 0.02, 1.0, 0.48),
    lantern: makeAnchor(lanternPivot, 0.0, -0.34, 0.12),
    sleigh: makeAnchor(deerGroup, 0.32, 1.18, 0.15),
    pack: makeAnchor(packGroup, 0.05, 0.58, 0.14),
  };

  return {
    group,
    turntable,
    anchors,
    lanternLight,
    update: (elapsed: number, _dt: number) => {
      lanternFlameMat.uniforms.uTime.value = elapsed;
      // Gentle living sway of suspended storm lantern
      lanternPivot.rotation.z = Math.sin(elapsed * 1.45) * 0.045;
      lanternPivot.rotation.x = Math.cos(elapsed * 1.15) * 0.03;

      // Living candle warmth modulation on lantern light
      lanternLight.intensity =
        5.0 + Math.sin(elapsed * 5.2) * 0.35 + Math.cos(elapsed * 11.4) * 0.18;
    },
    dispose: () => {
      disposables.forEach((d) => d.dispose());
    },
  };
}
