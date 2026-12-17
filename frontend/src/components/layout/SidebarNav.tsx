"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";

import type { NavSection } from "@/lib/api/types";

import styles from "./SidebarNav.module.css";

/** Зүүн цэс (FR-02). Одоогийн хуудсыг тодруулна. */
export function SidebarNav({ sections, onNavigate }: { sections: NavSection[]; onNavigate?: () => void }) {
  const pathname = usePathname();
  const link = (href: string, label: string) => (
    <Link
      href={href}
      className={styles.link}
      aria-current={pathname === href ? "page" : undefined}
      onClick={onNavigate}
    >
      {label}
    </Link>
  );

  return (
    <nav aria-label="Үндсэн цэс" className={styles.nav}>
      <ul>
        <li>{link("/", "Нүүр")}</li>
      </ul>
      {sections.map((section) => (
        <div key={section.slug} className={styles.group}>
          <Link href={`/${section.slug}`} className={styles.heading} onClick={onNavigate}>
            {section.title}
          </Link>
          <ul>
            {section.pages.map((page) => (
              <li key={page.path}>{link(`/${page.path}`, page.title)}</li>
            ))}
          </ul>
        </div>
      ))}
      <ul className={styles.group}>
        <li>{link("/glossary", "Нэр томьёо")}</li>
        <li>{link("/about", "Сайтын тухай")}</li>
      </ul>
    </nav>
  );
}
