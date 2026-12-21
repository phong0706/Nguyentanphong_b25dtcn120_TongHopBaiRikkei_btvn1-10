import * as THREE from 'three';

/**
 * Custom GLSL warm cottage & chapel mullioned window shader.
 * Outputs subtle HDR luminance (> 1.15) at the warm hearth center so ONLY
 * window light cores and candle flames catch the high-threshold bloom.
 */
export function createWindowGlowMaterial(seedOffset = 0): THREE.ShaderMaterial {
  return new THREE.ShaderMaterial({
    uniforms: {
      uTime: { value: 0 },
      uSeed: { value: seedOffset },
      uIntensity: { value: 1.38 },
      uCoreColor: { value: new THREE.Color('#FFD790') },
      uEdgeColor: { value: new THREE.Color('#B85D1F') },
      uMullionColor: { value: new THREE.Color('#1F1610') },
    },
    vertexShader: /* glsl */ `
      varying vec2 vUv;
      void main() {
        vUv = uv;
        gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
      }
    `,
    fragmentShader: /* glsl */ `
      uniform float uTime;
      uniform float uSeed;
      uniform float uIntensity;
      uniform vec3 uCoreColor;
      uniform vec3 uEdgeColor;
      uniform vec3 uMullionColor;
      varying vec2 vUv;

      void main() {
        // Organic gentle hearthfire flicker
        float flicker = 0.94
          + 0.045 * sin(uTime * 3.1 + uSeed * 6.2831)
          + 0.025 * sin(uTime * 7.4 + uSeed * 11.7)
          + 0.015 * cos(uTime * 12.1 + uSeed * 4.3);

        // Warm vertical & radial glow (brighter near hearth bottom-center)
        vec2 centered = (vUv - vec2(0.5, 0.42)) * vec2(1.4, 1.25);
        float dist = length(centered);
        float grad = clamp(1.0 - dist * 0.85, 0.0, 1.0);
        vec3 warmCol = mix(uEdgeColor, uCoreColor, pow(grad, 1.15));

        // Fine timber window muntins (2x2 mullions)
        float mX = smoothstep(0.03, 0.055, abs(vUv.x - 0.5));
        float mY = smoothstep(0.03, 0.055, abs(vUv.y - 0.5));
        float frame = smoothstep(0.04, 0.075, vUv.x)
                    * smoothstep(0.04, 0.075, 1.0 - vUv.x)
                    * smoothstep(0.04, 0.075, vUv.y)
                    * smoothstep(0.04, 0.075, 1.0 - vUv.y);
        float glassMask = mX * mY * frame;

        vec3 hdrLight = warmCol * uIntensity * flicker * (0.78 + 0.42 * grad);
        vec3 finalCol = mix(uMullionColor, hdrLight, glassMask);
        gl_FragColor = vec4(finalCol, 1.0);
      }
    `,
    toneMapped: false,
  });
}

/**
 * Custom GLSL flickering beeswax candle & storm lantern flame shader.
 * Produces crisp HDR peak luminance (> 1.6) strictly for selective bloom.
 */
export function createFlameMaterial(seed = 0, hdrGain = 1.65): THREE.ShaderMaterial {
  return new THREE.ShaderMaterial({
    uniforms: {
      uTime: { value: 0 },
      uSeed: { value: seed },
      uGain: { value: hdrGain },
    },
    vertexShader: /* glsl */ `
      uniform float uTime;
      uniform float uSeed;
      varying vec2 vUv;
      void main() {
        vUv = uv;
        vec3 pos = position;
        float tip = smoothstep(0.0, 1.0, uv.y);
        float swayX = sin(uTime * 6.5 + uSeed * 12.0 + pos.y * 8.0) * 0.045 * tip;
        float swayZ = cos(uTime * 5.2 + uSeed * 8.0) * 0.032 * tip;
        float breathe = 1.0 + 0.08 * sin(uTime * 9.0 + uSeed * 5.0);
        pos.x += swayX;
        pos.z += swayZ;
        pos.y *= breathe;
        gl_Position = projectionMatrix * modelViewMatrix * vec4(pos, 1.0);
      }
    `,
    fragmentShader: /* glsl */ `
      uniform float uTime;
      uniform float uSeed;
      uniform float uGain;
      varying vec2 vUv;

      void main() {
        float pulse = 0.92 + 0.08 * sin(uTime * 11.3 + uSeed * 7.0);
        vec3 baseCol = vec3(0.95, 0.42, 0.10);
        vec3 midCol  = vec3(1.0, 0.78, 0.34);
        vec3 coreCol = vec3(1.0, 0.96, 0.86);

        float radial = 1.0 - abs(vUv.x - 0.5) * 2.0;
        float coreMask = smoothstep(0.25, 0.85, radial) * smoothstep(0.05, 0.48, vUv.y) * smoothstep(0.95, 0.42, vUv.y);
        vec3 col = mix(baseCol, midCol, smoothstep(0.08, 0.72, vUv.y));
        col = mix(col, coreCol, coreMask);

        float alpha = smoothstep(0.0, 0.16, vUv.y) * smoothstep(1.0, 0.78, vUv.y);
        gl_FragColor = vec4(col * uGain * pulse, alpha);
      }
    `,
    transparent: true,
    depthWrite: false,
    side: THREE.DoubleSide,
    toneMapped: false,
  });
}

