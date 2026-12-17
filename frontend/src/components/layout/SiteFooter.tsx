import Link from "next/link";

import { SITE } from "@/lib/site";

import styles from "./SiteFooter.module.css";

export function SiteFooter() {
  return (
    <footer className={styles.footer}>
      <div className={styles.inner}>
        <p>
          {SITE.name} · Агуулга — CC BY 4.0 · Код — MIT · © 2026 Г.Хосбаяр
        </p>
        <p>
          Хувийн мэдээлэл, cookie, аналитик цуглуулахгүй. <Link href="/about">Сайтын тухай</Link>
        </p>
      </div>
    </footer>
  );
}
