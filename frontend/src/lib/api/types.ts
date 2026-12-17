/** Django REST API-ийн хариуны төрлүүд (backend/apps/<app>/serializers.py-тай тохирно). */

export type NavPage = { slug: string; title: string; path: string };
export type NavSection = { slug: string; title: string; pages: NavPage[] };

export type Example = {
  id: number;
  code: string;
  expected_output: string;
  skip_run: boolean;
};

export type Entry = {
  anchor: string;
  name: string;
  group: string;
  summary: string;
  signature: string;
  params_md: string;
  returns: string;
  description_md: string;
  note_md: string;
  examples: Example[];
};

export type PageLink = { title: string; path: string };
export type TermLink = { term_en: string; term_mn: string; anchor: string };

export type PageDetail = {
  slug: string;
  title: string;
  summary: string;
  path: string;
  section: { slug: string; title: string };
  body_md: string;
  python_version: string;
  updated: string;
  entries: Entry[];
  terms: TermLink[];
  previous: PageLink | null;
  next: PageLink | null;
};

export type SectionDetail = {
  slug: string;
  title: string;
  description_md: string;
  pages: (NavPage & { summary: string; entry_count: number })[];
};

export type Term = {
  term_en: string;
  term_mn: string;
  definition_mn: string;
  anchor: string;
  see_also: string[];
  pages: PageLink[];
};

export type SearchHit = {
  kind: "entry" | "page" | "term";
  title: string;
  context: string;
  url: string;
  snippet: string;
};

export type SearchResponse = { query: string; count: number; results: SearchHit[]; detail?: string };

export type Stats = { entries: number; oop_pages: number; terms: number; examples: number };
