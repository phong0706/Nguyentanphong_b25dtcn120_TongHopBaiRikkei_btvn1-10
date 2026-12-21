import { useEffect, useState } from 'react';

export type GpuTier = 'none' | 'low' | 'high';

export function detectWebGLCapability(): { supported: boolean; tier: GpuTier; renderer?: string } {
  if (typeof window === 'undefined') {
    return { supported: false, tier: 'none' };
  }
  try {
    const canvas = document.createElement('canvas');
    const gl =
      (canvas.getContext('webgl2', { failIfMajorPerformanceCaveat: false }) as WebGL2RenderingContext | null) ||
      (canvas.getContext('webgl', { failIfMajorPerformanceCaveat: false }) as WebGLRenderingContext | null);

    if (!gl) {
      return { supported: false, tier: 'none' };
    }

    let renderer = 'WebGL';
    const ext = gl.getExtension('WEBGL_debug_renderer_info');
    if (ext) {
      const r = gl.getParameter(ext.UNMASKED_RENDERER_WEBGL);
      if (typeof r === 'string') renderer = r;
    }

    const isSoftware = /swiftshader|llvmpipe|software|microsoft basic render/i.test(renderer);
    const isSmallMobile = window.innerWidth < 768 && (navigator.hardwareConcurrency || 4) <= 4;

    // Release temporary detection context cleanly
    const loseExt = gl.getExtension('WEBGL_lose_context');
    if (loseExt) loseExt.loseContext();

    return {
      supported: true,
      tier: isSoftware || isSmallMobile ? 'low' : 'high',
      renderer,
    };
  } catch {
    return { supported: false, tier: 'none' };
  }
}

export function usePrefersReducedMotion(): boolean {
  const [reduced, setReduced] = useState<boolean>(() => {
    if (typeof window === 'undefined' || !window.matchMedia) return false;
    return window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  });

  useEffect(() => {
    if (!window.matchMedia) return;
    const mq = window.matchMedia('(prefers-reduced-motion: reduce)');
    const onChange = (e: MediaQueryListEvent) => setReduced(e.matches);
    mq.addEventListener('change', onChange);
    return () => mq.removeEventListener('change', onChange);
  }, []);

  return reduced;
}
