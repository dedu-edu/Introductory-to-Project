import styles from "./VersionBadge.module.css";

/** Python-ийн хувилбар ба шинэчилсэн огноо (FR-05). */
export function VersionBadge({ version, updated }: { version: string; updated?: string }) {
  return (
    <p className={styles.meta}>
      <span className={styles.badge} title="Энэ хуудасны жишээг шалгасан Python-ийн хувилбар">
        Python {version}
      </span>
      {updated && (
        <span>
          Шинэчилсэн: <time dateTime={updated}>{updated}</time>
        </span>
      )}
    </p>
  );
}
