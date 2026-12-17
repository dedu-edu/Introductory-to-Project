"use client";

import { useEffect, useState } from "react";

import type { SearchHit, SearchResponse } from "@/lib/api/types";

export type SearchState =
  | { status: "idle" }
  | { status: "loading" }
  | { status: "done"; results: SearchHit[] }
  | { status: "error" };

/** Бичих үед 200 мс хүлээгээд /api/search руу хүсэлт илгээнэ; хуучин хүсэлтийг цуцална. */
export function useSearch(query: string, delay = 200): SearchState {
  const [state, setState] = useState<SearchState>({ status: "idle" });

  useEffect(() => {
    const q = query.trim();
    if (q.length < 2) {
      setState({ status: "idle" });
      return;
    }
    setState({ status: "loading" });
    const controller = new AbortController();
    const timer = window.setTimeout(async () => {
      try {
        const response = await fetch(`/api/search?q=${encodeURIComponent(q)}`, { signal: controller.signal });
        if (!response.ok) throw new Error(String(response.status));
        const data = (await response.json()) as SearchResponse;
        setState({ status: "done", results: data.results });
      } catch (error) {
        if ((error as Error).name !== "AbortError") setState({ status: "error" });
      }
    }, delay);
    return () => {
      window.clearTimeout(timer);
      controller.abort();
    };
  }, [query, delay]);

  return state;
}
