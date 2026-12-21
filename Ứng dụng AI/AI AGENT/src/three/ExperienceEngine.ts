import * as THREE from 'three';
import gsap from 'gsap';
import { EffectComposer } from 'three/examples/jsm/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/examples/jsm/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/examples/jsm/postprocessing/UnrealBloomPass.js';
import { ShaderPass } from 'three/examples/jsm/postprocessing/ShaderPass.js';
import { OutputPass } from 'three/examples/jsm/postprocessing/OutputPass.js';

import type { AnatomyPartId } from '../data/types';
import { createProceduralTextureLibrary } from './textures';
import { EditorialFinishShader } from './shaders';
import { createDioramaScene, type DioramaSceneRig } from './dioramaScene';
import {
  createSantaCollectibleScene,
  type SantaCollectibleRig,
} from './santaCollectibleScene';

export type StageMode =
  | 'hero'
  | 'era-0'
  | 'era-1'
  | 'era-2'
  | 'era-3'
  | 'santa'
  | 'atlas';

export interface ProjectedAnchor {
  id: AnatomyPartId;
  x: number;
  y: number;
  visible: boolean;
}

interface CameraPreset {
  pos: [number, number, number];
  target: [number, number, number];
  fov: number;
  offsetXDesktop: number; // fraction of viewport width (negative shifts 3D subject right)
  offsetYMobile: number;
  dioramaRotY?: number;
}

const CAMERA_PRESETS: Record<Exclude<StageMode, 'atlas'>, CameraPreset> = {
  hero: {
    pos: [0.3, 3.15, 7.65],
    target: [0.0, 1.38, 0.0],
    fov: 36,
    offsetXDesktop: -0.22,
    offsetYMobile: 0.14,
    dioramaRotY: 0.28,
  },
  // Era I: Saturnalia & Sol Invictus — low warm golden angle highlighting brass solstice astrolabe & hearth lanterns
  'era-0': {
    pos: [2.85, 2.05, 5.45],
    target: [0.2, 0.85, 0.35],
    fov: 36,
    offsetXDesktop: -0.255,
    offsetYMobile: 0.12,
    dioramaRotY: 0.65,
  },
  // Era II: 4th-Century Milestone — glides to frame the Nordic timber chapel & arched glowing lancet windows
  'era-1': {
    pos: [-4.15, 2.35, -3.55],
    target: [-1.1, 1.05, -0.85],
    fov: 34,
    offsetXDesktop: -0.255,
    offsetYMobile: 0.12,
    dioramaRotY: 0.12,
  },
  // Era III: 19th-Century Tannenbaum & First Card — intimate sculptural view of candlelit pine boughs, ornaments & star finial
  'era-2': {
    pos: [2.3, 2.95, 3.95],
    target: [-0.15, 1.95, -0.2],
    fov: 35,
    offsetXDesktop: -0.255,
    offsetYMobile: 0.12,
    dioramaRotY: -0.52,
  },
  // Era IV: Global Modern Winter — elevated panoramic diorama overview showing entire glowing village & compass plinth
  'era-3': {
    pos: [-3.9, 4.55, 6.25],
    target: [0.0, 1.15, 0.0],
    fov: 38,
    offsetXDesktop: -0.255,
    offsetYMobile: 0.12,
    dioramaRotY: 1.05,
  },
  // Collector's Cabinet: Wooden & Brass Santa Figurine + Storm Lantern + Oak Sleigh & Reindeer
  santa: {
    pos: [0.25, 2.15, 5.75],
    target: [0.1, 0.96, 0.05],
    fov: 34,
    offsetXDesktop: 0.21,
    offsetYMobile: 0.16,
  },
};

const ANATOMY_CAMERA_PRESETS: Record<
  AnatomyPartId,
  { pos: [number, number, number]; target: [number, number, number]; rotY: number }
