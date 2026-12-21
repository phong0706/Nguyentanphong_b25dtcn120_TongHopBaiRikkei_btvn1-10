import * as THREE from 'three';
import { createProceduralTextureSet, type ProceduralTextureSet } from './proceduralTextures';

export interface MaterialBible {
  // Heritage & Architectural Materials (warmed & luminous)
  carvedWalnut: THREE.MeshStandardMaterial;
  carvedEbony: THREE.MeshStandardMaterial;
  antiqueBrass: THREE.MeshStandardMaterial;
  patinatedBronze: THREE.MeshStandardMaterial;
  agedLimestone: THREE.MeshStandardMaterial;
  beeswax: THREE.MeshPhysicalMaterial;
  candleFlame: THREE.MeshBasicMaterial;
  woolFeltCrimson: THREE.MeshPhysicalMaterial;
  woolFeltMoss: THREE.MeshPhysicalMaterial;
  winterPineDeep: THREE.MeshStandardMaterial;
  winterPineFrosted: THREE.MeshStandardMaterial;
  forgedIron: THREE.MeshStandardMaterial;
  vellumPaper: THREE.MeshStandardMaterial;
  lanternGlass: THREE.MeshPhysicalMaterial;

  // Stylized Animated 3D Christmas Materials
  snowFluffy: THREE.MeshStandardMaterial;
  santaVelvetRed: THREE.MeshPhysicalMaterial;
  santaFurWhite: THREE.MeshStandardMaterial;
  skinWarm: THREE.MeshStandardMaterial;
  cheekRosy: THREE.MeshStandardMaterial;
  eyeGlossy: THREE.MeshPhysicalMaterial;
  reindeerCoat: THREE.MeshStandardMaterial;
  reindeerCream: THREE.MeshStandardMaterial;
  goldGleam: THREE.MeshStandardMaterial;
  fairyLightGold: THREE.MeshBasicMaterial;
  fairyLightWarmRed: THREE.MeshBasicMaterial;
  ornamentRuby: THREE.MeshPhysicalMaterial;
  ornamentGold: THREE.MeshPhysicalMaterial;
  ornamentSapphire: THREE.MeshPhysicalMaterial;
  rudolphNose: THREE.MeshStandardMaterial;
  choirRobeCrimson: THREE.MeshPhysicalMaterial;
  choirRobeMidnight: THREE.MeshPhysicalMaterial;
  choirLaceWhite: THREE.MeshStandardMaterial;
  mouthInterior: THREE.MeshStandardMaterial;
  hairBrown: THREE.MeshStandardMaterial;
  hairBlonde: THREE.MeshStandardMaterial;
  hairDark: THREE.MeshStandardMaterial;
  hairSilver: THREE.MeshStandardMaterial;

  textures: ProceduralTextureSet;
  dispose: () => void;
}

/**
 * Unified Stylized Animated 3D Christmas Material Bible:
 * Rich, warm, tactile Pixar/storybook animated 3D finishes—plush crimson velvet,
 * fluffy snow-white fur, gleaming Christmas gold, frosted alpine spruce, glowing fairy bulbs,
 * warm honey-walnut wood, and radiant beeswax candles.
 */
