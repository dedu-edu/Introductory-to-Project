import Link from "next/link";

import type { Term } from "@/lib/api/types";

import styles from "./GlossaryGroup.module.css";

/** Нэг үсгийн нэр томьёоны хүснэгт (FR-04). */
export function GlossaryGroup({ letter, terms, anchors }: { letter: string; terms: Term[]; anchors: Map<string, string> }) {
  return (
    <section>
      <h2 id={`letter-${letter.toLowerCase()}`}>{letter}</h2>
      <div className="table-scroll">
        <table className={styles.table}>
          <thead>
            <tr>
              <th>Англи</th>
              <th>Монгол</th>
              <th>Тайлбар</th>
              <th>Холбоотой</th>
            </tr>
          </thead>
          <tbody>
            {terms.map((term) => (
              <tr key={term.term_en} id={term.anchor}>
                <td>
                  <code>{term.term_en}</code>
                </td>
                <td>
                  <strong>{term.term_mn}</strong>
                </td>
                <td>{term.definition_mn}</td>
                <td className={styles.related}>
                  {term.see_also.map((other) => (
                    <a key={other} href={`#${anchors.get(other) ?? ""}`}>
                      {other}
                    </a>
                  ))}
                  {term.pages.map((page) => (
                    <Link key={page.path} href={`/${page.path}`} className={styles.page}>
                      {page.title}
                    </Link>
                  ))}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}
