import Link from "next/link";

import { SITE } from "@/lib/site";

import styles from "./Home.module.css";

export function Hero() {
  return (
    <section className={styles.hero}>
      <div className={styles.heroText}>
        <h1>{SITE.name}</h1>
        <p>
          Python-ийн суурь 12 сэдвийг — тоо, нөхцөл, давталтаас эхлээд файл, тест хүртэл — <strong>Монгол хэлээр</strong>,
          хуулж ажиллуулж болох жишээтэй тайлбарлав. Код, method-ийн нэрийг орчуулаагүй — тайлбар нь Монгол.
        </p>
        <div className={styles.actions}>
          <Link href="/getting-started" className={styles.primary}>
            Эхлэх
          </Link>
          <Link href="/lists/list#list-append" className={styles.secondary}>
            list.append() жишээ
          </Link>
        </div>
      </div>
      <pre className={styles.sample} aria-label="Жишээ код">
        <code>
          <span className={styles.kw}>fruits</span> = [<span className={styles.str}>&quot;алим&quot;</span>]{"\n"}
          fruits.<span className={styles.fn}>append</span>(<span className={styles.str}>&quot;жүрж&quot;</span>){"\n"}
          <span className={styles.fn}>print</span>(fruits){"\n"}
          <span className={styles.out}># Гаралт: [&apos;алим&apos;, &apos;жүрж&apos;]</span>
        </code>
      </pre>
    </section>
  );
}
