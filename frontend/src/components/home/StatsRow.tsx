import type { Stats } from "@/lib/api/types";

import styles from "./Home.module.css";

export function StatsRow({ stats }: { stats: Stats | null }) {
  if (!stats) return null;
  const items = [
    { value: stats.topics, label: "суурь сэдэв" },
    { value: stats.entries, label: "method, ойлголт" },
    { value: stats.terms, label: "нэр томьёо" },
    { value: stats.examples, label: "автоматаар шалгадаг жишээ" },
  ];
  return (
    <ul className={styles.stats}>
      {items.map((item) => (
        <li key={item.label}>
          <strong>{item.value}</strong>
          {item.label}
        </li>
      ))}
    </ul>
  );
}
