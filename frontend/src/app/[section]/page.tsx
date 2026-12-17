import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";

import { Breadcrumbs } from "@/components/content/Breadcrumbs";
import { Markdown } from "@/components/content/Markdown";
import { DocsLayout } from "@/components/layout/DocsLayout";
import { getSection } from "@/lib/api/endpoints";

import styles from "./section.module.css";

type Props = { params: Promise<{ section: string }> };

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const section = await getSection((await params).section);
  return section ? { title: section.title } : {};
}

/** Бүлгийн тойм: тайлбар ба хуудсуудын жагсаалт. */
export default async function SectionPage({ params }: Props) {
  const section = await getSection((await params).section);
  if (!section) notFound();

  return (
    <DocsLayout>
      <Breadcrumbs items={[{ label: "Нүүр", href: "/" }, { label: section.title }]} />
      <h1>{section.title}</h1>
      <ul className={styles.pages}>
        {section.pages.map((page) => (
          <li key={page.path}>
            <Link href={`/${page.path}`}>
              <strong>{page.title}</strong>
              {page.summary && <span>{page.summary}</span>}
              {page.entry_count > 0 && <em>{page.entry_count} method / хэсэг</em>}
            </Link>
          </li>
        ))}
      </ul>
      {section.description_md && <Markdown source={section.description_md} />}
    </DocsLayout>
  );
}