> = {
  coat: {
    pos: [-1.85, 1.68, 3.25],
    target: [-0.72, 1.08, 0.22],
    rotY: 0.24,
  },
  belt: {
    pos: [-0.65, 1.24, 2.75],
    target: [-0.66, 1.02, 0.45],
    rotY: -0.18,
  },
  lantern: {
    pos: [0.42, 1.44, 2.88],
    target: [-0.12, 1.02, 0.85],
    rotY: -0.32,
  },
  sleigh: {
    pos: [2.85, 1.56, 3.65],
    target: [0.82, 0.72, 0.15],
    rotY: -0.44,
  },
  pack: {
    pos: [-0.45, 1.92, 3.35],
    target: [0.22, 0.86, -0.28],
    rotY: 0.56,
  },
};

/**
 * Generates a warm candlelit museum studio reflection environment via PMREM
 * so brushed antique brass, glass baubles, and velvet sheen catch tactile highlights.
 */
function buildMuseumEnvironment(renderer: THREE.WebGLRenderer): THREE.Texture {
  const pmrem = new THREE.PMREMGenerator(renderer);
  pmrem.compileEquirectangularShader();

  const envScene = new THREE.Scene();
  envScene.background = new THREE.Color('#0E1612');

  // Warm overhead gallery amber softbox
  const warmPanel = new THREE.Mesh(
    new THREE.PlaneGeometry(14, 14),
    new THREE.MeshBasicMaterial({ color: new THREE.Color('#F2C582'), side: THREE.DoubleSide })
  );
  warmPanel.position.set(5, 7, 6);
  warmPanel.lookAt(0, 0, 0);
  envScene.add(warmPanel);

  // Cool silver-pine winter moonlight panel on opposite side
  const coolPanel = new THREE.Mesh(
    new THREE.PlaneGeometry(16, 10),
    new THREE.MeshBasicMaterial({ color: new THREE.Color('#56737A'), side: THREE.DoubleSide })
  );
  coolPanel.position.set(-8, 5, -5);
  coolPanel.lookAt(0, 0, 0);
  envScene.add(coolPanel);

  // Subtle brass bounce rim behind subject
  const rimPanel = new THREE.Mesh(
    new THREE.PlaneGeometry(10, 8),
    new THREE.MeshBasicMaterial({ color: new THREE.Color('#D59B4E'), side: THREE.DoubleSide })
  );
  rimPanel.position.set(0, 3, -9);
  rimPanel.lookAt(0, 0, 0);
  envScene.add(rimPanel);

  const envRT = pmrem.fromScene(envScene, 0.04);
  pmrem.dispose();
  warmPanel.geometry.dispose();
  (warmPanel.material as THREE.Material).dispose();
  coolPanel.geometry.dispose();
  (coolPanel.material as THREE.Material).dispose();
  rimPanel.geometry.dispose();
  (rimPanel.material as THREE.Material).dispose();
  return envRT.texture;
}

export class ExperienceEngine {
  private container: HTMLElement;
  private renderer: THREE.WebGLRenderer;
  private scene: THREE.Scene;
  private camera: THREE.PerspectiveCamera;
  private composer: EffectComposer;
  private bloomPass: UnrealBloomPass;
  private finishPass: ShaderPass;
  private envTexture: THREE.Texture;

  private textures: ReturnType<typeof createProceduralTextureLibrary>;
  private diorama: DioramaSceneRig;
  private santa: SantaCollectibleRig;

  private keyLight: THREE.DirectionalLight;
  private rimLight: THREE.SpotLight;
  private fillLight: THREE.HemisphereLight;

  private rafId = 0;
  private clock = new THREE.Clock();
  private disposed = false;
  private paused = false;

  private width = 1;
  private height = 1;
  private mode: StageMode = 'hero';
  private activeAnatomy: AnatomyPartId | null = null;

  // Smooth animated camera & stage rig state
  private camState = {
    px: 0.3,
    py: 3.15,
    pz: 7.65,
    tx: 0.0,
    ty: 1.38,
    tz: 0.0,
    fov: 36,
    offsetX: -0.22,
    offsetY: 0,
    dioramaY: 0,
    dioramaRotY: 0.28,
    santaY: -6.5,
    santaScale: 0.85,
  };

