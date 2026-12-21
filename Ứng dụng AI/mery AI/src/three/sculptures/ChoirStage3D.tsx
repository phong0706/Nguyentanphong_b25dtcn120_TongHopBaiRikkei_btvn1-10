import { useEffect, useMemo, useRef } from 'react';
import { useFrame, useLoader } from '@react-three/fiber';
import { Sparkles } from '@react-three/drei';
import * as THREE from 'three';
import type { MaterialBible } from '../materialBible';
import { carolEngine } from '../../audio/carolEngine';

interface ChoirStage3DProps {
  materials: MaterialBible;
  reducedMotion?: boolean;
}

/**
 * Architectural 3D Cathedral Carillon Bell & 36-Pipe Golden Organ Sanctuary
 * ZERO fake plastic cartoon dolls — 100% authentic carved walnut, cast bronze, brushed gold,
 * dark cathedral stone, flickering beeswax candelabras, and 4K Albi Gothic Pipe Organ backdrop!
 *
 * STRICT MUSIC-GATED MOTION:
 * - When paused: All 5 cast-bronze bells hang poised & still, organ pipes glow softly at rest, acoustic rings sleep.
 * - When Carol of the Bells / Shchedryk plays: Real-time 36-bin FFT spectrum illuminates & resonates
 *   every golden organ pipe while the 5 weighted cast-bronze cathedral bells swing and emit golden harmonic rings!
 */
