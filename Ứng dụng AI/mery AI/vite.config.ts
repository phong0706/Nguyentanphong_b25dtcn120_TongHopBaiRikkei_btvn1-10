import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  plugins: [react()],
  build: {
    target: 'es2022',
    sourcemap: false,
    rollupOptions: {
      output: {
        manualChunks(id) {
          if (id.includes('node_modules/three/')) return 'vendor-three';
          if (id.includes('node_modules/postprocessing') || id.includes('@react-three/postprocessing')) {
            return 'vendor-postfx';
          }
          if (id.includes('@react-three/fiber') || id.includes('@react-three/drei')) {
            return 'vendor-r3f';
          }
          if (id.includes('node_modules/react/') || id.includes('node_modules/react-dom/')) {
            return 'vendor-react';
          }
          return undefined;
        },
      },
    },
    chunkSizeWarningLimit: 720,
  },
});