  // Interactive turntable rotation state (for Collector's Cabinet drag)
  private userTurnOffset = 0;
  private targetTurnOffset = 0;
  private baseSantaRotY = 0;

  // Subtle pointer parallax
  private pointerX = 0;
  private pointerY = 0;
  private smoothPointerX = 0;
  private smoothPointerY = 0;

  // Reusable projection vector (zero GC)
  private projVec = new THREE.Vector3();
  private onProjectAnchors?: (anchors: ProjectedAnchor[]) => void;

  constructor(
    container: HTMLElement,
    onProjectAnchors?: (anchors: ProjectedAnchor[]) => void
  ) {
    this.container = container;
    this.onProjectAnchors = onProjectAnchors;
    this.width = Math.max(container.clientWidth, window.innerWidth);
    this.height = Math.max(container.clientHeight, window.innerHeight);

    // 1. Renderer configured for ACESFilmic & clamped DPR <= 2
    this.renderer = new THREE.WebGLRenderer({
      antialias: true,
      powerPreference: 'high-performance',
      alpha: false,
    });
    this.renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    this.renderer.setSize(this.width, this.height);
    this.renderer.toneMapping = THREE.ACESFilmicToneMapping;
    this.renderer.toneMappingExposure = 1.08;
    this.renderer.shadowMap.enabled = true;
    this.renderer.shadowMap.type = THREE.PCFSoftShadowMap;
    this.renderer.domElement.style.display = 'block';
    this.renderer.domElement.style.width = '100%';
    this.renderer.domElement.style.height = '100%';
    container.appendChild(this.renderer.domElement);

    // 2. Scene & Museum Environment
    this.scene = new THREE.Scene();
    this.scene.background = new THREE.Color('#0D1310');
    this.scene.fog = new THREE.FogExp2('#0D1310', 0.032);

    this.envTexture = buildMuseumEnvironment(this.renderer);
    this.scene.environment = this.envTexture;
    this.scene.environmentIntensity = 0.72;

    // 3. Camera
    this.camera = new THREE.PerspectiveCamera(36, this.width / this.height, 0.1, 60);
    this.camera.position.set(this.camState.px, this.camState.py, this.camState.pz);

    // 4. Museum Lighting Rig (Warm candlelight key, winter pine skylight, brass rim)
    this.fillLight = new THREE.HemisphereLight('#8FA5A0', '#181E1A', 0.62);
    this.scene.add(this.fillLight);

    this.keyLight = new THREE.DirectionalLight('#FFE5BC', 1.85);
    this.keyLight.position.set(5.5, 8.2, 6.4);
    this.keyLight.castShadow = true;
    this.keyLight.shadow.mapSize.set(1024, 1024);
    this.keyLight.shadow.camera.near = 1;
    this.keyLight.shadow.camera.far = 24;
    const d = 5.5;
    this.keyLight.shadow.camera.left = -d;
    this.keyLight.shadow.camera.right = d;
    this.keyLight.shadow.camera.top = d;
    this.keyLight.shadow.camera.bottom = -d;
    this.keyLight.shadow.bias = -0.0005;
    this.keyLight.shadow.normalBias = 0.025;
    this.scene.add(this.keyLight);

    // Warm candle rim light sculpting silhouettes from rear-left
    this.rimLight = new THREE.SpotLight('#E8A656', 18.0, 22, Math.PI / 3.4, 0.65, 1.4);
    this.rimLight.position.set(-4.6, 5.2, -4.8);
    this.scene.add(this.rimLight);

    // 5. Procedural Textures & 3D Diorama + Santa Collectible
    this.textures = createProceduralTextureLibrary();
    this.diorama = createDioramaScene(this.textures);
    this.diorama.group.rotation.y = this.camState.dioramaRotY;
    this.scene.add(this.diorama.group);

    this.santa = createSantaCollectibleScene(this.textures);
    this.santa.group.position.y = this.camState.santaY;
    this.santa.group.visible = false;
    this.scene.add(this.santa.group);

    // 6. Selective High-Threshold Post-Processing Pipeline
    this.composer = new EffectComposer(this.renderer);
    this.composer.addPass(new RenderPass(this.scene, this.camera));

    // Strictly high luminance threshold (>= 1.08) so ONLY flames, star core & hearth windows bloom
    this.bloomPass = new UnrealBloomPass(
      new THREE.Vector2(this.width, this.height),
      0.42, // restrained strength
      0.52, // soft radius
      1.08 // luminance threshold > 1.05 as required
    );
    this.composer.addPass(this.bloomPass);

    this.finishPass = new ShaderPass(EditorialFinishShader);
    this.composer.addPass(this.finishPass);
    this.composer.addPass(new OutputPass());

    // Events
    window.addEventListener('resize', this.handleResize);
    window.addEventListener('pointermove', this.handlePointerMove, { passive: true });
    document.addEventListener('visibilitychange', this.handleVisibility);

    this.applyResponsiveOffsets(true);
    this.animate();
  }

