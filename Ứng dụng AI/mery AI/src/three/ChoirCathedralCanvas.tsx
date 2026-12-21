import { Component, Suspense, type ReactNode, useEffect, useMemo, useRef, useState } from 'react';
import { Canvas, useFrame, useThree } from '@react-three/fiber';
import { ContactShadows, OrbitControls } from '@react-three/drei';
import { EffectComposer, Bloom, Vignette } from '@react-three/postprocessing';
import type { OrbitControls as OrbitControlsImpl } from 'three-stdlib';
import * as THREE from 'three';
import { createMaterialBible, type MaterialBible } from './materialBible';
import { StudioEnvironment } from './StudioEnvironment';
import { ChoirStage3D } from './sculptures/ChoirStage3D';
import type { GpuTier } from '../utils/webglSupport';

export type ChoirCameraView = 'sanctuary' | 'bells' | 'organ' | 'altar';

interface ChoirCathedralCanvasProps {
  cameraView: ChoirCameraView;
  gpuTier: GpuTier;
  reducedMotion: boolean;
  isVisible: boolean;
}

class ChoirErrorBoundary extends Component<
  { fallback: ReactNode; children: ReactNode },
  { hasError: boolean }
> {
  state = { hasError: false };
  static getDerivedStateFromError() {
    return { hasError: true };
  }
  render() {
    if (this.state.hasError) return this.props.fallback;
    return this.props.children;
  }
}

const CAMERA_VIEWS: Record<
  ChoirCameraView,
  { pos: [number, number, number]; target: [number, number, number] }
> = {
  sanctuary: { pos: [0.0, 1.65, 7.6], target: [0, 1.35, -0.5] },
  bells: { pos: [0.45, 2.05, 4.35], target: [0, 1.85, -0.55] },
  organ: { pos: [-3.8, 1.85, 5.1], target: [0.3, 1.65, -2.2] },
  altar: { pos: [2.8, 0.85, 5.2], target: [-0.2, 1.55, -0.6] },
};

function ChoirSceneInner({
  cameraView,
  gpuTier,
  reducedMotion,
}: Omit<ChoirCathedralCanvasProps, 'isVisible'>) {
  const materials = useMemo<MaterialBible>(() => createMaterialBible(), []);
  const controlsRef = useRef<OrbitControlsImpl>(null);
  const { camera, size } = useThree();
  const isPortrait = size.width / Math.max(1, size.height) < 0.92;
  const desiredPos = useRef(new THREE.Vector3(...CAMERA_VIEWS.sanctuary.pos));
  const desiredTarget = useRef(new THREE.Vector3(...CAMERA_VIEWS.sanctuary.target));
  const isTransitioning = useRef(false);

  useEffect(() => {
    return () => {
      materials.dispose();
    };
  }, [materials]);

  useEffect(() => {
    const view = CAMERA_VIEWS[cameraView];
    const zScale = isPortrait ? 1.52 : 1.0;
    const yOffset = isPortrait ? 0.25 : 0;
    desiredPos.current.set(view.pos[0], view.pos[1] + yOffset, view.pos[2] * zScale);
    desiredTarget.current.set(...view.target);
    isTransitioning.current = true;
  }, [cameraView, isPortrait]);

  useFrame((_, delta) => {
    if (!isTransitioning.current) return;
    const dt = Math.min(delta, 0.05) * 4.5;
    camera.position.lerp(desiredPos.current, dt);
    if (controlsRef.current) {
      controlsRef.current.target.lerp(desiredTarget.current, dt);
      controlsRef.current.update();
    }
    if (camera.position.distanceTo(desiredPos.current) < 0.05) {
      isTransitioning.current = false;
    }
  });

  return (
    <>
      <StudioEnvironment backgroundColor="#080706" fogDensity={0.028} preset="brass" envIntensity={0.95} />

      <Suspense fallback={null}>
        <ChoirStage3D materials={materials} reducedMotion={reducedMotion} />
      </Suspense>

      <ContactShadows
        frames={1}
        position={[0, -1.14, 0.1]}
        opacity={0.55}
        scale={14}
        blur={2.4}
        far={4.5}
        resolution={256}
        color="#020202"
      />

      <OrbitControls
        ref={controlsRef}
        enablePan={false}
        enableZoom={false}
        enableDamping
        dampingFactor={0.07}
        minPolarAngle={Math.PI * 0.2}
        maxPolarAngle={Math.PI * 0.54}
        target={CAMERA_VIEWS.sanctuary.target}
        onStart={() => {
          isTransitioning.current = false;
        }}
      />

      {gpuTier === 'high' && !reducedMotion && (
        <EffectComposer multisampling={0}>
          <Bloom
            intensity={0.52}
            luminanceThreshold={0.78}
            luminanceSmoothing={0.35}
            mipmapBlur
            levels={4}
          />
          <Vignette eskil={false} offset={0.25} darkness={0.62} />
        </EffectComposer>
      )}
    </>
  );
}

export function ChoirCathedralCanvas(props: ChoirCathedralCanvasProps) {
  const [lost, setLost] = useState(false);

  if (props.gpuTier === 'none' || lost) {
    return (
      <div className="choir-fallback-4k">
        <img
          src="/media/cathedral-organ-4k.jpg"
          alt="Đại phong cầm Thánh đường Albi"
          className="choir-fallback-4k__img"
        />
      </div>
    );
  }

  return (
    <ChoirErrorBoundary
      fallback={
        <div className="choir-fallback-4k">
          <img
            src="/media/cathedral-organ-4k.jpg"
            alt="Đại phong cầm Thánh đường Albi"
            className="choir-fallback-4k__img"
          />
        </div>
      }
    >
      <Canvas
        frameloop={props.isVisible ? 'always' : 'demand'}
        shadows={props.gpuTier === 'high'}
        dpr={[1, props.gpuTier === 'high' ? 1.35 : 1]}
        camera={{ position: CAMERA_VIEWS.sanctuary.pos, fov: 40, near: 0.1, far: 50 }}
        gl={{
          antialias: true,
          powerPreference: 'high-performance',
          toneMapping: THREE.ACESFilmicToneMapping,
          toneMappingExposure: 1.12,
        }}
        onCreated={({ gl }) => {
          const dom = gl.domElement;
          dom.addEventListener(
            'webglcontextlost',
            (e) => {
              e.preventDefault();
              setLost(true);
            },
            false
          );
          dom.addEventListener('webglcontextrestored', () => setLost(false), false);
        }}
      >
        <ChoirSceneInner
          cameraView={props.cameraView}
          gpuTier={props.gpuTier}
          reducedMotion={props.reducedMotion}
        />
      </Canvas>
    </ChoirErrorBoundary>
  );
}
