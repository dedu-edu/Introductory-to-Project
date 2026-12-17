import { Link2 } from "lucide-react";

import { Callout } from "@/components/content/Callout";
import { CodeBlock } from "@/components/content/CodeBlock";
import { Markdown } from "@/components/content/Markdown";
import type { Entry } from "@/lib/api/types";

import styles from "./Entry.module.css";
import { ExampleBlock } from "./ExampleBlock";

/** Нэг method / функц: Синтакс → Тайлбар → Жишээ → Анхаарах (FR-01). */
export function EntryCard({ entry }: { entry: Entry }) {
  return (
    <section className={styles.entry} aria-labelledby={entry.anchor}>
      <h3 id={entry.anchor} className={styles.name}>
        <code>{entry.name}</code>
        <a href={`#${entry.anchor}`} className={styles.permalink} aria-label={`${entry.name} хэсгийн холбоос`}>
          <Link2 size={16} aria-hidden />
        </a>
      </h3>
      <p className={styles.summary}>
        <Markdown source={entry.summary} inline />
      </p>

      <p className={styles.label}>Синтакс</p>
      <CodeBlock code={entry.signature} lang="python" copy={false} />
      {(entry.params_md || entry.returns) && (
        <dl className={styles.params}>
          {entry.params_md && (
            <div>
              <dt>Параметр</dt>
              <dd>
                <Markdown source={entry.params_md} inline />
              </dd>
            </div>
          )}
          {entry.returns && (
            <div>
              <dt>Буцаах утга</dt>
              <dd>
                <Markdown source={entry.returns} inline />
              </dd>
            </div>
          )}
        </dl>
      )}

      <p className={styles.label}>Тайлбар</p>
      <Markdown source={entry.description_md} />

      <p className={styles.label}>Жишээ</p>
      {entry.examples.map((example, index) => (
        <ExampleBlock key={example.id} example={example} index={index} total={entry.examples.length} />
      ))}

      {entry.note_md && (
        <Callout kind="warning" title="Анхаарах">
          <Markdown source={entry.note_md} />
        </Callout>
      )}
    </section>
  );
}