  private isDesktop(): boolean {
    return this.width >= 1024;
  }

  private handlePointerMove = (e: PointerEvent) => {
    this.pointerX = (e.clientX / Math.max(1, this.width) - 0.5) * 2;
    this.pointerY = (e.clientY / Math.max(1, this.height) - 0.5) * 2;
  };

  private handleVisibility = () => {
    this.paused = document.hidden;
    if (!this.paused) {
      this.clock.getDelta();
    }
  };

  private handleResize = () => {
    if (this.disposed) return;
    this.width = Math.max(this.container.clientWidth, window.innerWidth);
    this.height = Math.max(this.container.clientHeight, window.innerHeight);
    this.renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    this.renderer.setSize(this.width, this.height);
    this.composer.setSize(this.width, this.height);
    this.bloomPass.setSize(this.width, this.height);
    this.camera.aspect = this.width / this.height;
    this.applyResponsiveOffsets(true);
  };

  private applyResponsiveOffsets(immediate = false) {
    if (this.mode === 'atlas') return;
    const preset = CAMERA_PRESETS[this.mode];
    const targetOffsetX = this.isDesktop() ? preset.offsetXDesktop : 0;
    const targetOffsetY = this.isDesktop() ? 0 : preset.offsetYMobile;
    if (immediate) {
      this.camState.offsetX = targetOffsetX;
      this.camState.offsetY = targetOffsetY;
    } else {
      gsap.to(this.camState, {
        offsetX: targetOffsetX,
        offsetY: targetOffsetY,
        duration: 1.15,
        ease: 'power3.inOut',
        overwrite: 'auto',
      });
    }
  }

