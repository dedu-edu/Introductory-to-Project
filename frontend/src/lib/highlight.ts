import "server-only";

import { createHighlighter, type Highlighter } from "shiki";
import { createJavaScriptRegexEngine } from "shiki/engine/javascript";

const LANGS = ["python", "bash", "text"] as const;
const ALIASES: Record<string, string> = { py: "python", sh: "bash", shell: "bash", plaintext: "text", "": "text" };

let highlighter: Promise<Highlighter> | null = null;

function getHighlighter(): Promise<Highlighter> {
  // JavaScript regex engine: WASM шаардлагагүй тул Vercel-ийн serverless орчинд найдвартай.
  highlighter ??= createHighlighter({
    themes: ["github-light", "github-dark"],
    langs: [...LANGS],
    engine: createJavaScriptRegexEngine(),
  });
  return highlighter;
}

/** Кодыг сервер талд өнгөлнө — хөтөчид нэмэлт JavaScript очихгүй. */
export async function highlight(code: string, lang = "python"): Promise<string> {
  const resolved = ALIASES[lang] ?? (LANGS.includes(lang as (typeof LANGS)[number]) ? lang : "text");
  const shiki = await getHighlighter();
  return shiki.codeToHtml(code.replace(/\n$/, ""), {
    lang: resolved,
    themes: { light: "github-light", dark: "github-dark" },
    defaultColor: false,
  });
}
