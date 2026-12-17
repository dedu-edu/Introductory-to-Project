import type { Metadata } from "next";

import { Breadcrumbs } from "@/components/content/Breadcrumbs";
import { DocsLayout } from "@/components/layout/DocsLayout";
import styles from "@/components/search/Search.module.css";
import { SearchResultItem } from "@/components/search/SearchResultItem";
import { searchContent } from "@/lib/api/endpoints";

export const metadata: Metadata = { title: "Хайлтын үр дүн" };

type Props = { searchParams: Promise<{ q?: string }> };

/** S-03 Хайлтын үр дүн — /search?q=... (JavaScript-гүй хөтөчид ч ажиллана). */
export default async function SearchPage({ searchParams }: Props) {
  const query = ((await searchParams).q ?? "").trim();
  const data = query.length >= 2 ? await searchContent(query) : null;
  const results = data?.results ?? [];

  return (
    <DocsLayout>
      <Breadcrumbs items={[{ label: "Нүүр", href: "/" }, { label: "Хайлт" }]} />
      <h1>Хайлт</h1>
      <form action="/search" className={styles.field} role="search">
        <input type="search" name="q" defaultValue={query} placeholder="нэмэх, append, удамшил…" aria-label="Хайх үг" />
      </form>
      <p role="status">
        {query.length < 2
          ? "2-оос доошгүй тэмдэгт бичнэ үү."
          : results.length
            ? `«${query}» — ${results.length} илэрц`
            : "Илэрц олдсонгүй. Англи нэрээр хайж үзнэ үү."}
      </p>
      <ul className={styles.list}>
        {results.map((hit) => (
          <li key={hit.url}>
            <SearchResultItem hit={hit} />
          </li>
        ))}
      </ul>
    </DocsLayout>
  );
}