  public setStageMode(nextMode: StageMode) {
    if (this.mode === nextMode) return;
    this.mode = nextMode;

    if (nextMode === 'atlas') {
      // Gently dim & lift out of view while user explores the parchment World Atlas
      gsap.to(this.camState, {
        santaY: -6.5,
        dioramaY: -6.5,
        duration: 0.9,
        ease: 'power2.inOut',
        overwrite: 'auto',
      });
      return;
    }

    const preset = CAMERA_PRESETS[nextMode];
    const isSanta = nextMode === 'santa';

    // Show Solstice brass astrolabe specifically during Era I (Saturnalia & Sol Invictus)
    this.diorama.setSolsticeMode(nextMode === 'era-0' ? 1 : 0);

    // Subtle atmospheric lighting mood shifts per historical chapter
    if (nextMode === 'era-0') {
      gsap.to(this.keyLight.color, { r: 1.0, g: 0.82, b: 0.58, duration: 1.1 });
      gsap.to(this.rimLight, { intensity: 24, duration: 1.1 });
    } else if (nextMode === 'era-1') {
      gsap.to(this.keyLight.color, { r: 0.78, g: 0.87, b: 0.95, duration: 1.1 });
      gsap.to(this.rimLight, { intensity: 16, duration: 1.1 });
    } else if (nextMode === 'santa') {
      gsap.to(this.keyLight.color, { r: 1.0, g: 0.9, b: 0.74, duration: 1.0 });
      gsap.to(this.rimLight, { intensity: 22, duration: 1.0 });
    } else {
      gsap.to(this.keyLight.color, { r: 1.0, g: 0.9, b: 0.75, duration: 1.1 });
      gsap.to(this.rimLight, { intensity: 18, duration: 1.1 });
    }

    if (isSanta) {
      this.santa.group.visible = true;
      if (this.activeAnatomy) {
        this.focusAnatomyPart(this.activeAnatomy);
        return;
      }
    } else {
      this.diorama.group.visible = true;
      this.activeAnatomy = null;
    }

    const offsetX = this.isDesktop() ? preset.offsetXDesktop : 0;
    const offsetY = this.isDesktop() ? 0 : preset.offsetYMobile;

    gsap.to(this.camState, {
      px: preset.pos[0],
      py: preset.pos[1],
      pz: preset.pos[2],
      tx: preset.target[0],
      ty: preset.target[1],
      tz: preset.target[2],
      fov: preset.fov,
      offsetX,
      offsetY,
      dioramaY: isSanta ? -6.8 : 0,
      dioramaRotY: preset.dioramaRotY ?? this.camState.dioramaRotY,
      santaY: isSanta ? 0 : -6.8,
      santaScale: isSanta ? 1.0 : 0.85,
      duration: 1.25,
      ease: 'power3.inOut',
      overwrite: 'auto',
      onComplete: () => {
        if (this.mode === 'santa') {
          this.diorama.group.visible = false;
        } else if (this.mode !== 'atlas') {
          this.santa.group.visible = false;
        }
      },
    });
  }

  public focusAnatomyPart(partId: AnatomyPartId | null) {
    this.activeAnatomy = partId;
    if (this.mode !== 'santa') return;

    this.targetTurnOffset = 0;

    if (!partId) {
      const base = CAMERA_PRESETS.santa;
      this.baseSantaRotY = 0;
      gsap.to(this.camState, {
        px: base.pos[0],
        py: base.pos[1],
        pz: base.pos[2],
        tx: base.target[0],
        ty: base.target[1],
        tz: base.target[2],
        fov: base.fov,
        offsetX: this.isDesktop() ? base.offsetXDesktop : 0,
        offsetY: this.isDesktop() ? 0 : base.offsetYMobile,
        santaY: 0,
        santaScale: 1,
        duration: 1.0,
        ease: 'power3.out',
        overwrite: 'auto',
      });
      return;
    }

    const spec = ANATOMY_CAMERA_PRESETS[partId];
    this.baseSantaRotY = spec.rotY;
    gsap.to(this.camState, {
      px: spec.pos[0],
      py: spec.pos[1],
      pz: spec.pos[2],
      tx: spec.target[0],
      ty: spec.target[1],
      tz: spec.target[2],
      fov: 30,
      offsetX: this.isDesktop() ? CAMERA_PRESETS.santa.offsetXDesktop : 0,
      offsetY: this.isDesktop() ? 0 : CAMERA_PRESETS.santa.offsetYMobile,
      santaY: 0,
      santaScale: 1,
      duration: 1.05,
      ease: 'power3.out',
      overwrite: 'auto',
    });
  }

  public rotateTurntableBy(deltaRadians: number) {
    this.targetTurnOffset += deltaRadians;
  }

