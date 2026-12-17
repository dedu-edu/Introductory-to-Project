import { highlight } from "@/lib/highlight";

import styles from "./CodeBlock.module.css";
import { CopyButton } from "./CopyButton";

type Props = { code: string; lang?: string; label?: string; copy?: boolean };

/** Өнгөлсөн код блок, баруун дээд буланд "Хуулах" товчтой. */
export async function CodeBlock({ code, lang = "python", label, copy = true }: Props) {
  const html = await highlight(code, lang);
  return (
    <div className={styles.block}>
      {copy && (
        <div className={styles.bar}>
          <span className={styles.label}>{label ?? lang}</span>
          {copy && <CopyButton text={code.replace(/\n$/, "")} />}
        </div>
      )}
      <div className={styles.code} dangerouslySetInnerHTML={{ __html: html }} />
    </div>
  );
}
