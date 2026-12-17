import type { Metadata, Viewport } from "next";
import type { ReactNode } from "react";

import { SiteFooter } from "@/components/layout/SiteFooter";
import { SiteHeader } from "@/components/layout/SiteHeader";
import { ThemeScript } from "@/components/layout/ThemeScript";
import { getNav } from "@/lib/api/endpoints";
import { SITE } from "@/lib/site";

import "./globals.css";

// Агуулгыг Django админд засмагц шууд харагдуулахын тулд хүсэлт бүрт серверээс уншина.
export const dynamic = "force-dynamic";

export const metadata: Metadata = {
  title: { default: SITE.name, template: `%s · ${SITE.name}` },
  description: SITE.description,
};

export const viewport: Viewport = {
  width: "device-width",
  initialScale: 1,
  themeColor: "#143c66",
};

export default async function RootLayout({ children }: { children: ReactNode }) {
  const sections = await getNav().catch(() => []);
  return (
    <html lang="mn" suppressHydrationWarning>
      <head>
        <ThemeScript />
      </head>
      <body>
        <a href="#main" className="skip-link">
          Агуулга руу шилжих
        </a>
        <SiteHeader sections={sections} />
        {children}
        <SiteFooter />
      </body>
    </html>
  );
}
