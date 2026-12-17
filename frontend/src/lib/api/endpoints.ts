import "server-only";

import { cache } from "react";

import { apiGet } from "./client";
import type { NavSection, PageDetail, SearchResponse, SectionDetail, Stats, Term } from "./types";

// cache(): нэг хүсэлтийн дотор layout ба хуудас ижил өгөгдлийг нэг л удаа татна.
export const getNav = cache(async () => (await apiGet<NavSection[]>("nav")) ?? []);

export const getStats = cache(() => apiGet<Stats>("stats"));

export const getSection = cache((section: string) => apiGet<SectionDetail>(`sections/${encodeURIComponent(section)}`));

export const getPage = cache((section: string, page: string) =>
  apiGet<PageDetail>(`pages/${encodeURIComponent(section)}/${encodeURIComponent(page)}`),
);

export const getTerms = cache(async () => (await apiGet<Term[]>("terms")) ?? []);

export const searchContent = (query: string) =>
  apiGet<SearchResponse>(`search?q=${encodeURIComponent(query)}`);
