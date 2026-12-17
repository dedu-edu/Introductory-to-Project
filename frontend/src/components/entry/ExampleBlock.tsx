import { CodeBlock } from "@/components/content/CodeBlock";
import type { Example } from "@/lib/api/types";

import styles from "./Entry.module.css";

/** Жишээ код ба гаралт. Гаралтыг кодоос тусад нь харуулдаг тул хуулахад цэвэр код хуулагдана. */
export function ExampleBlock({ example, index, total }: { example: Example; index: number; total: number }) {
  const label = total > 1 ? `Жишээ ${index + 1}` : "python";
  return (
    <div className={styles.example}>
      <CodeBlock code={example.code} lang="python" label={label} />
      {example.expected_output && (
        <div className={styles.output}>
          <p className={styles.outputLabel}>
            Гаралт{example.skip_run && <span> (жишээ оролтоор)</span>}
          </p>
          <pre>{example.expected_output}</pre>
        </div>
      )}
      {example.skip_run && (
        <p className={styles.skip}>Энэ жишээ гараас утга авдаг тул терминал дээр өөрөө ажиллуулна уу.</p>
      )}
    </div>
  );
}
