import { BookA, FileText, SquareFunction } from "lucide-react";
import Link from "next/link";

import type { SearchHit } from "@/lib/api/types";

import styles from "./Search.module.css";

const ICONS = { entry: SquareFunction, page: FileText, term: BookA };

/** Нэг илэрц: гарчиг, бүлэг / хуудас, товч тайлбар (FR-03). */
export function SearchResultItem({ hit, active, onSelect }: { hit: SearchHit; active?: boolean; onSelect?: () => void }) {
  const Icon = ICONS[hit.kind];
  return (
    <Link href={hit.url} className={styles.item} data-active={active || undefined} onClick={onSelect}>
      <Icon size={18} aria-hidden className={styles.icon} />
      <span className={styles.text}>
        <span className={styles.hitTitle} data-kind={hit.kind}>{hit.title}</span>
        <span className={styles.context}>{hit.context}</span>
        {hit.snippet && <span className={styles.snippet}>{hit.snippet}</span>}
      </span>
    </Link>
  );
}