  private projectSantaAnchors() {
    if (!this.onProjectAnchors) return;
    if (this.mode !== 'santa' || !this.santa.group.visible) {
      return;
    }
    const results: ProjectedAnchor[] = [];
    const ids: AnatomyPartId[] = ['coat', 'belt', 'lantern', 'sleigh', 'pack'];
    for (const id of ids) {
      const anchorObj = this.santa.anchors[id];
      anchorObj.getWorldPosition(this.projVec);
      this.projVec.project(this.camera);
      const inFront = this.projVec.z > -1 && this.projVec.z < 1;
      const sx = (this.projVec.x * 0.5 + 0.5) * this.width;
      const sy = (-this.projVec.y * 0.5 + 0.5) * this.height;
      results.push({
        id,
        x: sx,
        y: sy,
        visible: inFront && sx > 24 && sx < this.width - 24 && sy > 60 && sy < this.height - 24,
      });
    }
    this.onProjectAnchors(results);
  }

  private animate = () => {
    if (this.disposed) return;
    this.rafId = requestAnimationFrame(this.animate);
    if (this.paused) return;

    const dt = Math.min(this.clock.getDelta(), 0.05);
    const elapsed = this.clock.elapsedTime;

    // Smooth micro-parallax damped gently
    this.smoothPointerX += (this.pointerX - this.smoothPointerX) * Math.min(1, dt * 3.5);
    this.smoothPointerY += (this.pointerY - this.smoothPointerY) * Math.min(1, dt * 3.5);

    // Apply camera transforms + responsive optical viewOffset (keeps text & 3D cleanly separated)
    const parallaxScale = this.mode === 'santa' ? 0.14 : 0.24;
    this.camera.position.set(
      this.camState.px + this.smoothPointerX * parallaxScale,
      this.camState.py - this.smoothPointerY * (parallaxScale * 0.55),
      this.camState.pz
    );
    this.camera.lookAt(this.camState.tx, this.camState.ty, this.camState.tz);
    this.camera.fov = this.camState.fov;
    this.camera.setViewOffset(
      this.width,
      this.height,
      this.camState.offsetX * this.width,
      this.camState.offsetY * this.height,
      this.width,
      this.height
    );
    this.camera.updateProjectionMatrix();

    // Update Diorama scene when visible
    this.diorama.group.position.y = this.camState.dioramaY;
    this.diorama.group.rotation.y =
      this.camState.dioramaRotY + Math.sin(elapsed * 0.22) * 0.08;
    if (this.diorama.group.visible && this.camState.dioramaY > -5.8) {
      this.diorama.update(elapsed, dt);
    }

    // Update Santa Collectible turntable when visible
    this.santa.group.position.y = this.camState.santaY;
    this.santa.group.scale.setScalar(this.camState.santaScale);
    this.userTurnOffset +=
      (this.targetTurnOffset - this.userTurnOffset) * Math.min(1, dt * 7.0);
    const idleTurn = this.activeAnatomy ? 0 : Math.sin(elapsed * 0.35) * 0.14;
    const desiredRot = this.baseSantaRotY + this.userTurnOffset + idleTurn;
    this.santa.turntable.rotation.y +=
      (desiredRot - this.santa.turntable.rotation.y) * Math.min(1, dt * 5.0);

    if (this.santa.group.visible && this.camState.santaY > -5.8) {
      this.santa.update(elapsed, dt);
      this.santa.group.updateMatrixWorld(true);
      this.projectSantaAnchors();
    }

    // Update subtle animated 35mm film grain time uniform
    this.finishPass.uniforms.uTime.value = elapsed;

    this.composer.render();
  };

  public dispose() {
    this.disposed = true;
    cancelAnimationFrame(this.rafId);
    window.removeEventListener('resize', this.handleResize);
    window.removeEventListener('pointermove', this.handlePointerMove);
    document.removeEventListener('visibilitychange', this.handleVisibility);

    gsap.killTweensOf(this.camState);
    gsap.killTweensOf(this.keyLight.color);
    gsap.killTweensOf(this.rimLight);

    this.diorama.dispose();
    this.santa.dispose();
    this.textures.dispose();
    this.envTexture.dispose();
    this.composer.dispose();
    this.renderer.dispose();

    if (this.renderer.domElement.parentNode === this.container) {
      this.container.removeChild(this.renderer.domElement);
    }
  }
}
