import { defineConfig } from "vite";

export default defineConfig({
  base: "/assets/dist/fronteras_charts/",
  publicDir: false,
  build: {
    target: ["chrome107", "edge107", "firefox104", "safari16"],
    outDir: "assets/dist/fronteras_charts",
    emptyOutDir: true,
    manifest: "manifest.json",
    sourcemap: false,
    rolldownOptions: {
      input: "assets/src/fronteras_charts/main.ts",
      output: {
        entryFileNames: "[name]-[hash].js",
        chunkFileNames: "chunks/[name]-[hash].js",
        assetFileNames: "[name]-[hash][extname]"
      }
    }
  }
});
