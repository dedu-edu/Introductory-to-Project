"use client";

import { useEffect, useState } from "react";

import styles from "./TableOfContents.module.css";

export type TocItem = { id: string; title: string; level: 2 | 3 };

/** Баруун талын "Энэ хуудсанд" жагсаалт (FR-10). Уншиж буй хэсгийг тодруулна. */
export function TableOfContents({ items }: { items: TocItem[] }) {
  const [active, setActive] = useState<string | null>(null);

  useEffect(() => {
    const targets = items.map((item) => document.getElementById(item.id)).filter(Boolean) as HTMLElement[];
    if (!targets.length) return;
    const observer = new IntersectionObserver(
      (records) => {
        const visible = records.filter((r) => r.isIntersecting).sort((a, b) => a.boundingClientRect.top - b.boundingClientRect.top);
        if (visible[0]) setActive(visible[0].target.id);
      },
      { rootMargin: "-80px 0px -65% 0px" },
    );
    targets.forEach((target) => observer.observe(target));
    return () => observer.disconnect();
  }, [items]);

  if (!items.length) return null;
  return (
    <nav aria-label="Энэ хуудсанд" className={styles.toc}>
      <p className={styles.title}>Энэ хуудсанд</p>
      <ul>
        {items.map((item) => (
          <li key={item.id} className={item.level === 3 ? styles.sub : undefined}>
            <a href={`#${item.id}`} aria-current={active === item.id ? "location" : undefined}>
              {item.title}
            </a>
          </li>
        ))}
      </ul>
    </nav>
  );
}
