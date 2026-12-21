import { Environment, Lightformer } from '@react-three/drei';

export type LightingPreset = 'candle' | 'moonlight' | 'brass';

interface StudioEnvironmentProps {
  backgroundColor?: string;
  fogDensity?: number;
  preset?: LightingPreset;
  envIntensity?: number;
}

/**
 * Photorealistic PBR Image-Based Lighting (IBL) rig using procedural Lightformers:
 * Gives brass organ pipes, golden bells, velvet robes, wood carvings, and blown-glass ornaments
 * authentic studio/cathedral reflections with zero external HDR network dependencies.
 */
export function StudioEnvironment({
  backgroundColor = '#0c1b33',
  fogDensity = 0.028,
  preset = 'candle',
  envIntensity = 0.85,
}: StudioEnvironmentProps) {
  const keyColor =
    preset === 'moonlight' ? '#cce4ff' : preset === 'brass' ? '#ffd06e' : '#ffe0a3';
  const keyIntensity = preset === 'brass' ? 3.2 : preset === 'moonlight' ? 2.45 : 2.85;
  const rimColor =
    preset === 'moonlight' ? '#ffe09c' : preset === 'brass' ? '#ffd98e' : '#8ec4ff';
  const rimIntensity = preset === 'moonlight' ? 2.4 : 1.95;

  return (
    <>
      <color attach="background" args={[backgroundColor]} />
      {fogDensity > 0 && <fogExp2 attach="fog" args={[backgroundColor, fogDensity]} />}

      {/* Procedural Studio/Cathedral HDRI Reflection Environment */}
      <Environment resolution={128} frames={1} environmentIntensity={envIntensity}>
        {/* Warm Cathedral Golden Vault Overhead */}
        <Lightformer
          form="ring"
          intensity={2.4}
          color="#ffd788"
          scale={[10, 10, 1]}
          position={[0, 8, 0]}
          rotation={[Math.PI / 2, 0, 0]}
        />
        {/* Warm Hearth / Candlelight Key Softbox (Right) */}
        <Lightformer
          form="rect"
          intensity={3.0}
          color="#ffcb7a"
          scale={[6, 5, 1]}
          position={[7, 3.5, 5]}
          target={[0, 0, 0]}
        />
        {/* Crisp Winter Sapphire Sky Rim Strip (Left Rear) */}
        <Lightformer
          form="rect"
          intensity={2.4}
          color="#7cb4ff"
          scale={[7, 6, 1]}
          position={[-7, 4.5, -5]}
          target={[0, 0, 0]}
        />
        {/* Subtle Festive Ruby Stained-Glass Accent Reflection */}
        <Lightformer
          form="circle"
          intensity={1.4}
          color="#ff6b72"
          scale={3.5}
          position={[0, 3.2, -7]}
          target={[0, 0, 0]}
        />
        {/* Soft Snowy Ground Bounce */}
        <Lightformer
          form="rect"
          intensity={0.9}
          color="#b8d0eb"
          scale={[14, 14, 1]}
          position={[0, -5, 0]}
          rotation={[-Math.PI / 2, 0, 0]}
        />
      </Environment>

      {/* Primary Key Directional Light with Soft Shadows */}
      <directionalLight
        position={[5.2, 7.2, 6.2]}
        color={keyColor}
        intensity={keyIntensity}
        castShadow
        shadow-mapSize-width={1024}
        shadow-mapSize-height={1024}
        shadow-camera-near={1}
        shadow-camera-far={28}
        shadow-camera-left={-8}
        shadow-camera-right={8}
        shadow-camera-top={8}
        shadow-camera-bottom={-8}
        shadow-bias={-0.0004}
      />

      {/* Crisp Winter Rim Light */}
      <directionalLight
        position={[-5.8, 5.4, -4.8]}
        color={rimColor}
        intensity={rimIntensity}
      />

      {/* Warm Atmospheric Hemisphere Bounce */}
      <hemisphereLight args={['#8bb8f0', '#3d2c20', 0.85]} />
    </>
  );
}
