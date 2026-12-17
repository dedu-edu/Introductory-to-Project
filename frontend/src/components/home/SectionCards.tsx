import {
  BookOpen,
  Boxes,
  Calculator,
  FileJson,
  FlaskConical,
  GitBranch,
  Grid3x3,
  Languages,
  Layers,
  ListOrdered,
  Repeat,
  Rocket,
  ShieldAlert,
  SquareFunction,
  Type,
  type LucideIcon,
} from "lucide-react";
import Link from "next/link";

import type { NavSection } from "@/lib/api/types";

import styles from "./Home.module.css";

// Бүлэг бүрийн дүрс ба товч тайлбар. Админд шинэ бүлэг нэмбэл энд нэмэхгүй ч болно —
// тэр үед Boxes дүрс ба хуудасны тоо харагдана.
const ICONS: Record<string, LucideIcon> = {
  "getting-started": Rocket,
  numbers: Calculator,
  conditions: GitBranch,
  loops: Repeat,
  strings: Type,
  lists: ListOrdered,
  dicts: BookOpen,
  "sets-tuples": Layers,
  functions: SquareFunction,
  "nested-loops": Grid3x3,
  errors: ShieldAlert,
  "files-json": FileJson,
  testing: FlaskConical,
};
const BLURBS: Record<string, string> = {
  "getting-started": "Python суулгах, анхны программаа бичиж ажиллуулах.",
  numbers: "int, float, арифметик оператор, //, %, round().",
  conditions: "if / elif / else, харьцуулах, and, or, not, match.",
  loops: "for, while, range(), break, нийлбэр тооцоолох.",
  strings: "str: индекс, зүсэлт, split, join, f-string.",
  lists: "list (array): индекс, зүсэлт, append, pop, sort.",
  dicts: "dict: түлхүүр, утга, тоолох, бүртгэл хөтлөх.",
  "sets-tuples": "tuple ба set: задлах, давхардал арилгах.",
  functions: "def, return, параметр, scope, lambda.",
  "nested-loops": "Давхар давталт, 2 хэмжээст жагсаалт, zip.",
  errors: "try, except, finally, raise, алдааны төрөл.",
  "files-json": "Файл унших, бичих, JSON, import, модуль.",
  testing: "Traceback, assert, unittest, алдаа засварлах.",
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
