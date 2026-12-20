import type { Metadata } from "next";
import { Fraunces, Inter } from "next/font/google";
import type { ReactNode } from "react";

import { Providers } from "@/components/Providers";
import "./globals.css";

const inter = Inter({
  subsets: ["latin"],
  variable: "--font-inter",
  display: "swap",
});

const fraunces = Fraunces({
  subsets: ["latin"],
  variable: "--font-fraunces",
  display: "swap",
});

export const metadata: Metadata = {
  title: "Trace2Table — Post-Purchase Batch Transparency (Demo)",
  description:
    "Mobile-first post-purchase QR prototype preserving immediate batch and report access with optional discovery, consent, and simulated reorder.",
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en" className={`${inter.variable} ${fraunces.variable}`}>
      <body className="min-h-screen bg-oat text-ink antialiased">
        <Providers>{children}</Providers>
      </body>
    </html>
  );
}
