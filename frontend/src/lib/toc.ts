import type { EntryGroup } from "@/components/entry/EntryList";
import type { TocItem } from "@/components/toc/TableOfContents";

import { slugify } from "./markdown/slug";

/** Markdown доторх ## / ### гарчгуудыг (код блокоос гадуур) TOC болгоно. */
export function headingsFromMarkdown(source: string): TocItem[] {
  const items: TocItem[] = [];
  let inFence = false;
  for (const line of source.split("\n")) {
    if (/^\s*(```|~~~)/.test(line)) inFence = !inFence;
    if (inFence) continue;
    const match = line.match(/^(##|###) (.+)$/);
    if (match) items.push({ id: slugify(match[2]), title: match[2].replace(/[`*]/g, ""), level: match[1].length as 2 | 3 });
  }
  return items;
}

/** Хуудасны TOC: оршлын гарчиг + дэд бүлэг (h2) + method (h3). */
export function buildToc(body: string, groups: EntryGroup[]): TocItem[] {
  const items = headingsFromMarkdown(body);
  for (const group of groups) {
    if (group.title) items.push({ id: group.id, title: group.title, level: 2 });
    for (const entry of group.entries) items.push({ id: entry.anchor, title: entry.name, level: 3 });
  }
  return items;
}