/**
 * Low curling volumetric winter mist around the diorama plinth.
 */
export function createWinterMistMaterial(): THREE.ShaderMaterial {
  return new THREE.ShaderMaterial({
    uniforms: {
      uTime: { value: 0 },
      uOpacity: { value: 0.22 },
      uColor: { value: new THREE.Color('#B5C3BA') },
    },
    vertexShader: /* glsl */ `
      varying vec2 vUv;
      void main() {
        vUv = uv;
        gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
      }
    `,
    fragmentShader: /* glsl */ `
      uniform float uTime;
      uniform float uOpacity;
      uniform vec3 uColor;
      varying vec2 vUv;

      float hash(vec2 p) {
        return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453123);
      }

      float noise(vec2 p) {
        vec2 i = floor(p);
        vec2 f = fract(p);
        vec2 u = f * f * (3.0 - 2.0 * f);
        return mix(
          mix(hash(i + vec2(0.0, 0.0)), hash(i + vec2(1.0, 0.0)), u.x),
          mix(hash(i + vec2(0.0, 1.0)), hash(i + vec2(1.0, 1.0)), u.x),
          u.y
        );
      }

      float fbm(vec2 p) {
        float v = 0.0;
        float a = 0.5;
        for (int i = 0; i < 4; i++) {
          v += a * noise(p);
          p *= 2.02;
          a *= 0.5;
        }
        return v;
      }

      void main() {
        vec2 centered = vUv * 2.0 - 1.0;
        float r = length(centered);
        // Annular soft mist ring curling just around the snow mound perimeter
        float ring = smoothstep(0.28, 0.62, r) * smoothstep(1.0, 0.66, r);
        float angle = atan(centered.y, centered.x);
        vec2 flowUv = vec2(angle * 1.6 + uTime * 0.12, r * 3.2 - uTime * 0.06);
        float wisp = fbm(flowUv * 1.45);
        float alpha = ring * smoothstep(0.28, 0.82, wisp) * uOpacity;
        gl_FragColor = vec4(uColor, alpha);
      }
    `,
    transparent: true,
    depthWrite: false,
  });
}

/**
 * Tactile museum post-processing pass: subtle deep-pine vignette + ultra-fine 35mm film grain.
 */
export const EditorialFinishShader = {
  uniforms: {
    tDiffuse: { value: null },
    uTime: { value: 0 },
    uGrainIntensity: { value: 0.022 },
    uVignetteStrength: { value: 0.34 },
  },
  vertexShader: /* glsl */ `
    varying vec2 vUv;
    void main() {
      vUv = uv;
      gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
    }
  `,
  fragmentShader: /* glsl */ `
    uniform sampler2D tDiffuse;
    uniform float uTime;
    uniform float uGrainIntensity;
    uniform float uVignetteStrength;
    varying vec2 vUv;

    float filmGrain(vec2 uv, float t) {
      vec2 seed = uv * vec2(1432.7, 918.3) + fract(t * 0.73) * 197.0;
      return fract(sin(dot(seed, vec2(12.9898, 78.233))) * 43758.5453) - 0.5;
    }

    void main() {
      vec4 base = texture2D(tDiffuse, vUv);
      vec2 distVec = (vUv - 0.5) * vec2(1.15, 1.0);
      float dist = length(distVec);
      float vignette = smoothstep(0.42, 1.05, dist) * uVignetteStrength;

      vec3 pineShadow = vec3(0.035, 0.055, 0.044);
      vec3 col = mix(base.rgb, pineShadow, vignette);

      float grain = filmGrain(vUv, uTime) * uGrainIntensity;
      col += grain;

      gl_FragColor = vec4(max(col, 0.0), base.a);
    }
  `,
};
