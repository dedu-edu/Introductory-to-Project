"use client";

import { Menu, X } from "lucide-react";
import { useEffect, useState } from "react";

import type { NavSection } from "@/lib/api/types";

import styles from "./MobileMenu.module.css";
import { SidebarNav } from "./SidebarNav";

/** Утсан дээрх цэс: дээд зүүн булангийн товчоор нээгдэнэ (NFR-06). */
export function MobileMenu({ sections }: { sections: NavSection[] }) {
  const [open, setOpen] = useState(false);

  useEffect(() => {
    if (!open) return;
    const onKey = (event: KeyboardEvent) => event.key === "Escape" && setOpen(false);
    document.addEventListener("keydown", onKey);
    document.body.style.overflow = "hidden";
    return () => {
      document.removeEventListener("keydown", onKey);
      document.body.style.overflow = "";
    };
  }, [open]);

  return (
    <>
      <button
        type="button"
        className={`icon-button ${styles.trigger}`}
        onClick={() => setOpen(true)}
        aria-label="Цэс нээх"
        aria-expanded={open}
      >
        <Menu size={21} aria-hidden />
      </button>
      {open && (
        <div className={styles.overlay} onClick={() => setOpen(false)}>
          <div className={styles.panel} role="dialog" aria-label="Цэс" onClick={(e) => e.stopPropagation()}>
            <button type="button" className="icon-button" onClick={() => setOpen(false)} aria-label="Цэс хаах">
              <X size={21} aria-hidden />
            </button>
            <SidebarNav sections={sections} onNavigate={() => setOpen(false)} />
          </div>
        </div>
      )}
    </>
  );
}
