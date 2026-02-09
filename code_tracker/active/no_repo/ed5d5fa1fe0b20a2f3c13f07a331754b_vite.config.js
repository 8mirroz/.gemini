åimport { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
    plugins: [react()],
    server: {
        proxy: {
            '/api': 'http://localhost:5001'
        }
    }
});
å*cascade082Gfile:///Volumes/Macintosh%20HD%20-%20Data/IDE/RIVO%20web/vite.config.js