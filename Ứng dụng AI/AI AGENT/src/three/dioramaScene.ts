import * as THREE from 'three';
import type { MaterialTextureLibrary } from './textures';
import {
  createFlameMaterial,
  createWindowGlowMaterial,
  createWinterMistMaterial,
} from './shaders';

export interface DioramaSceneRig {
  group: THREE.Group;
  astrolabeGroup: THREE.Group;
  starFinial: THREE.Group;
  hearthLight: THREE.PointLight;
  setSolsticeMode: (weight: number) => void;
  update: (elapsed: number, dt: number) => void;
  dispose: () => void;
}

function createStarShape(points: number, outerR: number, innerR: number): THREE.Shape {
  const shape = new THREE.Shape();
  for (let i = 0; i < points * 2; i++) {
    const r = i % 2 === 0 ? outerR : innerR;
    const a = (i * Math.PI) / points - Math.PI / 2;
    const x = Math.cos(a) * r;
    const y = Math.sin(a) * r;
    if (i === 0) shape.moveTo(x, y);
    else shape.lineTo(x, y);
  }
  shape.closePath();
  return shape;
}

/**
 * Generates a scalloped, organic drooping conifer bough tier geometry
 * (not a bare cone: radially fluted with gentle gravity droop and layered skirt).
 */
function createScallopedBoughGeometry(
  bottomRadius: number,
  topRadius: number,
  height: number,
  lobes: number,
  fluteDepth: number
): THREE.BufferGeometry {
  const radialSegs = lobes * 6;
  const heightSegs = 6;
  const geom = new THREE.CylinderGeometry(
    topRadius,
    bottomRadius,
    height,
    radialSegs,
    heightSegs,
    false
  );
  const pos = geom.attributes.position;
  for (let i = 0; i < pos.count; i++) {
    const x = pos.getX(i);
    const y = pos.getY(i);
    const z = pos.getZ(i);
    const r = Math.hypot(x, z);
    if (r > 0.001) {
      const t = (height * 0.5 - y) / height; // 0 at top, 1 at bottom skirt
      const angle = Math.atan2(z, x);
      const lobe = Math.sin(angle * lobes) * 0.5 + 0.5;
      const micro = Math.sin(angle * lobes * 2.0 + 1.1) * 0.18;
      const radialMod = 1.0 + (lobe * fluteDepth + micro * fluteDepth * 0.4) * Math.pow(t, 0.85);
      // Natural branch bow droop near outer skirt tips
      const droop = -Math.pow(t, 2.2) * (0.055 + 0.06 * lobe);
      pos.setXYZ(i, x * radialMod, y + droop, z * radialMod);
    }
  }
  geom.computeVertexNormals();
  return geom;
}

function getTerrainHeight(x: number, z: number): number {
  const r = Math.hypot(x, z);
  const normalized = Math.min(r / 3.25, 1.0);
  // Gentle domed alpine mound rising toward center-back, sloping down smoothly to plinth lip
  const dome = Math.cos(normalized * Math.PI * 0.5) * 0.48;
  const undulation =
    Math.sin(x * 1.15 + 0.4) * Math.cos(z * 1.1 - 0.2) * 0.09 * (1.0 - normalized * 0.7);
  // Subtle depressed curving footpath near front-right
  const pathCenterX = Math.sin(z * 0.9) * 0.55 + 0.45;
  const pathDist = Math.abs(x - pathCenterX);
  const pathIndent =
    z > -0.6 && z < 2.6 ? -0.055 * Math.exp(-(pathDist * pathDist) / 0.16) : 0;
  return Math.max(0.02, dome + undulation + pathIndent);
}

