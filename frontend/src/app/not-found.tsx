import Link from "next/link";

/** S-05 404 хуудас. */
export default function NotFound() {
  return (
    <main id="main" className="home" style={{ textAlign: "center", padding: "4rem 1rem" }}>
      <p style={{ fontSize: "4rem", fontWeight: 800, color: "var(--gold)", margin: 0 }}>404</p>
      <h1>Хуудас олдсонгүй</h1>
      <p>
        Таны хайсан хуудас байхгүй эсвэл зөөгдсөн байж магадгүй. Дээд хэсгийн хайлтыг (<kbd>/</kbd>) ашиглаж үзнэ үү.
      </p>
      <p>
        <Link href="/">Нүүр хуудас руу буцах</Link>
      </p>
    </main>
  );
}