export function ChoirStage3D({ materials, reducedMotion = false }: ChoirStage3DProps) {
  const organBackdropTex = useLoader(THREE.TextureLoader, '/media/cathedral-organ-4k.jpg');

  useEffect(() => {
    organBackdropTex.colorSpace = THREE.SRGBColorSpace;
    organBackdropTex.wrapS = THREE.MirroredRepeatWrapping;
    organBackdropTex.repeat.set(1.55, 1);
    organBackdropTex.anisotropy = 4;
    organBackdropTex.needsUpdate = true;
  }, [organBackdropTex]);

  const bellSwingRefs = useRef<(THREE.Group | null)[]>([]);
  const clapperRefs = useRef<(THREE.Group | null)[]>([]);
  const ringRefs = useRef<(THREE.Mesh | null)[]>([]);
  const pipeTipRefs = useRef<(THREE.Mesh | null)[]>([]);
  const pipeShaftRefs = useRef<(THREE.Mesh | null)[]>([]);
  const flameRefs = useRef<(THREE.Mesh | null)[]>([]);
  const sanctuaryLightRef = useRef<THREE.PointLight>(null);

  // Authentic Sculpted Cast-Bronze Cathedral Bell Profile via LatheGeometry
  const bellGeo = useMemo(() => {
    const profile: THREE.Vector2[] = [
      new THREE.Vector2(0.01, 0.52),
      new THREE.Vector2(0.16, 0.5),
      new THREE.Vector2(0.22, 0.4),
      new THREE.Vector2(0.25, 0.2),
      new THREE.Vector2(0.31, -0.06),
      new THREE.Vector2(0.45, -0.34),
      new THREE.Vector2(0.55, -0.48), // Sound bow flare
      new THREE.Vector2(0.57, -0.53),
      new THREE.Vector2(0.49, -0.53),
      new THREE.Vector2(0.41, -0.36),
      new THREE.Vector2(0.26, -0.02),
      new THREE.Vector2(0.19, 0.36),
      new THREE.Vector2(0.11, 0.44),
      new THREE.Vector2(0.01, 0.45),
    ];
    return new THREE.LatheGeometry(profile, 44);
  }, []);

  useEffect(() => {
    return () => {
      bellGeo.dispose();
    };
  }, [bellGeo]);

  // 5 Graduated Cathedral Carillon Bells mapped to Bass, Tenor, Alto, Soprano & Overtones
  const bells = useMemo(
    () => [
      { id: 'bass', x: -2.45, y: 2.38, z: -0.35, scale: 1.04, bandIdx: 0, phase: 0.0 },
      { id: 'tenor', x: -1.25, y: 2.66, z: -0.55, scale: 0.92, bandIdx: 1, phase: 1.1 },
      { id: 'alto', x: 0.0, y: 2.86, z: -0.68, scale: 1.12, bandIdx: 2, phase: 2.1 },
      { id: 'soprano', x: 1.25, y: 2.66, z: -0.55, scale: 0.88, bandIdx: 3, phase: 3.2 },
      { id: 'carillon', x: 2.45, y: 2.38, z: -0.35, scale: 0.78, bandIdx: 4, phase: 4.3 },
    ],
    []
  );

  // 36 Sweeping Golden Cathedral Organ Pipes arranged in a dramatic curved semicircle
  const organPipes = useMemo(() => {
    const arr: Array<{ x: number; z: number; h: number; r: number; rotY: number }> = [];
    const total = 36;
    for (let i = 0; i < total; i++) {
      const u = (i / (total - 1)) * 2 - 1; // -1..1
      const angle = u * 0.98;
      const radius = 4.6;
      const x = Math.sin(angle) * radius;
      const z = -Math.cos(angle) * radius + 1.5;
      // Classic Baroque cathedral symmetrical V-and-crown tower pipe heights
      const centerPeak = Math.exp(-Math.pow(u * 2.6, 2)) * 1.9;
      const outerPeaks = Math.exp(-Math.pow((Math.abs(u) - 0.85) * 4.2, 2)) * 1.5;
      const h = 1.9 + centerPeak + outerPeaks;
      const r = 0.044 + (h - 1.8) * 0.015;
      arr.push({ x, z, h, r, rotY: -angle });
    }
    return arr;
  }, []);

  // Candelabra taper layout (left & right sanctuary foreground)
  const candelabraCoords = useMemo(
    () => [
      { cx: -3.45, cz: 0.75 },
      { cx: 3.45, cz: 0.75 },
    ],
    []
  );

  useFrame((state, delta) => {
    const dt = Math.min(delta, 0.05);
    const t = state.clock.elapsedTime;
    const tel = carolEngine.updateLiveTelemetry();
    const active = tel.isPlaying && !tel.isMuted && !reducedMotion;

    // 1. Animate 5 Sculpted Cast-Bronze Cathedral Bells STRICTLY when music plays!
    bells.forEach((b, idx) => {
      const bandEnergy = active ? tel.bandEnergies[b.bandIdx] : 0;
      const swingGroup = bellSwingRefs.current[idx];
      const clapperGroup = clapperRefs.current[idx];
      const ringMesh = ringRefs.current[idx];

      if (swingGroup) {
        const targetAngle = active
          ? Math.sin(t * (2.6 + idx * 0.28) + b.phase) * (0.09 + bandEnergy * 0.42)
          : 0;
        swingGroup.rotation.z = THREE.MathUtils.lerp(swingGroup.rotation.z, targetAngle, dt * 7);
      }

      if (clapperGroup) {
        const targetClapper = active
          ? Math.sin(t * (2.6 + idx * 0.28) + b.phase - 0.55) * (0.14 + bandEnergy * 0.62)
          : 0;
        clapperGroup.rotation.z = THREE.MathUtils.lerp(clapperGroup.rotation.z, targetClapper, dt * 9);
      }

      if (ringMesh) {
        const mat = ringMesh.material as THREE.MeshBasicMaterial;
        if (!active || bandEnergy < 0.06) {
          ringMesh.scale.setScalar(THREE.MathUtils.lerp(ringMesh.scale.x, 0.55, dt * 6));
          mat.opacity = THREE.MathUtils.lerp(mat.opacity, 0, dt * 8);
        } else {
          const wave = (t * 1.4 + b.phase) % 1;
          ringMesh.scale.setScalar(0.65 + wave * (1.8 + bandEnergy * 1.4));
          mat.opacity = Math.sin(wave * Math.PI) * bandEnergy * 0.65;
        }
      }
    });

    // 2. Animate 36 Golden Cathedral Organ Pipes smoothly to real-time choral FFT!
    for (let i = 0; i < organPipes.length; i++) {
      const bin = active ? tel.fftBins[i] : 0;
      const tip = pipeTipRefs.current[i];
      const shaft = pipeShaftRefs.current[i];
      if (tip) {
        const targetScale = active ? 0.8 + bin * 1.8 : 0.4;
        tip.scale.y = THREE.MathUtils.lerp(tip.scale.y, targetScale, dt * 14);
        const mat = tip.material as THREE.MeshBasicMaterial;
        mat.opacity = THREE.MathUtils.lerp(mat.opacity, active ? 0.25 + bin * 0.75 : 0.08, dt * 10);
      }
      if (shaft) {
        const targetLift = active ? 1 + bin * 0.1 : 1;
        shaft.scale.y = THREE.MathUtils.lerp(shaft.scale.y, targetLift, dt * 10);
      }
    }

    // 3. Subtle Candle Flame Flicker & Dynamic Cathedral Warmth
    if (!reducedMotion) {
      flameRefs.current.forEach((f, idx) => {
        if (!f) return;
        f.scale.set(1, 0.92 + Math.sin(t * 7.2 + idx * 1.3) * 0.12, 1);
      });
    }
    if (sanctuaryLightRef.current) {
      const targetInt = active ? 2.4 + tel.masterEnergy * 3.4 : 1.4;
      sanctuaryLightRef.current.intensity = THREE.MathUtils.lerp(sanctuaryLightRef.current.intensity, targetInt, dt * 6);
    }
  });

  return (
    <group position={[0, -0.55, 0]}>
      {/* Seamless Full-Wrap 4K Albi Cathedral Gothic Pipe Organ & Carved Vault Backdrop */}
      <mesh position={[0, 3.05, -0.6]}>
        <cylinderGeometry args={[8.5, 8.5, 10.6, 56, 1, true, Math.PI * 0.24, Math.PI * 1.52]} />
        <meshStandardMaterial
          map={organBackdropTex}
          color="#c79e63"
          roughness={0.88}
          metalness={0.08}
          emissive="#291a0a"
          emissiveIntensity={0.42}
          side={THREE.BackSide}
        />
      </mesh>

      {/* Dark Honed Cathedral Limestone Floor & Stepped Sanctuary Dais */}
      <mesh position={[0, -0.88, 0.2]} receiveShadow>
        <cylinderGeometry args={[7.5, 7.8, 0.22, 48]} />
        <meshStandardMaterial color="#12100e" roughness={0.55} metalness={0.18} />
      </mesh>
      <mesh position={[0, -0.7, 0.1]} receiveShadow>
        <cylinderGeometry args={[4.8, 5.1, 0.18, 48]} />
        <meshStandardMaterial color="#191512" roughness={0.62} metalness={0.12} />
      </mesh>
      {/* Delicate Burnished Brass Floor Inlay Ring */}
      <mesh position={[0, -0.6, 0.1]} rotation={[-Math.PI / 2, 0, 0]} material={materials.antiqueBrass}>
        <ringGeometry args={[4.66, 4.74, 64]} />
      </mesh>

      {/* Carved Walnut Belfry Arch Timber Beams & Forged Iron Ties */}
      <group position={[0, 0, -0.52]}>
        {/* Left & Right Heavy Carved Timber Belfry Piers */}
        {[-3.35, 3.35].map((px, i) => (
          <group key={i} position={[px, 1.05, 0]}>
            <mesh material={materials.carvedWalnut} castShadow receiveShadow>
              <boxGeometry args={[0.26, 3.55, 0.32]} />
            </mesh>
            <mesh position={[0, -1.68, 0]} material={materials.agedLimestone}>
              <boxGeometry args={[0.52, 0.34, 0.52]} />
            </mesh>
            <mesh position={[0, 1.72, 0]} material={materials.forgedIron}>
              <boxGeometry args={[0.32, 0.18, 0.38]} />
            </mesh>
          </group>
        ))}
        {/* Main Horizontal Belfry Headstock Beam */}
        <mesh position={[0, 2.94, 0]} material={materials.carvedWalnut} castShadow>
          <boxGeometry args={[7.15, 0.24, 0.38]} />
        </mesh>
        <mesh position={[0, 3.09, 0]} material={materials.antiqueBrass}>
          <boxGeometry args={[7.25, 0.05, 0.42]} />
        </mesh>
        {/* Sculpted Gothic Arch Brace */}
        <mesh position={[0, 2.55, -0.04]} material={materials.antiqueBrass}>
          <torusGeometry args={[3.35, 0.045, 12, 48, Math.PI]} />
        </mesh>
      </group>

      {/* 5 Monumental Lathe-Turned Cast-Bronze Cathedral Carillon Bells */}
      {bells.map((b, idx) => (
        <group key={b.id} position={[b.x, b.y, b.z]} scale={b.scale}>
          {/* Suspension Yoke Bracket */}
          <mesh position={[0, 0.12, 0]} material={materials.forgedIron}>
            <boxGeometry args={[0.16, 0.34, 0.24]} />
          </mesh>
          <group
            ref={(el) => {
              bellSwingRefs.current[idx] = el;
            }}
          >
            {/* Carved Walnut Headstock Counterweight Yoke */}
            <mesh position={[0, 0.04, 0]} material={materials.carvedWalnut} castShadow>
              <boxGeometry args={[0.92, 0.18, 0.26]} />
            </mesh>
            <mesh position={[-0.22, 0.04, 0]} material={materials.forgedIron}>
              <boxGeometry args={[0.05, 0.22, 0.29]} />
            </mesh>
            <mesh position={[0.22, 0.04, 0]} material={materials.forgedIron}>
              <boxGeometry args={[0.05, 0.22, 0.29]} />
            </mesh>

            {/* Cast Patinated Bronze Bell Body */}
            <mesh
              position={[0, -0.52, 0]}
              geometry={bellGeo}
              material={idx === 2 ? materials.goldGleam : materials.patinatedBronze}
              castShadow
              receiveShadow
            />
            {/* Engraved Brass Waist & Sound-Bow Inscription Rings */}
            <mesh position={[0, -0.22, 0]} rotation={[Math.PI / 2, 0, 0]} material={materials.goldGleam}>
              <torusGeometry args={[0.25, 0.012, 10, 36]} />
            </mesh>
            <mesh position={[0, -0.88, 0]} rotation={[Math.PI / 2, 0, 0]} material={materials.goldGleam}>
              <torusGeometry args={[0.48, 0.016, 10, 36]} />
            </mesh>

            {/* Articulated Swinging Iron & Brass Clapper */}
            <group
              ref={(el) => {
                clapperRefs.current[idx] = el;
              }}
              position={[0, -0.2, 0]}
            >
              <mesh position={[0, -0.44, 0]} material={materials.forgedIron}>
                <cylinderGeometry args={[0.02, 0.026, 0.84, 10]} />
              </mesh>
              <mesh position={[0, -0.86, 0]} material={materials.goldGleam}>
                <sphereGeometry args={[0.088, 16, 14]} />
              </mesh>
            </group>

            {/* Expanding Golden Acoustic Ripple Ring (ONLY visible while music rings!) */}
            <mesh
              ref={(el) => {
                ringRefs.current[idx] = el;
              }}
              position={[0, -0.96, 0]}
              rotation={[Math.PI / 2, 0, 0]}
            >
              <ringGeometry args={[0.48, 0.53, 36]} />
              <meshBasicMaterial
                color="#f5d48a"
                transparent
                opacity={0}
                side={THREE.DoubleSide}
                toneMapped={false}
              />
            </mesh>
          </group>
        </group>
      ))}

      {/* 36 Reflective Brushed-Gold Cathedral Organ Pipes Resonating to Live Choral FFT */}
      <group position={[0, -0.62, 0]}>
        {organPipes.map((p, idx) => (
          <group key={idx} position={[p.x, 0, p.z]} rotation={[0, p.rotY, 0]}>
            {/* Stone Pedestal Foot */}
            <mesh position={[0, 0.25, 0]} material={materials.carvedWalnut}>
              <cylinderGeometry args={[p.r * 1.25, p.r * 1.4, 0.5, 10]} />
            </mesh>
            {/* Conical Metallic Organ Foot */}
            <mesh position={[0, 0.68, 0]} material={materials.antiqueBrass}>
              <cylinderGeometry args={[p.r, p.r * 0.35, 0.36, 12]} />
            </mesh>
            {/* Resonating Gold Pipe Shaft */}
            <mesh
              ref={(el) => {
                pipeShaftRefs.current[idx] = el;
              }}
              position={[0, 0.86 + p.h * 0.5, 0]}
              material={idx % 2 === 0 ? materials.antiqueBrass : materials.goldGleam}
            >
              <cylinderGeometry args={[p.r, p.r, p.h, 12]} />
            </mesh>
            {/* Luminous Golden Acoustic Corona at Pipe Crown driven by FFT */}
            <mesh
              ref={(el) => {
                pipeTipRefs.current[idx] = el;
              }}
              position={[0, 0.88 + p.h, 0]}
            >
              <cylinderGeometry args={[p.r * 0.85, p.r * 0.85, 0.22, 10]} />
              <meshBasicMaterial color="#ffe49e" transparent opacity={0.08} toneMapped={false} />
            </mesh>
          </group>
        ))}
      </group>

      {/* Twin Ornate 5-Branch Antique Brass Cathedral Candelabras */}
      {candelabraCoords.map(({ cx, cz }, cIdx) => {
        const branches = [
          { x: 0, y: 1.42, z: 0, h: 0.34 },
          { x: -0.24, y: 1.26, z: 0.06, h: 0.26 },
          { x: 0.24, y: 1.26, z: 0.06, h: 0.26 },
          { x: -0.14, y: 1.32, z: -0.16, h: 0.28 },
          { x: 0.14, y: 1.32, z: -0.16, h: 0.28 },
        ];
        return (
          <group key={cIdx} position={[cx, -0.62, cz]}>
            <mesh position={[0, 0.08, 0]} material={materials.antiqueBrass}>
              <cylinderGeometry args={[0.2, 0.32, 0.16, 18]} />
            </mesh>
            <mesh position={[0, 0.68, 0]} material={materials.antiqueBrass}>
              <cylinderGeometry args={[0.032, 0.056, 1.16, 12]} />
            </mesh>
            <mesh position={[0, 1.22, 0]} material={materials.goldGleam}>
              <torusGeometry args={[0.22, 0.018, 10, 22]} />
            </mesh>
            {branches.map((br, bIdx) => (
              <group key={bIdx} position={[br.x, br.y, br.z]}>
                <mesh position={[0, br.h * 0.5, 0]} material={materials.beeswax}>
                  <cylinderGeometry args={[0.024, 0.028, br.h, 10]} />
                </mesh>
                <mesh
                  ref={(el) => {
                    flameRefs.current[cIdx * 5 + bIdx] = el;
                  }}
                  position={[0, br.h + 0.05, 0]}
                  material={materials.candleFlame}
                >
                  <coneGeometry args={[0.02, 0.085, 8]} />
                </mesh>
              </group>
            ))}
            <pointLight position={[0, 1.75, 0.2]} color="#ffc970" intensity={1.7} distance={6.5} decay={1.8} />
          </group>
        );
      })}

      {/* Warm Atmospheric Golden Dust Motes floating through Cathedral Light */}
      {!reducedMotion && (
        <Sparkles
          count={55}
          scale={[9, 5, 6]}
          position={[0, 1.6, 0]}
          size={1.9}
          speed={0.28}
          opacity={0.58}
          color="#f5d38c"
        />
      )}

      {/* Dynamic Central Sanctuary Warmth Light driven by live Choral Crescendos */}
      <pointLight
        ref={sanctuaryLightRef}
        position={[0, 1.85, 1.4]}
        color="#ffd282"
        intensity={1.4}
        distance={11}
        decay={1.7}
      />
    </group>
  );
}