export function createDioramaScene(textures: MaterialTextureLibrary): DioramaSceneRig {
  const group = new THREE.Group();
  const disposables: Array<{ dispose: () => void }> = [];
  const trackGeo = <T extends THREE.BufferGeometry>(g: T): T => {
    disposables.push(g);
    return g;
  };
  const trackMat = <T extends THREE.Material>(m: T): T => {
    disposables.push(m);
    return m;
  };

  // Shared tactile materials
  const oakMat = trackMat(
    new THREE.MeshStandardMaterial({
      map: textures.oakMap,
      bumpMap: textures.oakBump,
      bumpScale: 0.028,
      roughnessMap: textures.oakRough,
      roughness: 0.68,
      metalness: 0.04,
    })
  );

  const darkTimberMat = trackMat(
    new THREE.MeshStandardMaterial({
      color: new THREE.Color('#2B1B11'),
      map: textures.oakMap,
      bumpMap: textures.oakBump,
      bumpScale: 0.025,
      roughness: 0.76,
      metalness: 0.03,
    })
  );

  const brassMat = trackMat(
    new THREE.MeshStandardMaterial({
      map: textures.brassMap,
      roughnessMap: textures.brassRough,
      roughness: 0.32,
      metalness: 0.88,
    })
  );

  const compassRingMat = trackMat(
    new THREE.MeshStandardMaterial({
      map: textures.compassMap,
      roughnessMap: textures.brassRough,
      roughness: 0.34,
      metalness: 0.84,
    })
  );

  const snowMat = trackMat(
    new THREE.MeshStandardMaterial({
      map: textures.snowMap,
      bumpMap: textures.snowBump,
      bumpScale: 0.022,
      roughnessMap: textures.snowRough,
      roughness: 0.72,
      metalness: 0.04,
    })
  );

  const pineMat = trackMat(
    new THREE.MeshStandardMaterial({
      map: textures.pineMap,
      bumpMap: textures.pineBump,
      bumpScale: 0.045,
      roughness: 0.82,
      metalness: 0.02,
    })
  );

  const barkMat = trackMat(
    new THREE.MeshStandardMaterial({
      map: textures.barkMap,
      bumpMap: textures.barkBump,
      bumpScale: 0.04,
      roughness: 0.9,
    })
  );

  const plasterMat = trackMat(
    new THREE.MeshStandardMaterial({
      map: textures.plasterMap,
      bumpMap: textures.plasterBump,
      bumpScale: 0.025,
      roughness: 0.86,
    })
  );

  const stoneMat = trackMat(
    new THREE.MeshStandardMaterial({
      color: new THREE.Color('#6F6B63'),
      bumpMap: textures.plasterBump,
      bumpScale: 0.035,
      roughness: 0.92,
    })
  );

  const copperPatinaMat = trackMat(
    new THREE.MeshStandardMaterial({
      color: new THREE.Color('#2F4C41'),
      roughness: 0.48,
      metalness: 0.56,
    })
  );

  const crimsonGlassMat = trackMat(
    new THREE.MeshPhysicalMaterial({
      color: new THREE.Color('#8E2022'),
      roughness: 0.16,
      metalness: 0.18,
      clearcoat: 0.9,
      clearcoatRoughness: 0.12,
    })
  );

  const candleWaxMat = trackMat(
    new THREE.MeshStandardMaterial({
      color: new THREE.Color('#F2E5CA'),
      roughness: 0.55,
      metalness: 0.0,
    })
  );

  const windowMaterials: THREE.ShaderMaterial[] = [];
  const flameMaterials: THREE.ShaderMaterial[] = [];

  // =========================================================================
  // 1. TURNED OAK & ENGRAVED BRASS PLINTH (LatheGeometry with Ogee Molding)
  // =========================================================================
  const plinthPoints = [
    new THREE.Vector2(0.0, -0.74),
    new THREE.Vector2(3.68, -0.74),
    new THREE.Vector2(3.72, -0.62),
    new THREE.Vector2(3.56, -0.52),
    new THREE.Vector2(3.48, -0.32),
    new THREE.Vector2(3.62, -0.14),
    new THREE.Vector2(3.54, 0.0),
    new THREE.Vector2(3.26, 0.04),
    new THREE.Vector2(3.18, 0.0),
    new THREE.Vector2(0.0, 0.0),
  ];
  const plinthGeom = trackGeo(new THREE.LatheGeometry(plinthPoints, 96));
  const plinthMesh = new THREE.Mesh(plinthGeom, oakMat);
  plinthMesh.castShadow = true;
  plinthMesh.receiveShadow = true;
  group.add(plinthMesh);

  // Engraved Brass Compass Bezel Ring inlaid around upper plinth shoulder
  const bezelGeom = trackGeo(new THREE.RingGeometry(3.16, 3.55, 96));
  bezelGeom.rotateX(-Math.PI / 2);
  const bezelMesh = new THREE.Mesh(bezelGeom, compassRingMat);
  bezelMesh.position.y = 0.044;
  bezelMesh.receiveShadow = true;
  group.add(bezelMesh);

  // Lower brass trim fillet around plinth base
  const lowerFilletGeom = trackGeo(new THREE.TorusGeometry(3.62, 0.028, 12, 96));
  lowerFilletGeom.rotateX(Math.PI / 2);
  const lowerFillet = new THREE.Mesh(lowerFilletGeom, brassMat);
  lowerFillet.position.y = -0.56;
  group.add(lowerFillet);

  // Engraved brass nameplate mounted on front rim of oak plinth
  const plaqueShape = new THREE.Shape();
  plaqueShape.moveTo(-0.56, -0.11);
  plaqueShape.lineTo(0.56, -0.11);
  plaqueShape.lineTo(0.62, 0);
  plaqueShape.lineTo(0.56, 0.11);
  plaqueShape.lineTo(-0.56, 0.11);
  plaqueShape.lineTo(-0.62, 0);
  plaqueShape.closePath();
  const plaqueGeom = trackGeo(
    new THREE.ExtrudeGeometry(plaqueShape, {
      depth: 0.03,
      bevelEnabled: true,
      bevelThickness: 0.012,
      bevelSize: 0.012,
      bevelSegments: 3,
    })
  );
  const plaqueMesh = new THREE.Mesh(plaqueGeom, brassMat);
  plaqueMesh.position.set(0, -0.34, 3.52);
  plaqueMesh.rotation.x = -0.12;
  group.add(plaqueMesh);

  // =========================================================================
  // 2. SCULPTED SNOW TERRAIN MOUND & COBBLESTONE HEARTH PATH
  // =========================================================================
  const snowRadius = 3.24;
  const terrainGeom = trackGeo(new THREE.CircleGeometry(snowRadius, 96, 0, Math.PI * 2));
  // Subdivide via concentric rings by using Ring/Plane? Let's craft radial grid geometry for smooth sculpting!
  const radialSegs = 80;
  const ringSegs = 28;
  const sculptedTerrain = trackGeo(new THREE.BufferGeometry());
  {
    const positions: number[] = [];
    const uvs: number[] = [];
    const indices: number[] = [];

    // Center vertex
    positions.push(0, getTerrainHeight(0, 0), 0);
    uvs.push(0.5, 0.5);

    for (let ring = 1; ring <= ringSegs; ring++) {
      const r = (ring / ringSegs) * snowRadius;
      for (let seg = 0; seg < radialSegs; seg++) {
        const theta = (seg / radialSegs) * Math.PI * 2;
        const x = Math.cos(theta) * r;
        const z = Math.sin(theta) * r;
        const y = ring === ringSegs ? 0.025 : getTerrainHeight(x, z);
        positions.push(x, y, z);
        uvs.push(0.5 + x / (snowRadius * 2), 0.5 + z / (snowRadius * 2));
      }
    }

    // Center fan triangles
    for (let seg = 0; seg < radialSegs; seg++) {
      const next = (seg + 1) % radialSegs;
      indices.push(0, 1 + next, 1 + seg);
    }

    // Concentric quads
    for (let ring = 1; ring < ringSegs; ring++) {
      const startA = 1 + (ring - 1) * radialSegs;
      const startB = 1 + ring * radialSegs;
      for (let seg = 0; seg < radialSegs; seg++) {
        const next = (seg + 1) % radialSegs;
        const a0 = startA + seg;
        const a1 = startA + next;
        const b0 = startB + seg;
        const b1 = startB + next;
        indices.push(a0, a1, b1);
        indices.push(a0, b1, b0);
      }
    }

    sculptedTerrain.setAttribute(
      'position',
      new THREE.Float32BufferAttribute(positions, 3)
    );
    sculptedTerrain.setAttribute('uv', new THREE.Float32BufferAttribute(uvs, 2));
    sculptedTerrain.setIndex(indices);
    sculptedTerrain.computeVertexNormals();
  }
  terrainGeom.dispose();
  const terrainMesh = new THREE.Mesh(sculptedTerrain, snowMat);
  terrainMesh.receiveShadow = true;
  group.add(terrainMesh);

  // Subtle flat stepping stones nestled into the depressed curving path
  const stoneGeom = trackGeo(new THREE.CylinderGeometry(0.11, 0.13, 0.04, 7));
  for (let i = 0; i < 11; i++) {
    const z = -0.35 + i * 0.25;
    const x = Math.sin(z * 0.9) * 0.55 + 0.45 + (i % 2 === 0 ? -0.05 : 0.05);
    const y = getTerrainHeight(x, z);
    const stone = new THREE.Mesh(stoneGeom, stoneMat);
    stone.position.set(x, y + 0.005, z);
    stone.scale.set(1.15, 0.7, 0.85);
    stone.rotation.y = i * 0.9;
    stone.receiveShadow = true;
    group.add(stone);
  }

  // =========================================================================
  // 3. MASTERWORK SCULPTED PINE TREE (9 Fluted Snow-Laden Tiers + Candles)
  // =========================================================================
  const treeGroup = new THREE.Group();
  const treeX = -0.15;
  const treeZ = -0.25;
  const treeBaseY = getTerrainHeight(treeX, treeZ) - 0.08;
  treeGroup.position.set(treeX, treeBaseY, treeZ);
  group.add(treeGroup);

  // Carved tapered oak/pine trunk seated cleanly into terrain
  const trunkPoints = [
    new THREE.Vector2(0.24, 0.0),
    new THREE.Vector2(0.18, 0.42),
    new THREE.Vector2(0.14, 1.3),
    new THREE.Vector2(0.08, 2.4),
    new THREE.Vector2(0.025, 3.25),
  ];
  const trunkGeom = trackGeo(new THREE.LatheGeometry(trunkPoints, 18));
  const trunkMesh = new THREE.Mesh(trunkGeom, barkMat);
  trunkMesh.castShadow = true;
  trunkMesh.receiveShadow = true;
  treeGroup.add(trunkMesh);

  // 8 sculpted scalloped evergreen tiers + seated snow-drifted upper caps
  const tierSpecs = [
    { y: 0.72, rBot: 1.24, rTop: 0.46, h: 0.76, lobes: 11, rot: 0.0 },
    { y: 1.18, rBot: 1.08, rTop: 0.38, h: 0.7, lobes: 10, rot: 0.34 },
    { y: 1.6, rBot: 0.92, rTop: 0.32, h: 0.64, lobes: 9, rot: 0.68 },
    { y: 1.98, rBot: 0.76, rTop: 0.26, h: 0.58, lobes: 9, rot: 0.15 },
    { y: 2.32, rBot: 0.61, rTop: 0.2, h: 0.52, lobes: 8, rot: 0.52 },
    { y: 2.63, rBot: 0.47, rTop: 0.14, h: 0.46, lobes: 7, rot: 0.88 },
    { y: 2.91, rBot: 0.34, rTop: 0.08, h: 0.4, lobes: 7, rot: 0.24 },
    { y: 3.16, rBot: 0.21, rTop: 0.015, h: 0.34, lobes: 6, rot: 0.6 },
  ];

  const baubleGeom = trackGeo(new THREE.SphereGeometry(0.052, 16, 12));
  const baubleCapGeom = trackGeo(new THREE.CylinderGeometry(0.016, 0.02, 0.024, 10));
  const candleStickGeom = trackGeo(new THREE.CylinderGeometry(0.013, 0.015, 0.11, 10));
  const candleHolderGeom = trackGeo(new THREE.CylinderGeometry(0.028, 0.018, 0.018, 12));
  const flameGeom = trackGeo(new THREE.ConeGeometry(0.018, 0.072, 8, 4, true));
  flameGeom.translate(0, 0.036, 0);

  tierSpecs.forEach((tier, tIdx) => {
    const boughGeo = trackGeo(
      createScallopedBoughGeometry(tier.rBot, tier.rTop, tier.h, tier.lobes, 0.22)
    );
    const boughMesh = new THREE.Mesh(boughGeo, pineMat);
    boughMesh.position.y = tier.y;
    boughMesh.rotation.y = tier.rot;
    boughMesh.castShadow = true;
    boughMesh.receiveShadow = true;
    treeGroup.add(boughMesh);

    // Snow cap softly sculpted over upper 48% of each bough tier (slightly raised along Y to avoid z-fighting)
    const capGeo = trackGeo(
      createScallopedBoughGeometry(
        tier.rBot * 0.88,
        tier.rTop * 0.96,
        tier.h * 0.46,
        tier.lobes,
        0.19
      )
    );
    const capMesh = new THREE.Mesh(capGeo, snowMat);
    capMesh.position.y = tier.y + tier.h * 0.295;
    capMesh.rotation.y = tier.rot;
    capMesh.receiveShadow = true;
    treeGroup.add(capMesh);

    // Draped antique brass garland between bough lobes on lower 6 tiers
    if (tIdx < 6) {
      const garlandPts: THREE.Vector3[] = [];
      const steps = 36;
      const gRadius = tier.rBot * 0.95;
      const baseGarlandY = tier.y - tier.h * 0.34;
      for (let s = 0; s <= steps; s++) {
        const theta = (s / steps) * Math.PI * 2 + tier.rot;
        const drape = Math.abs(Math.sin((s / steps) * Math.PI * tier.lobes * 0.5));
        garlandPts.push(
          new THREE.Vector3(
            Math.cos(theta) * (gRadius + 0.03 * drape),
            baseGarlandY + 0.06 - drape * 0.11,
            Math.sin(theta) * (gRadius + 0.03 * drape)
          )
        );
      }
      const curve = new THREE.CatmullRomCurve3(garlandPts, true);
      const garlandGeo = trackGeo(new THREE.TubeGeometry(curve, 72, 0.012, 6, true));
      const garlandMesh = new THREE.Mesh(garlandGeo, brassMat);
      treeGroup.add(garlandMesh);
    }

    // Antique crimson glass & brushed brass ornaments + beeswax clip candles
    if (tIdx < 7) {
      const count = Math.max(4, tier.lobes - 2);
      for (let j = 0; j < count; j++) {
        const angle = (j / count) * Math.PI * 2 + tier.rot + tIdx * 0.42;
        const rad = tier.rBot * 0.96;
        const ox = Math.cos(angle) * rad;
        const oz = Math.sin(angle) * rad;
        const oy = tier.y - tier.h * 0.34;

        // Alternate ornaments and beeswax clip candles
        if ((j + tIdx) % 3 === 0 && tIdx < 6) {
          const holder = new THREE.Mesh(candleHolderGeom, brassMat);
          holder.position.set(ox, oy + 0.09, oz);
          treeGroup.add(holder);

          const stick = new THREE.Mesh(candleStickGeom, candleWaxMat);
          stick.position.set(ox, oy + 0.145, oz);
          treeGroup.add(stick);

          const flameMat = trackMat(createFlameMaterial(tIdx * 7 + j, 1.55));
          flameMaterials.push(flameMat);
          const flame = new THREE.Mesh(flameGeom, flameMat);
          flame.position.set(ox, oy + 0.2, oz);
          treeGroup.add(flame);
        } else {
          const isBrass = (j + tIdx) % 2 === 0;
          const bauble = new THREE.Mesh(baubleGeom, isBrass ? brassMat : crimsonGlassMat);
          bauble.position.set(ox, oy - 0.02, oz);
          bauble.castShadow = true;
          treeGroup.add(bauble);

          const cap = new THREE.Mesh(baubleCapGeom, brassMat);
          cap.position.set(ox, oy + 0.036, oz);
          treeGroup.add(cap);
        }
      }
    }
  });

  // Beveled 8-pointed Antique Brass Star Finial with warm HDR core
  const starFinial = new THREE.Group();
  starFinial.position.set(0, 3.48, 0);
  treeGroup.add(starFinial);

  const starShape = createStarShape(8, 0.26, 0.1);
  const starGeom = trackGeo(
    new THREE.ExtrudeGeometry(starShape, {
      depth: 0.04,
      bevelEnabled: true,
      bevelThickness: 0.018,
      bevelSize: 0.015,
      bevelSegments: 3,
    })
  );
  starGeom.center();
  const starMesh = new THREE.Mesh(starGeom, brassMat);
  starFinial.add(starMesh);

  // Small HDR golden star heart so bloom softly halos the finial
  const starCoreGeom = trackGeo(new THREE.OctahedronGeometry(0.068, 1));
  const starCoreMat = trackMat(
    new THREE.MeshBasicMaterial({
      color: new THREE.Color(1.45, 1.15, 0.62),
      toneMapped: false,
    })
  );
  const starCore = new THREE.Mesh(starCoreGeom, starCoreMat);
  starFinial.add(starCore);

  // Brass stem collar mounting star finial onto tree apex
  const finialStem = new THREE.Mesh(
    trackGeo(new THREE.CylinderGeometry(0.018, 0.036, 0.22, 12)),
    brassMat
  );
  finialStem.position.y = -0.18;
  starFinial.add(finialStem);

  // =========================================================================
  // 4. MINIATURE ALPINE VILLAGE (Nordic Chapel + 3 Timber Cottages)
  // =========================================================================
  const buildCottage = (opts: {
    x: number;
    z: number;
    rotY: number;
    w: number;
    h: number;
    d: number;
    roofH: number;
    seed: number;
  }) => {
    const house = new THREE.Group();
    const groundY = getTerrainHeight(opts.x, opts.z);
    // Sink slightly into snow terrain so foundation is firmly grounded with zero floating edges
    house.position.set(opts.x, groundY - 0.09, opts.z);
    house.rotation.y = opts.rotY;

    // Stone plinth foundation
    const baseGeo = trackGeo(new THREE.BoxGeometry(opts.w + 0.05, 0.18, opts.d + 0.05));
    const baseMesh = new THREE.Mesh(baseGeo, stoneMat);
    baseMesh.position.y = 0.09;
    baseMesh.castShadow = true;
    baseMesh.receiveShadow = true;
    house.add(baseMesh);

    // Timber-plaster main walls
    const bodyGeo = trackGeo(new THREE.BoxGeometry(opts.w, opts.h, opts.d));
    const bodyMesh = new THREE.Mesh(bodyGeo, plasterMat);
    bodyMesh.position.y = 0.16 + opts.h * 0.5;
    bodyMesh.castShadow = true;
    bodyMesh.receiveShadow = true;
    house.add(bodyMesh);

    // Half-timbered corner posts & crossbeam framing
    const postGeo = trackGeo(new THREE.BoxGeometry(0.045, opts.h + 0.02, 0.045));
    for (const sx of [-1, 1]) {
      for (const sz of [-1, 1]) {
        const post = new THREE.Mesh(postGeo, darkTimberMat);
        post.position.set(
          sx * (opts.w * 0.5 + 0.006),
          0.16 + opts.h * 0.5,
          sz * (opts.d * 0.5 + 0.006)
        );
        house.add(post);
      }
    }
    const beltBeam = new THREE.Mesh(
      trackGeo(new THREE.BoxGeometry(opts.w + 0.04, 0.04, opts.d + 0.04)),
      darkTimberMat
    );
    beltBeam.position.y = 0.16 + opts.h * 0.54;
    house.add(beltBeam);

    // Extruded pitched gable roof (clean geometry with no z-fighting)
    const gableShape = new THREE.Shape();
    gableShape.moveTo(-opts.w * 0.5, 0);
    gableShape.lineTo(0, opts.roofH);
    gableShape.lineTo(opts.w * 0.5, 0);
    gableShape.closePath();
    const gableGeo = trackGeo(
      new THREE.ExtrudeGeometry(gableShape, { depth: opts.d, bevelEnabled: false })
    );
    gableGeo.translate(0, 0, -opts.d * 0.5);
    const gableMesh = new THREE.Mesh(gableGeo, plasterMat);
    gableMesh.position.y = 0.16 + opts.h;
    gableMesh.castShadow = true;
    house.add(gableMesh);

    // Overhanging dark timber roof slabs + thick snow blanket slabs
    const slopeLen = Math.hypot(opts.w * 0.56, opts.roofH * 1.05);
    const slopeAngle = Math.atan2(opts.roofH, opts.w * 0.5);
    const roofSlabGeo = trackGeo(new THREE.BoxGeometry(slopeLen, 0.055, opts.d + 0.18));
    const snowSlabGeo = trackGeo(
      new THREE.BoxGeometry(slopeLen + 0.04, 0.068, opts.d + 0.21)
    );

    for (const side of [-1, 1]) {
      const pivot = new THREE.Group();
      pivot.position.set(0, 0.16 + opts.h + opts.roofH + 0.02, 0);
      pivot.rotation.z = -side * slopeAngle;

      const roofSlab = new THREE.Mesh(roofSlabGeo, darkTimberMat);
      roofSlab.position.set(side * (slopeLen * 0.48), -0.025, 0);
      roofSlab.castShadow = true;
      pivot.add(roofSlab);

      const snowSlab = new THREE.Mesh(snowSlabGeo, snowMat);
      snowSlab.position.set(side * (slopeLen * 0.48), 0.036, 0);
      snowSlab.receiveShadow = true;
      pivot.add(snowSlab);

      house.add(pivot);
    }

    // Stone chimney + snow rim
    const chimney = new THREE.Mesh(
      trackGeo(new THREE.BoxGeometry(0.14, 0.46, 0.14)),
      stoneMat
    );
    chimney.position.set(opts.w * 0.24, 0.16 + opts.h + opts.roofH * 0.68, -opts.d * 0.18);
    chimney.castShadow = true;
    house.add(chimney);

    const chimneyCap = new THREE.Mesh(
      trackGeo(new THREE.BoxGeometry(0.18, 0.045, 0.18)),
      snowMat
    );
    chimneyCap.position.set(
      opts.w * 0.24,
      0.16 + opts.h + opts.roofH * 0.68 + 0.24,
      -opts.d * 0.18
    );
    house.add(chimneyCap);

    // Warm HDR Glowing Windows (front & sides) using custom ShaderMaterial
    const winMat = trackMat(createWindowGlowMaterial(opts.seed));
    windowMaterials.push(winMat);
    const winGeo = trackGeo(new THREE.PlaneGeometry(0.18, 0.2));
    const winFrameGeo = trackGeo(new THREE.BoxGeometry(0.22, 0.24, 0.025));

    const placeWindow = (wx: number, wy: number, wz: number, ry: number) => {
      const f = new THREE.Mesh(winFrameGeo, darkTimberMat);
      f.position.set(wx, wy, wz);
      f.rotation.y = ry;
      house.add(f);

      const pane = new THREE.Mesh(winGeo, winMat);
      pane.position.set(
        wx + Math.sin(ry) * 0.016,
        wy,
        wz + Math.cos(ry) * 0.016
      );
      pane.rotation.y = ry;
      house.add(pane);
    };

    const winY = 0.16 + opts.h * 0.56;
    placeWindow(-opts.w * 0.23, winY, opts.d * 0.5 + 0.008, 0);
    placeWindow(opts.w * 0.23, winY, opts.d * 0.5 + 0.008, 0);
    placeWindow(opts.w * 0.5 + 0.008, winY, 0, Math.PI / 2);
    placeWindow(-opts.w * 0.5 - 0.008, winY, 0, -Math.PI / 2);

    // Recessed oak cottage door
    const door = new THREE.Mesh(
      trackGeo(new THREE.BoxGeometry(0.18, 0.3, 0.035)),
      oakMat
    );
    door.position.set(0, 0.31, opts.d * 0.5 + 0.005);
    house.add(door);

    group.add(house);
    return {
      chimneyWorld: new THREE.Vector3(
        opts.x + opts.w * 0.24 * Math.cos(opts.rotY),
        groundY - 0.09 + 0.16 + opts.h + opts.roofH * 0.68 + 0.28,
        opts.z - opts.w * 0.24 * Math.sin(opts.rotY)
      ),
    };
  };

  // Place 3 handcrafted timber cottages around the alpine snow knoll
  const smokeEmitters = [
    buildCottage({
      x: 1.56,
      z: 0.72,
      rotY: -0.78,
      w: 0.74,
      h: 0.52,
      d: 0.62,
      roofH: 0.46,
      seed: 1.2,
    }),
    buildCottage({
      x: -1.68,
      z: 0.85,
      rotY: 0.62,
      w: 0.68,
      h: 0.48,
      d: 0.58,
      roofH: 0.42,
      seed: 2.7,
    }),
    buildCottage({
      x: 1.18,
      z: -1.45,
      rotY: -2.1,
      w: 0.64,
      h: 0.46,
      d: 0.56,
      roofH: 0.4,
      seed: 4.1,
    }),
  ];

  // Nordic Alpine Chapel (Era II focal monument — arched glowing lancets & copper belfry spire)
  {
    const chapel = new THREE.Group();
    const cx = -1.46;
    const cz = -1.12;
    const cy = getTerrainHeight(cx, cz) - 0.09;
    chapel.position.set(cx, cy, cz);
    chapel.rotation.y = 0.72;
    group.add(chapel);

    const naveW = 0.68;
    const naveH = 0.66;
    const naveD = 0.96;

    const stoneBase = new THREE.Mesh(
      trackGeo(new THREE.BoxGeometry(naveW + 0.06, 0.2, naveD + 0.06)),
      stoneMat
    );
    stoneBase.position.y = 0.1;
    chapel.add(stoneBase);

    const naveBody = new THREE.Mesh(
      trackGeo(new THREE.BoxGeometry(naveW, naveH, naveD)),
      plasterMat
    );
    naveBody.position.y = 0.18 + naveH * 0.5;
    naveBody.castShadow = true;
    naveBody.receiveShadow = true;
    chapel.add(naveBody);

    // Steep chapel gable & roof
    const cRoofH = 0.56;
    const gShape = new THREE.Shape();
    gShape.moveTo(-naveW * 0.5, 0);
    gShape.lineTo(0, cRoofH);
    gShape.lineTo(naveW * 0.5, 0);
    gShape.closePath();
    const gGeo = trackGeo(
      new THREE.ExtrudeGeometry(gShape, { depth: naveD, bevelEnabled: false })
    );
    gGeo.translate(0, 0, -naveD * 0.5);
    const gMesh = new THREE.Mesh(gGeo, plasterMat);
    gMesh.position.y = 0.18 + naveH;
    chapel.add(gMesh);

    const cSlopeLen = Math.hypot(naveW * 0.56, cRoofH * 1.04);
    const cAngle = Math.atan2(cRoofH, naveW * 0.5);
    const cRoofGeo = trackGeo(new THREE.BoxGeometry(cSlopeLen, 0.05, naveD + 0.18));
    const cSnowGeo = trackGeo(new THREE.BoxGeometry(cSlopeLen + 0.03, 0.062, naveD + 0.2));
    for (const side of [-1, 1]) {
      const p = new THREE.Group();
      p.position.set(0, 0.18 + naveH + cRoofH + 0.02, 0);
      p.rotation.z = -side * cAngle;
      const rMesh = new THREE.Mesh(cRoofGeo, darkTimberMat);
      rMesh.position.set(side * cSlopeLen * 0.48, -0.025, 0);
      p.add(rMesh);
      const sMesh = new THREE.Mesh(cSnowGeo, snowMat);
      sMesh.position.set(side * cSlopeLen * 0.48, 0.034, 0);
      p.add(sMesh);
      chapel.add(p);
    }

    // Belfry Bell Tower + Patinated Copper Spire + Brass Cross
    const tower = new THREE.Mesh(
      trackGeo(new THREE.BoxGeometry(0.32, 0.72, 0.32)),
      darkTimberMat
    );
    tower.position.set(0, 0.18 + naveH + 0.62, naveD * 0.28);
    tower.castShadow = true;
    chapel.add(tower);

    const spire = new THREE.Mesh(
      trackGeo(new THREE.ConeGeometry(0.24, 0.88, 6)),
      copperPatinaMat
    );
    spire.position.set(0, 0.18 + naveH + 1.4, naveD * 0.28);
    spire.castShadow = true;
    chapel.add(spire);

    // Brass cross finial atop spire
    const crossV = new THREE.Mesh(
      trackGeo(new THREE.BoxGeometry(0.018, 0.16, 0.018)),
      brassMat
    );
    crossV.position.set(0, 0.18 + naveH + 1.9, naveD * 0.28);
    chapel.add(crossV);
    const crossH = new THREE.Mesh(
      trackGeo(new THREE.BoxGeometry(0.1, 0.018, 0.018)),
      brassMat
    );
    crossH.position.set(0, 0.18 + naveH + 1.92, naveD * 0.28);
    chapel.add(crossH);

    // Tall warm chapel lancet windows
    const chapelWinMat = trackMat(createWindowGlowMaterial(6.5));
    chapelWinMat.uniforms.uIntensity.value = 1.52;
    windowMaterials.push(chapelWinMat);
    const lancetGeo = trackGeo(new THREE.PlaneGeometry(0.14, 0.36));

    // Side lancets
    for (const zOff of [-0.24, 0.04, 0.3]) {
      const rightL = new THREE.Mesh(lancetGeo, chapelWinMat);
      rightL.position.set(naveW * 0.5 + 0.012, 0.54, zOff);
      rightL.rotation.y = Math.PI / 2;
      chapel.add(rightL);

      const leftL = new THREE.Mesh(lancetGeo, chapelWinMat);
      leftL.position.set(-naveW * 0.5 - 0.012, 0.54, zOff);
      leftL.rotation.y = -Math.PI / 2;
      chapel.add(leftL);
    }
    // Rose window above chapel front entrance
    const roseWin = new THREE.Mesh(
      trackGeo(new THREE.CircleGeometry(0.11, 20)),
      chapelWinMat
    );
    roseWin.position.set(0, 0.72, naveD * 0.5 + 0.012);
    chapel.add(roseWin);
  }

  // =========================================================================
  // 5. TURNED BRASS STREET LANTERNS ALONG SNOW FOOTPATH
  // =========================================================================
  const lanternPostGeo = trackGeo(new THREE.CylinderGeometry(0.014, 0.026, 0.56, 10));
  const lanternHeadGeo = trackGeo(new THREE.CylinderGeometry(0.052, 0.036, 0.11, 6));
  const lanternCapGeo = trackGeo(new THREE.ConeGeometry(0.068, 0.06, 6));
  const lanternCoords: Array<[number, number]> = [
    [0.92, 1.55],
    [0.06, 1.95],
    [0.86, 0.22],
    [-0.78, 0.98],
  ];

  lanternCoords.forEach(([lx, lz], idx) => {
    const lGroup = new THREE.Group();
    const ly = getTerrainHeight(lx, lz) - 0.03;
    lGroup.position.set(lx, ly, lz);

    const post = new THREE.Mesh(lanternPostGeo, brassMat);
    post.position.y = 0.28;
    post.castShadow = true;
    lGroup.add(post);

    const glowMat = trackMat(createFlameMaterial(idx * 3.1 + 10, 1.48));
    flameMaterials.push(glowMat);
    const lanternGlass = new THREE.Mesh(lanternHeadGeo, glowMat);
    lanternGlass.position.y = 0.6;
    lGroup.add(lanternGlass);

    const cap = new THREE.Mesh(lanternCapGeo, brassMat);
    cap.position.y = 0.68;
    lGroup.add(cap);

    group.add(lGroup);
  });

  // =========================================================================
  // 6. ROMAN SOLSTICE BRASS ASTROLABE RING (Animated for Era I: Saturnalia)
  // =========================================================================
  const astrolabeGroup = new THREE.Group();
  astrolabeGroup.position.y = -0.35;
  group.add(astrolabeGroup);

  const outerRingGeo = trackGeo(new THREE.TorusGeometry(3.46, 0.024, 12, 120));
  outerRingGeo.rotateX(Math.PI / 2);
  const outerRing = new THREE.Mesh(outerRingGeo, brassMat);
  astrolabeGroup.add(outerRing);

  const eclipticRingGeo = trackGeo(new THREE.TorusGeometry(3.38, 0.018, 10, 110));
  eclipticRingGeo.rotateX(Math.PI / 2 - 0.41); // 23.5° Earth axial tilt — Solstice ecliptic!
  const eclipticRing = new THREE.Mesh(eclipticRingGeo, brassMat);
  astrolabeGroup.add(eclipticRing);

  // 12 brass solstice sun-markers along the ecliptic
  const markerGeo = trackGeo(new THREE.OctahedronGeometry(0.055, 0));
  for (let m = 0; m < 12; m++) {
    const a = (m / 12) * Math.PI * 2;
    const marker = new THREE.Mesh(markerGeo, brassMat);
    marker.position.set(Math.cos(a) * 3.46, 0, Math.sin(a) * 3.46);
    astrolabeGroup.add(marker);
  }

  // =========================================================================
  // 7. VOLUMETRIC CURLING WINTER MIST & CHIMNEY SMOKE WISPS
  // =========================================================================
  const mistMat = trackMat(createWinterMistMaterial());
  const mistPlane = new THREE.Mesh(
    trackGeo(new THREE.PlaneGeometry(8.6, 8.6)),
    mistMat
  );
  mistPlane.rotation.x = -Math.PI / 2;
  mistPlane.position.y = 0.14;
  group.add(mistPlane);

  // Soft rising chimney smoke puffs (InstancedMesh)
  const smokeCount = 24;
  const smokeGeom = trackGeo(new THREE.SphereGeometry(0.065, 8, 8));
  const smokeMat = trackMat(
    new THREE.MeshBasicMaterial({
      color: new THREE.Color('#C8CFCB'),
      transparent: true,
      opacity: 0.16,
      depthWrite: false,
    })
  );
  const smokeInst = new THREE.InstancedMesh(smokeGeom, smokeMat, smokeCount);
  group.add(smokeInst);

  // =========================================================================
  // 8. INSTANCED SWIRLING SNOWFALL (1,350 Crystalline Flakes in Wind Vortex)
  // =========================================================================
  const snowCount = 1350;
  const flakeGeo = trackGeo(new THREE.PlaneGeometry(0.062, 0.062));
  const flakeMat = trackMat(
    new THREE.MeshBasicMaterial({
      map: textures.snowflakeAlpha,
      transparent: true,
      opacity: 0.78,
      depthWrite: false,
      side: THREE.DoubleSide,
      color: new THREE.Color('#F2EFE7'),
    })
  );
  const snowInst = new THREE.InstancedMesh(flakeGeo, flakeMat, snowCount);
  snowInst.frustumCulled = false;
  group.add(snowInst);

  interface FlakeState {
    radius: number;
    angle: number;
    y: number;
    speedY: number;
    angularVel: number;
    scale: number;
    phase: number;
  }
  const flakes: FlakeState[] = [];
  for (let i = 0; i < snowCount; i++) {
    const r = 0.35 + Math.pow(Math.random(), 0.72) * 5.2;
    flakes.push({
      radius: r,
      angle: Math.random() * Math.PI * 2,
      y: Math.random() * 6.4 - 0.5,
      speedY: 0.22 + Math.random() * 0.38,
      angularVel: (0.12 + Math.random() * 0.24) * (1.2 / (0.6 + r * 0.35)),
      scale: 0.45 + Math.random() * 0.95,
      phase: Math.random() * Math.PI * 2,
    });
  }

  // Warm central village candle/hearth point light
  const hearthLight = new THREE.PointLight('#E8A656', 4.4, 9.5, 1.6);
  hearthLight.position.set(0.25, 1.35, 0.85);
  group.add(hearthLight);

  // Reusable dummy Object3D for zero-GC matrix updates
  const dummy = new THREE.Object3D();
  let solsticeTarget = 0;
  let solsticeCurrent = 0;

  return {
    group,
    astrolabeGroup,
    starFinial,
    hearthLight,
    setSolsticeMode: (weight: number) => {
      solsticeTarget = weight;
    },
    update: (elapsed: number, dt: number) => {
      // Animate shaders
      for (const m of windowMaterials) {
        m.uniforms.uTime.value = elapsed;
      }
      for (const f of flameMaterials) {
        f.uniforms.uTime.value = elapsed;
      }
      mistMat.uniforms.uTime.value = elapsed;

      // Subtle living hearth flicker
      hearthLight.intensity =
        4.2 + Math.sin(elapsed * 3.8) * 0.26 + Math.sin(elapsed * 8.1) * 0.12;

      // Gentle celestial rotation on star finial
      starFinial.rotation.y = Math.sin(elapsed * 0.45) * 0.22;

      // Smooth Solstice brass astrolabe emergence in Era I
      solsticeCurrent += (solsticeTarget - solsticeCurrent) * Math.min(1, dt * 3.2);
      astrolabeGroup.position.y = THREE.MathUtils.lerp(-0.48, 0.46, solsticeCurrent);
      astrolabeGroup.scale.setScalar(THREE.MathUtils.lerp(0.86, 1.02, solsticeCurrent));
      astrolabeGroup.rotation.y = elapsed * 0.14;
      astrolabeGroup.visible = solsticeCurrent > 0.02;

      // Update swirling InstancedMesh snowfall
      const clampedDt = Math.min(dt, 0.05);
      for (let i = 0; i < snowCount; i++) {
        const f = flakes[i];
        f.y -= f.speedY * clampedDt;
        f.angle += f.angularVel * clampedDt;
        if (f.y < -0.55) {
          f.y = 5.85;
        }
        const swirlOffset = Math.sin(elapsed * 0.85 + f.phase) * 0.18;
        const x = Math.cos(f.angle) * (f.radius + swirlOffset);
        const z = Math.sin(f.angle) * (f.radius + swirlOffset);
        dummy.position.set(x, f.y, z);
        dummy.rotation.set(
          elapsed * 0.8 + f.phase,
          elapsed * 0.6 + f.angle,
          f.phase
        );
        dummy.scale.setScalar(f.scale);
        dummy.updateMatrix();
        snowInst.setMatrixAt(i, dummy.matrix);
      }
      snowInst.instanceMatrix.needsUpdate = true;

      // Update drifting chimney smoke wisps
      for (let i = 0; i < smokeCount; i++) {
        const emitter = smokeEmitters[i % smokeEmitters.length];
        const cycle = (elapsed * 0.26 + i * 0.37) % 1.0;
        const sx = emitter.chimneyWorld.x + Math.sin(cycle * 5.0 + i) * 0.12 * cycle;
        const sy = emitter.chimneyWorld.y + cycle * 0.92;
        const sz = emitter.chimneyWorld.z + cycle * 0.16;
        const sScale = 0.55 + cycle * 1.45;
        dummy.position.set(sx, sy, sz);
        dummy.rotation.set(0, elapsed * 0.3, 0);
        dummy.scale.setScalar(sScale * (1.0 - cycle * 0.45));
        dummy.updateMatrix();
        smokeInst.setMatrixAt(i, dummy.matrix);
      }
      smokeInst.instanceMatrix.needsUpdate = true;
    },
    dispose: () => {
      disposables.forEach((d) => d.dispose());
    },
  };
}
