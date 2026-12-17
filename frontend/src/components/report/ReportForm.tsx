"use client";

import { Flag } from "lucide-react";
import { useState, type FormEvent } from "react";

import styles from "./ReportForm.module.css";

type Option = { anchor: string; name: string };
type Status = "idle" | "sending" | "sent" | "error";

/** "Алдаа мэдээлэх" (UR-08, FR-09). Мэдэгдэл Django админд очно; хувийн мэдээлэл асуухгүй. */
export function ReportForm({ pagePath, entries }: { pagePath: string; entries: Option[] }) {
  const [status, setStatus] = useState<Status>("idle");
  const [error, setError] = useState("");

  const onSubmit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    const form = new FormData(event.currentTarget);
    setStatus("sending");
    try {
      const response = await fetch("/api/reports", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          page_path: pagePath,
          entry_anchor: form.get("entry") ?? "",
          message: form.get("message") ?? "",
        }),
      });
      if (response.status === 429) throw new Error("Хэт олон удаа илгээлээ. Дараа дахин оролдоно уу.");
      if (!response.ok) {
        const data = await response.json().catch(() => ({}));
        throw new Error(Object.values(data).flat().join(" ") || "Илгээж чадсангүй.");
      }
      setStatus("sent");
    } catch (err) {
      setError((err as Error).message);
      setStatus("error");
    }
  };

  if (status === "sent") {
    return <p className={styles.done}>Баярлалаа! Таны мэдэгдлийг зохиогчид хүргэлээ.</p>;
  }

  return (
    <details className={styles.report}>
      <summary>
        <Flag size={15} aria-hidden /> Алдаа мэдээлэх
      </summary>
      <form onSubmit={onSubmit} className={styles.form}>
        {entries.length > 0 && (
          <label>
            Аль хэсэг вэ?
            <select name="entry" defaultValue="">
              <option value="">Хуудас бүхэлдээ</option>
              {entries.map((entry) => (
                <option key={entry.anchor} value={entry.anchor}>
                  {entry.name}
                </option>
              ))}
            </select>
          </label>
        )}
        <label>
          Юу буруу байна вэ?
          <textarea name="message" required minLength={5} maxLength={1000} rows={4} />
        </label>
        <p className={styles.hint}>Нэр, имэйл зэрэг хувийн мэдээлэл бүү бичээрэй.</p>
        {status === "error" && <p className={styles.error}>{error}</p>}
        <button type="submit" disabled={status === "sending"}>
          {status === "sending" ? "Илгээж байна…" : "Илгээх"}
        </button>
      </form>
    </details>
  );
}
