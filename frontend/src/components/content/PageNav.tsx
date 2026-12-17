import { ArrowLeft, ArrowRight } from "lucide-react";
import Link from "next/link";

import type { PageLink } from "@/lib/api/types";

import styles from "./PageNav.module.css";

/** Хуудасны доод "Өмнөх / Дараах" холбоос. */
export function PageNav({ previous, next }: { previous: PageLink | null; next: PageLink | null }) {
  if (!previous && !next) return null;
  return (
    <nav className={styles.nav} aria-label="Өмнөх ба дараах хуудас">
      {previous ? (
        <Link href={`/${previous.path}`} className={styles.link}>
          <span className={styles.dir}>
            <ArrowLeft size={14} aria-hidden /> Өмнөх
          </span>
          {previous.title}
        </Link>
      ) : (
        <span />
      )}
      {next && (
        <Link href={`/${next.path}`} className={`${styles.link} ${styles.next}`}>
          <span className={styles.dir}>
            Дараах <ArrowRight size={14} aria-hidden />
          </span>
          {next.title}
        </Link>
      )}
    </nav>
  );
}
