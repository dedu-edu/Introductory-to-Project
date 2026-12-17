import type { ReactNode } from "react";

import { getNav } from "@/lib/api/endpoints";

import styles from "./DocsLayout.module.css";
import { SidebarNav } from "./SidebarNav";

/** Гурван баганатай бүтэц: зүүн цэс · агуулга · баруун TOC (UI зохиомж §3.1). */
export async function DocsLayout({ children, aside }: { children: ReactNode; aside?: ReactNode }) {
  const sections = await getNav();
  return (
    <div className={styles.shell}>
      <aside className={styles.sidebar}>
        <SidebarNav sections={sections} />
      </aside>
      <main id="main" className={styles.main}>
        <article className="prose">{children}</article>
      </main>
      <aside className={styles.toc}>{aside}</aside>
    </div>
  );
}
