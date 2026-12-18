import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// The proxy forwards /api requests to the FastAPI backend,
// so the browser never has to deal with CORS.
export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    proxy: {
      "/api": "http://127.0.0.1:8000",
    },
  },
});