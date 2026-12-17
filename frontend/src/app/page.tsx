import { Hero } from "@/components/home/Hero";
import styles from "@/components/home/Home.module.css";
import { SectionCards } from "@/components/home/SectionCards";
import { StatsRow } from "@/components/home/StatsRow";
import { getNav, getStats } from "@/lib/api/endpoints";
import { SITE } from "@/lib/site";

/** S-01 Нүүр. */
export default async function HomePage() {
  const [sections, stats] = await Promise.all([getNav(), getStats()]);
  return (
    <main id="main" className="home">
      <Hero />
      <StatsRow stats={stats} />
      <h2 className="home-heading">Бүлгүүд</h2>
      <SectionCards sections={sections} />
      <h2 className="home-heading">Хурдан олох</h2>
      <ul className="home-tips">
        <li>
          Дээд хэсгийн хайлтад Монгол эсвэл англи үгээр бичнэ: <code>нэмэх</code>, <code>append</code>,{" "}
          <code>удамшил</code>. Хайлтыг <kbd>/</kbd> товчоор нээнэ.
        </li>
        <li>Хуудас бүрийн баруун талын «Энэ хуудсанд» жагсаалтаас method-оо сонгоно.</li>
        <li>Жишээ кодын баруун дээд буланд байгаа «Хуулах» товчоор кодыг хуулна.</li>
      </ul>
      <p className={styles.note}>
        Энэ сайт Python-ийн <a href={SITE.officialDocs}>албан ёсны баримт бичгийг</a> орлохгүй, эхлэгчид хамгийн их
        хэрэгтэй хэсгийг Монгол хэлээр тайлбарласан нэмэлт лавлах юм.
      </p>
    </main>
  );
}
