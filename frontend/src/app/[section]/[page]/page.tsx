import type { Metadata } from "next";
import { notFound } from "next/navigation";

import { Breadcrumbs } from "@/components/content/Breadcrumbs";
import { Markdown } from "@/components/content/Markdown";
import { PageNav } from "@/components/content/PageNav";
import { VersionBadge } from "@/components/content/VersionBadge";
import { EntryList, groupEntries } from "@/components/entry/EntryList";
import { DocsLayout } from "@/components/layout/DocsLayout";
import { ReportForm } from "@/components/report/ReportForm";
import { TableOfContents } from "@/components/toc/TableOfContents";
import { getPage } from "@/lib/api/endpoints";
import { buildToc } from "@/lib/toc";

type Props = { params: Promise<{ section: string; page: string }> };

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { section, page } = await params;
  const data = await getPage(section, page);
  return data ? { title: data.title, description: data.summary } : {};
}

/** S-02 Method / төрлийн хуудас. */
export default async function DocPage({ params }: Props) {
  const { section, page } = await params;
  const data = await getPage(section, page);
  if (!data) notFound();

  const groups = groupEntries(data.entries);
  return (
    <DocsLayout aside={<TableOfContents items={buildToc(data.body_md, groups)} />}>
      <Breadcrumbs
        items={[
          { label: "Нүүр", href: "/" },
          { label: data.section.title, href: `/${data.section.slug}` },
          { label: data.title },
        ]}
      />
      <VersionBadge version={data.python_version} updated={data.updated} />
      <h1>{data.title}</h1>
      {data.body_md && <Markdown source={data.body_md} />}
      <EntryList groups={groups} />
      <ReportForm pagePath={data.path} entries={data.entries.map(({ anchor, name }) => ({ anchor, name }))} />
      <PageNav previous={data.previous} next={data.next} />
    </DocsLayout>
  );
}
