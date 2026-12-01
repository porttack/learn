import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// Served at https://learn.porttack.com/ranger2027/ as plain static files (committed build output, no Actions workflow).
// Jekyll ignores files whose names start with "_", so chunk names are forced to start with a letter.
export default defineConfig({
  base: "/ranger2027/",
  plugins: [react()],
  build: {
    outDir: "../ranger2027",
    emptyOutDir: true,
    assetsDir: "assets",
    modulePreload: false, // a single bundle needs no preload polyfill, which would otherwise add a fetch() call
    rollupOptions: {
      output: {
        entryFileNames: "assets/app-[hash].js",
        chunkFileNames: "assets/chunk-[hash].js",
        assetFileNames: "assets/asset-[hash][extname]",
      },
    },
  },
});
