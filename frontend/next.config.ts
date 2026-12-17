import type { NextConfig } from "next";

// Django API-ийн хаяг. Хөтөч /api/... руу хандахад Next.js Django руу дамжуулна,
// тиймээс CORS тохиргоо шаардлагагүй, хөтөч зөвхөн нэг домэйнтэй харилцана.
// ХААНААС авах: Render → pydocs-api хуудасны дээд талын хаяг (https://....onrender.com).
// ХААНА тавих: Vercel → төсөл → Settings → Environment Variables → DJANGO_API_URL.
// Өөрчилбөл Redeploy хийнэ — энэ файл build үед нэг удаа уншигдана.
const API_URL = (process.env.DJANGO_API_URL ?? "http://127.0.0.1:8000").replace(/\/$/, "");

const nextConfig: NextConfig = {
  poweredByHeader: false,
  // сайт.vercel.app/admin → Render дээрх Django админы нэвтрэх хуудас
  async redirects() {
    return [
      { source: "/admin", destination: `${API_URL}/admin/`, permanent: false },
      // v2 (3 бүлэгтэй) хуучин хаягууд → шинэ 12 сэдэв. /oop/...-г зориуд дамжуулаагүй:
      // OOP-ийг дахин нээхэд эдгээр хаяг ажиллах ёстой.
      { source: "/builtins", destination: "/getting-started", permanent: true },
      { source: "/builtins/functions", destination: "/numbers/int-float", permanent: true },
      { source: "/builtins/str", destination: "/strings/str", permanent: true },
      { source: "/builtins/list", destination: "/lists/list", permanent: true },
      { source: "/builtins/dict", destination: "/dicts/dict", permanent: true },
    ];
  },
  async rewrites() {
    return [{ source: "/api/:path*", destination: `${API_URL}/api/:path*` }];
  },
  async headers() {
    return [
      {
        source: "/:path*",
        headers: [
          { key: "X-Content-Type-Options", value: "nosniff" },
          { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" },
          { key: "X-Frame-Options", value: "SAMEORIGIN" },
        ],
      },
    ];
  },
};

export default nextConfig;
