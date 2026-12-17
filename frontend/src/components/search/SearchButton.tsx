"use client";

import { Search } from "lucide-react";
import { useEffect, useState } from "react";

import styles from "./Search.module.css";
import { SearchDialog } from "./SearchDialog";

function isTyping(target: EventTarget | null): boolean {
  const el = target as HTMLElement | null;
  return !!el && (el.isContentEditable || ["INPUT", "TEXTAREA", "SELECT"].includes(el.tagName));
}

/** Дээд мөрний хайлтын товч. "/" эсвэл Ctrl+K товчоор нээгдэнэ. */
export function SearchButton() {
  const [open, setOpen] = useState(false);

  useEffect(() => {
    const onKey = (event: KeyboardEvent) => {
      const shortcut = (event.key === "/" && !isTyping(event.target)) || (event.key === "k" && (event.ctrlKey || event.metaKey));
      if (shortcut) {
        event.preventDefault();
        setOpen(true);
      }
    };
    document.addEventListener("keydown", onKey);
    return () => document.removeEventListener("keydown", onKey);
  }, []);

  return (
    <>
      <button type="button" className={styles.trigger} onClick={() => setOpen(true)} aria-label="Хайх (/)">
        <Search size={17} aria-hidden />
        <span className={styles.triggerText}>Хайх</span>
        <kbd>/</kbd>
      </button>
      {open && <SearchDialog onClose={() => setOpen(false)} />}
    </>
  );
}
