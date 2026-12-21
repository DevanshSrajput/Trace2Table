import { defineConfig, devices } from "@playwright/test";

export default defineConfig({
  testDir: "./e2e",
  timeout: 45_000,
  use: {
    baseURL: "http://127.0.0.1:3000",
    trace: "on-first-retry",
  },
  projects: [
    {
      name: "mobile-360",
      use: {
        ...devices["Pixel 5"],
        ...(process.env.CI ? {} : { channel: "chrome" }),
        viewport: { width: 360, height: 800 },
      },
    },
    {
      name: "mobile-320",
      use: {
        ...devices["Pixel 5"],
        ...(process.env.CI ? {} : { channel: "chrome" }),
        viewport: { width: 320, height: 640 },
      },
    },
  ],
});
