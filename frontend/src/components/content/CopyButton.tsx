"use client";

import { Check, Copy } from "lucide-react";
import { useState } from "react";

import styles from "./CodeBlock.module.css";

async function writeClipboard(text: string): Promise<void> {
  try {
    await navigator.clipboard.writeText(text);
  } catch {
    // Хуучин хөтөч эсвэл зөвшөөрөлгүй орчинд
    const area = document.createElement("textarea");
    area.value = text;
    document.body.appendChild(area);
    area.select();
    document.execCommand("copy");
    area.remove();
  }
}

/** Кодыг хуулах товч (FR-06). Амжилттай бол "Хуулсан" гэж харуулна. */
export function CopyButton({ text }: { text: string }) {
  const [copied, setCopied] = useState(false);

  const onClick = async () => {
    await writeClipboard(text);
    setCopied(true);
    window.setTimeout(() => setCopied(false), 1800);
  };

  return (
    <button type="button" className={styles.copy} onClick={onClick} aria-label="Кодыг хуулах">
      {copied ? <Check size={15} aria-hidden /> : <Copy size={15} aria-hidden />}
      <span>{copied ? "Хуулсан" : "Хуулах"}</span>
      <span className="visually-hidden" aria-live="polite">
        {copied ? "Код хуулагдлаа" : ""}
      </span>
    </button>
  );
}
