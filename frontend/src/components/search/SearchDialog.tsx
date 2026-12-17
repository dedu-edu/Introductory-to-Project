"use client";

import { Search, X } from "lucide-react";
import { useRouter } from "next/navigation";
import { useEffect, useRef, useState, type KeyboardEvent } from "react";

import styles from "./Search.module.css";
import { SearchResultItem } from "./SearchResultItem";
import { useSearch } from "./useSearch";

/** Хайлтын цонх (S-03): сумаар сонгож, Enter-ээр нээнэ, Esc-ээр хаана. */
export function SearchDialog({ onClose }: { onClose: () => void }) {
  const [query, setQuery] = useState("");
  const [active, setActive] = useState(0);
  const state = useSearch(query);
  const router = useRouter();
  const input = useRef<HTMLInputElement>(null);
  const results = state.status === "done" ? state.results : [];

  useEffect(() => input.current?.focus(), []);
  useEffect(() => setActive(0), [query]);

  const onKeyDown = (event: KeyboardEvent<HTMLDivElement>) => {
    if (event.key === "Escape") onClose();
    if (event.key === "ArrowDown") setActive((i) => Math.min(i + 1, results.length - 1));
    if (event.key === "ArrowUp") setActive((i) => Math.max(i - 1, 0));
    if (event.key === "Enter" && results[active]) {
      router.push(results[active].url);
      onClose();
    }
  };

  return (
    <div className={styles.overlay} onClick={onClose}>
      <div
        className={styles.dialog}
        role="dialog"
        aria-modal="true"
        aria-label="Хайх"
        onClick={(e) => e.stopPropagation()}
        onKeyDown={onKeyDown}
      >
        <div className={styles.field}>
          <Search size={19} aria-hidden />
          <input
            ref={input}
            type="search"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Монгол эсвэл англи үгээр хайх: нэмэх, append…"
            aria-label="Хайх үг"
            maxLength={100}
          />
          <button type="button" className="icon-button" onClick={onClose} aria-label="Хайлтыг хаах">
            <X size={19} aria-hidden />
          </button>
        </div>
        <p className={styles.status} role="status" aria-live="polite">
          {state.status === "idle" && "2-оос доошгүй тэмдэгт бичнэ үү."}
          {state.status === "loading" && "Хайлтыг бэлдэж байна…"}
          {state.status === "error" && "Хайлт ажиллахгүй байна. Дахин оролдоно уу."}
          {state.status === "done" &&
            (results.length ? `${results.length} илэрц` : "Илэрц олдсонгүй. Англи нэрээр хайж үзнэ үү.")}
        </p>
        {results.length > 0 && (
          <ul className={styles.list}>
            {results.map((hit, index) => (
              <li key={hit.url}>
                <SearchResultItem hit={hit} active={index === active} onSelect={onClose} />
              </li>
            ))}
          </ul>
        )}
      </div>
    </div>
  );
}
