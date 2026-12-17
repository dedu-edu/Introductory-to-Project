import { AlertTriangle, Info, Lightbulb, StickyNote } from "lucide-react";
import type { ReactNode } from "react";

import type { CalloutKind } from "@/lib/markdown/callouts";

import styles from "./Callout.module.css";

const ICONS = { tip: Lightbulb, info: Info, note: StickyNote, warning: AlertTriangle };
const DEFAULT_TITLES: Record<CalloutKind, string> = {
  tip: "Зөвлөмж",
  info: "Мэдэх зүйл",
  note: "Тэмдэглэл",
  warning: "Анхаарах",
};

export function Callout({ kind, title, children }: { kind: CalloutKind; title?: string; children: ReactNode }) {
  const Icon = ICONS[kind];
  return (
    <aside className={`${styles.callout} ${styles[kind]}`}>
      <p className={styles.title}>
        <Icon size={17} aria-hidden />
        {title || DEFAULT_TITLES[kind]}
      </p>
      <div className={styles.body}>{children}</div>
    </aside>
  );
}
