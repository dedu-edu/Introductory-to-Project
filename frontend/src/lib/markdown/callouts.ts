/**
 * Админд бичсэн сануулгыг задлах:
 *
 *   :::tip Гарчиг
 *   Текст...
 *   :::
 *
 * Төрөл: tip | info | note | warning
 */

export type CalloutKind = "tip" | "info" | "note" | "warning";

export type MarkdownPart =
  | { type: "markdown"; text: string }
  | { type: "callout"; kind: CalloutKind; title: string; text: string };

const OPEN = /^:::(tip|info|note|warning)\s*(.*)$/;

export function splitCallouts(source: string): MarkdownPart[] {
  const parts: MarkdownPart[] = [];
  const buffer: string[] = [];
  const lines = source.split("\n");

  const flush = () => {
    const text = buffer.join("\n").trim();
    if (text) parts.push({ type: "markdown", text });
    buffer.length = 0;
  };

  for (let i = 0; i < lines.length; i++) {
    const match = lines[i].match(OPEN);
    if (!match) {
      buffer.push(lines[i]);
      continue;
    }
    flush();
    const body: string[] = [];
    i++;
    while (i < lines.length && lines[i].trim() !== ":::") body.push(lines[i++]);
    parts.push({ type: "callout", kind: match[1] as CalloutKind, title: match[2].trim(), text: body.join("\n") });
  }
  flush();
  return parts;
}
