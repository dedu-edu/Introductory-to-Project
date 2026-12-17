import { Boxes, Languages, Rocket, Shapes, type LucideIcon } from "lucide-react";
import Link from "next/link";

import type { NavSection } from "@/lib/api/types";

import styles from "./Home.module.css";

const ICONS: Record<string, LucideIcon> = { "getting-started": Rocket, builtins: Boxes, oop: Shapes };
const BLURBS: Record<string, string> = {
  "getting-started": "Python суулгах, анхны программаа бичиж ажиллуулах.",
  builtins: "str, list, dict-ийн method ба built-in функцууд.",
  oop: "Класс, объект, __init__, method, удамшил, property, тусгай method.",
};

export function SectionCards({ sections }: { sections: NavSection[] }) {
  return (
    <div className={styles.cards}>
      {sections.map((section) => {
        const Icon = ICONS[section.slug] ?? Boxes;
        return (
          <Link key={section.slug} href={`/${section.slug}`} className={styles.card}>
            <Icon size={22} aria-hidden />
            <strong>{section.title}</strong>
            <span>{BLURBS[section.slug] ?? `${section.pages.length} хуудас`}</span>
          </Link>
        );
      })}
      <Link href="/glossary" className={styles.card}>
        <Languages size={22} aria-hidden />
        <strong>Нэр томьёо</strong>
        <span>Англи → Монгол нэр томьёоны нэгдсэн толь, тайлбартай.</span>
      </Link>
    </div>
  );
}
