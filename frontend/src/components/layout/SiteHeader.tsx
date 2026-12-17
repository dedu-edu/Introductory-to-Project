import { BookOpenText } from "lucide-react";
import Link from "next/link";

import { SearchButton } from "@/components/search/SearchButton";
import type { NavSection } from "@/lib/api/types";
import { SITE } from "@/lib/site";

import { MobileMenu } from "./MobileMenu";
import styles from "./SiteHeader.module.css";
import { ThemeToggle } from "./ThemeToggle";

/** Дээд мөр: сайтын нэр, хайлт, гэрэл / харанхуй горим. */
export function SiteHeader({ sections }: { sections: NavSection[] }) {
  return (
    <header className={styles.header}>
      <div className={styles.inner}>
        <MobileMenu sections={sections} />
        <Link href="/" className={styles.brand}>
          <BookOpenText size={22} aria-hidden />
          <span>{SITE.name}</span>
        </Link>
        <div className={styles.actions}>
          <SearchButton />
          <ThemeToggle />
        </div>
      </div>
    </header>
  );
}
