import type { Metadata } from "next";

import { Breadcrumbs } from "@/components/content/Breadcrumbs";
import { Callout } from "@/components/content/Callout";
import { GlossaryGroup } from "@/components/glossary/GlossaryGroup";
import { DocsLayout } from "@/components/layout/DocsLayout";
import { TableOfContents } from "@/components/toc/TableOfContents";
import { getTerms } from "@/lib/api/endpoints";
import type { Term } from "@/lib/api/types";

export const metadata: Metadata = { title: "Нэр томьёоны толь" };

/** S-04 Нэр томьёоны толь: англи нэрийн цагаан толгойн дарааллаар, үсэг бүрээр. */
export default async function GlossaryPage() {
  const terms = await getTerms();
  const groups = new Map<string, Term[]>();
  for (const term of terms) {
    const letter = term.term_en[0].toUpperCase();
    groups.set(letter, [...(groups.get(letter) ?? []), term]);
  }
  const anchors = new Map(terms.map((term) => [term.term_en, term.anchor]));
  const toc = [...groups.keys()].map((letter) => ({ id: `letter-${letter.toLowerCase()}`, title: letter, level: 2 as const }));

  return (
    <DocsLayout aside={<TableOfContents items={toc} />}>
      <Breadcrumbs items={[{ label: "Нүүр", href: "/" }, { label: "Нэр томьёо" }]} />
      <h1>Нэр томьёоны толь</h1>
      <p className="lead">
        Энэ сайтад хэрэглэсэн <strong>{terms.length}</strong> нэр томьёоны нэгдсэн Монгол орчуулга. Үгээ хурдан олохдоо
        хөтчийн хайлтыг (<kbd>Ctrl</kbd> + <kbd>F</kbd>) ашиглана.
      </p>
      <Callout kind="note" title="Код орчуулахгүй">
        <p>
          <code>class</code>, <code>self</code>, <code>append</code> зэрэг Python-ийн түлхүүр үг, method-ийн нэрийг кодонд
          англиар нь бичнэ. Монгол орчуулга нь зөвхөн тайлбарт хэрэглэгдэнэ.
        </p>
      </Callout>
      {[...groups.entries()].map(([letter, items]) => (
        <GlossaryGroup key={letter} letter={letter} terms={items} anchors={anchors} />
      ))}
    </DocsLayout>
  );
}