export function createMaterialBible(): MaterialBible {
  const textures = createProceduralTextureSet();

  const carvedWalnut = new THREE.MeshStandardMaterial({
    color: new THREE.Color('#613d26'),
    roughness: 0.62,
    metalness: 0.06,
    bumpMap: textures.woodBump,
    bumpScale: 0.022,
  });

  const carvedEbony = new THREE.MeshStandardMaterial({
    color: new THREE.Color('#272226'),
    roughness: 0.52,
    metalness: 0.1,
    bumpMap: textures.woodBump,
    bumpScale: 0.015,
  });

  const antiqueBrass = new THREE.MeshStandardMaterial({
    color: new THREE.Color('#ebb954'),
    roughness: 0.26,
    metalness: 0.85,
    emissive: new THREE.Color('#5c3b08'),
    emissiveIntensity: 0.16,
    bumpMap: textures.brassBump,
    bumpScale: 0.012,
  });

  const patinatedBronze = new THREE.MeshStandardMaterial({
    color: new THREE.Color('#d9a446'),
    roughness: 0.3,
    metalness: 0.86,
    emissive: new THREE.Color('#4d3106'),
    emissiveIntensity: 0.14,
    bumpMap: textures.brassBump,
    bumpScale: 0.016,
  });

  const agedLimestone = new THREE.MeshStandardMaterial({
    color: new THREE.Color('#cfc6b8'),
    roughness: 0.82,
    metalness: 0.02,
    bumpMap: textures.limestoneBump,
    bumpScale: 0.025,
  });

  const beeswax = new THREE.MeshPhysicalMaterial({
    color: new THREE.Color('#fff0c8'),
    emissive: new THREE.Color('#f5a638'),
    emissiveIntensity: 0.32,
    roughness: 0.38,
    metalness: 0.0,
    transmission: 0.22,
    thickness: 0.6,
  });

  const candleFlame = new THREE.MeshBasicMaterial({
    color: new THREE.Color('#fff0a8'),
    toneMapped: false,
  });

  const woolFeltCrimson = new THREE.MeshPhysicalMaterial({
    color: new THREE.Color('#c82834'),
    roughness: 0.84,
    metalness: 0.0,
    sheen: 0.85,
    sheenColor: new THREE.Color('#ff8086'),
    bumpMap: textures.feltBump,
    bumpScale: 0.018,
  });

  const woolFeltMoss = new THREE.MeshPhysicalMaterial({
    color: new THREE.Color('#226348'),
    roughness: 0.86,
    metalness: 0.0,
    sheen: 0.65,
    sheenColor: new THREE.Color('#66b58f'),
  });

  const winterPineDeep = new THREE.MeshStandardMaterial({
    color: new THREE.Color('#19583e'),
    roughness: 0.66,
    metalness: 0.03,
    bumpMap: textures.feltBump,
    bumpScale: 0.014,
  });

  const winterPineFrosted = new THREE.MeshStandardMaterial({
    color: new THREE.Color('#297856'),
    roughness: 0.58,
    metalness: 0.05,
    bumpMap: textures.limestoneBump,
    bumpScale: 0.012,
  });

  const forgedIron = new THREE.MeshStandardMaterial({
    color: new THREE.Color('#343942'),
    roughness: 0.48,
    metalness: 0.82,
  });

  const vellumPaper = new THREE.MeshStandardMaterial({
    color: new THREE.Color('#f6ecd4'),
    roughness: 0.82,
    metalness: 0.0,
    side: THREE.DoubleSide,
  });

  const lanternGlass = new THREE.MeshPhysicalMaterial({
    color: new THREE.Color('#fff0bf'),
    emissive: new THREE.Color('#ffbe52'),
    emissiveIntensity: 0.45,
    roughness: 0.14,
    transparent: true,
    opacity: 0.68,
  });

  // --- Stylized Animated Christmas Character Materials ---
  const snowFluffy = new THREE.MeshStandardMaterial({
    color: new THREE.Color('#f0f6ff'),
    emissive: new THREE.Color('#4a6e9e'),
    emissiveIntensity: 0.14,
    roughness: 0.88,
    metalness: 0.02,
    bumpMap: textures.limestoneBump,
    bumpScale: 0.012,
  });

  const santaVelvetRed = new THREE.MeshPhysicalMaterial({
    color: new THREE.Color('#d42430'),
    emissive: new THREE.Color('#4a080d'),
    emissiveIntensity: 0.15,
    roughness: 0.72,
    metalness: 0.02,
    sheen: 0.9,
    sheenRoughness: 0.6,
    sheenColor: new THREE.Color('#ff8e94'),
    bumpMap: textures.feltBump,
    bumpScale: 0.015,
  });

  const santaFurWhite = new THREE.MeshStandardMaterial({
    color: new THREE.Color('#fffaf4'),
    emissive: new THREE.Color('#6b6358'),
    emissiveIntensity: 0.12,
    roughness: 0.92,
    metalness: 0.0,
    bumpMap: textures.feltBump,
    bumpScale: 0.025,
  });

  const skinWarm = new THREE.MeshStandardMaterial({
    color: new THREE.Color('#ffcfb0'),
    roughness: 0.56,
    metalness: 0.0,
  });

  const cheekRosy = new THREE.MeshStandardMaterial({
    color: new THREE.Color('#f28585'),
    roughness: 0.65,
    metalness: 0.0,
  });

  const eyeGlossy = new THREE.MeshPhysicalMaterial({
    color: new THREE.Color('#141720'),
    roughness: 0.08,
    metalness: 0.1,
    clearcoat: 1.0,
  });

  const reindeerCoat = new THREE.MeshStandardMaterial({
    color: new THREE.Color('#a4683c'),
    emissive: new THREE.Color('#2b1607'),
    emissiveIntensity: 0.1,
    roughness: 0.74,
    metalness: 0.02,
    bumpMap: textures.feltBump,
    bumpScale: 0.014,
  });

  const reindeerCream = new THREE.MeshStandardMaterial({
    color: new THREE.Color('#f4e3c6'),
    roughness: 0.8,
    metalness: 0.0,
  });

  const goldGleam = new THREE.MeshStandardMaterial({
    color: new THREE.Color('#ffd05c'),
    emissive: new THREE.Color('#9e6808'),
    emissiveIntensity: 0.25,
    roughness: 0.22,
    metalness: 0.9,
  });

  const fairyLightGold = new THREE.MeshBasicMaterial({
    color: new THREE.Color('#ffe58c'),
    toneMapped: false,
  });

  const fairyLightWarmRed = new THREE.MeshBasicMaterial({
    color: new THREE.Color('#ff6e6e'),
    toneMapped: false,
  });

  const ornamentRuby = new THREE.MeshPhysicalMaterial({
    color: new THREE.Color('#db2638'),
    roughness: 0.14,
    metalness: 0.45,
    clearcoat: 1.0,
    emissive: new THREE.Color('#570912'),
    emissiveIntensity: 0.2,
  });

  const ornamentGold = new THREE.MeshPhysicalMaterial({
    color: new THREE.Color('#f7c64e'),
    roughness: 0.16,
    metalness: 0.85,
    clearcoat: 0.9,
    emissive: new THREE.Color('#6e4804'),
    emissiveIntensity: 0.2,
  });

  const ornamentSapphire = new THREE.MeshPhysicalMaterial({
    color: new THREE.Color('#3b82d6'),
    roughness: 0.14,
    metalness: 0.55,
    clearcoat: 1.0,
    emissive: new THREE.Color('#0c2854'),
    emissiveIntensity: 0.22,
  });

  const rudolphNose = new THREE.MeshStandardMaterial({
    color: new THREE.Color('#ff3342'),
    emissive: new THREE.Color('#ff2b3a'),
    emissiveIntensity: 1.9,
    roughness: 0.2,
    toneMapped: false,
  });

  const choirRobeCrimson = new THREE.MeshPhysicalMaterial({
    color: new THREE.Color('#b82030'),
    emissive: new THREE.Color('#36060c'),
    emissiveIntensity: 0.16,
    roughness: 0.72,
    sheen: 0.85,
    sheenColor: new THREE.Color('#ff8890'),
  });

  const choirRobeMidnight = new THREE.MeshPhysicalMaterial({
    color: new THREE.Color('#1a2b4d'),
    emissive: new THREE.Color('#081022'),
    emissiveIntensity: 0.15,
    roughness: 0.65,
    sheen: 0.7,
    sheenColor: new THREE.Color('#597dbd'),
  });

  const choirLaceWhite = new THREE.MeshStandardMaterial({
    color: new THREE.Color('#fff9ee'),
    emissive: new THREE.Color('#574e40'),
    emissiveIntensity: 0.12,
    roughness: 0.82,
  });

  const mouthInterior = new THREE.MeshStandardMaterial({
    color: new THREE.Color('#611822'),
    roughness: 0.9,
  });

  const hairBrown = new THREE.MeshStandardMaterial({ color: new THREE.Color('#4f2e1c'), roughness: 0.72 });
  const hairBlonde = new THREE.MeshStandardMaterial({ color: new THREE.Color('#d8a856'), roughness: 0.68 });
  const hairDark = new THREE.MeshStandardMaterial({ color: new THREE.Color('#1f1d24'), roughness: 0.65 });
  const hairSilver = new THREE.MeshStandardMaterial({ color: new THREE.Color('#e6ebf2'), roughness: 0.7 });

  const materials: THREE.Material[] = [
    carvedWalnut,
    carvedEbony,
    antiqueBrass,
    patinatedBronze,
    agedLimestone,
    beeswax,
    candleFlame,
    woolFeltCrimson,
    woolFeltMoss,
    winterPineDeep,
    winterPineFrosted,
    forgedIron,
    vellumPaper,
    lanternGlass,
    snowFluffy,
    santaVelvetRed,
    santaFurWhite,
    skinWarm,
    cheekRosy,
    eyeGlossy,
    reindeerCoat,
    reindeerCream,
    goldGleam,
    fairyLightGold,
    fairyLightWarmRed,
    ornamentRuby,
    ornamentGold,
    ornamentSapphire,
    rudolphNose,
    choirRobeCrimson,
    choirRobeMidnight,
    choirLaceWhite,
    mouthInterior,
    hairBrown,
    hairBlonde,
    hairDark,
    hairSilver,
  ];

  return {
    carvedWalnut,
    carvedEbony,
    antiqueBrass,
    patinatedBronze,
    agedLimestone,
    beeswax,
    candleFlame,
    woolFeltCrimson,
    woolFeltMoss,
    winterPineDeep,
    winterPineFrosted,
    forgedIron,
    vellumPaper,
    lanternGlass,
    snowFluffy,
    santaVelvetRed,
    santaFurWhite,
    skinWarm,
    cheekRosy,
    eyeGlossy,
    reindeerCoat,
    reindeerCream,
    goldGleam,
    fairyLightGold,
    fairyLightWarmRed,
    ornamentRuby,
    ornamentGold,
    ornamentSapphire,
    rudolphNose,
    choirRobeCrimson,
    choirRobeMidnight,
    choirLaceWhite,
    mouthInterior,
    hairBrown,
    hairBlonde,
    hairDark,
    hairSilver,
    textures,
    dispose: () => {
      materials.forEach((m) => m.dispose());
      textures.dispose();
    },
  };
}
