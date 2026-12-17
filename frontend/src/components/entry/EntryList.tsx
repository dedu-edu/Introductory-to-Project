import type { Entry } from "@/lib/api/types";
import { slugify } from "@/lib/markdown/slug";

import { EntryCard } from "./EntryCard";

export type EntryGroup = { title: string; id: string; entries: Entry[] };

/** Method-уудыг "дэд бүлэг"-ээр (Элемент нэмэх, Элемент устгах…) бүлэглэнэ. */
export function groupEntries(entries: Entry[]): EntryGroup[] {
  const groups: EntryGroup[] = [];
  for (const entry of entries) {
    const last = groups.at(-1);
    if (last && last.title === entry.group) last.entries.push(entry);
    else groups.push({ title: entry.group, id: slugify(entry.group || "method"), entries: [entry] });
  }
  return groups;
}

export function EntryList({ groups }: { groups: EntryGroup[] }) {
  return (
    <>
      {groups.map((group) => (
        <div key={group.id}>
          {group.title && <h2 id={group.id}>{group.title}</h2>}
          {group.entries.map((entry) => (
            <EntryCard key={entry.anchor} entry={entry} />
          ))}
        </div>
      ))}
    </>
  );
}
